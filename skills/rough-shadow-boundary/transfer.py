"""Inspect or apply the rough shadow boundary in Blender background mode."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import sys

import bpy


def only(items, description):
    candidates = list(items)
    if len(candidates) != 1:
        raise ValueError(f"Expected one {description}, found {len(candidates)}")
    return candidates[0]


def incoming(socket, kind, output):
    link = only(socket.links, f"link to {socket.node.name}.{socket.name}")
    if link.from_node.bl_idname != kind or link.from_socket.name != output:
        raise ValueError(f"Expected {kind}.{output} at {socket.node.name}.{socket.name}")
    return link.from_node


def rounded(value):
    if isinstance(value, (float, int)):
        return round(value, 6)
    return [rounded(item) for item in value]


def coordinates_hash(mesh):
    digest = hashlib.sha256()
    for vertex in mesh.vertices:
        digest.update(struct.pack("<3f", *vertex.co))
    for face in mesh.polygons:
        digest.update(struct.pack("<I", len(face.vertices)))
        for index in face.vertices:
            digest.update(struct.pack("<I", index))
    return digest.hexdigest()


def inspect():
    scene = bpy.context.scene
    rock = only(bpy.context.selected_objects, "selected editable mesh")
    if rock.type != 'MESH' or not rock.is_editable or rock.mode != 'OBJECT':
        raise ValueError("Select one editable mesh in Object Mode")
    mat = rock.active_material
    if not mat or not mat.is_editable or mat.users != 1 or not mat.node_tree:
        raise ValueError("Select a mesh with a local single-user node material")
    if scene.render.engine != "BLENDER_EEVEE" or not scene.camera:
        raise ValueError("An Eevee scene with an active camera is required")
    if scene.render.use_compositing:
        groups = [scene.compositing_node_group]
        seen = set()
        while groups:
            group = groups.pop()
            if group is None or group in seen:
                continue
            seen.add(group)
            if any(node.type == "OUTPUT_FILE" for node in group.nodes):
                raise ValueError("This compositor has additional File Output targets. Use a scene without auxiliary file writes.")
            groups.extend(node.node_tree for node in group.nodes if node.type == "GROUP")
    if bpy.data.libraries or bpy.utils.blend_paths(absolute=False, packed=False):
        raise ValueError("Make linked data local and pack external assets before using this transfer")
    if scene.render.image_settings.file_format != "PNG" or scene.render.image_settings.color_mode != "RGBA":
        raise ValueError("The comparison expects PNG RGBA output")
    tree = mat.node_tree
    palette = only((n for n in tree.nodes if n.type == 'VALTORGB'), "lighting Color Ramp")
    if palette.color_ramp.interpolation != 'CONSTANT' or len(palette.color_ramp.elements) != 2:
        raise ValueError("Use a two-stop Constant lighting ramp")
    convert = incoming(palette.inputs['Fac'], 'ShaderNodeShaderToRGB', 'Color')
    shader = incoming(convert.inputs['Shader'], 'ShaderNodeBsdfPrincipled', 'BSDF')
    if shader.inputs['Normal'].is_linked:
        raise ValueError("Use a material with a free Principled BSDF Normal input")
    pigment = only((n for n in tree.nodes if n.type == 'TEX_NOISE'), "existing pigment Noise Texture")
    mapping = incoming(pigment.inputs['Vector'], 'ShaderNodeMapping', 'Vector')
    incoming(mapping.inputs['Vector'], 'ShaderNodeTexCoord', 'Generated')
    for socket in ('Location', 'Rotation', 'Scale'):
        if mapping.inputs[socket].is_linked:
            raise ValueError("The example adapter expects constant Mapping transforms")
    if pigment.inputs['Scale'].is_linked:
        raise ValueError("The example adapter expects a constant pigment Scale")
    camera = scene.camera
    world = scene.world
    bg = only((n for n in world.node_tree.nodes if n.type == 'BACKGROUND'), "world Background") if world and world.node_tree else None
    if not bg or any(bg.inputs[key].is_linked for key in ('Color', 'Strength')):
        raise ValueError("Use a constant world Background")
    lights = []
    for obj in sorted(scene.objects, key=lambda o: o.name):
        if obj.type == 'LIGHT':
            if obj.data.type != 'SUN':
                raise ValueError("The example adapter supports directional Sun lights")
            lights.append(dict(object=obj.name, type=obj.data.type, angle_radians=rounded(obj.data.angle),
                               energy=rounded(obj.data.energy), color=rounded(obj.data.color),
                               matrix_world=rounded(obj.matrix_world)))
    if not lights:
        raise ValueError("At least one Sun light is required")
    values = {
        "source": Path(bpy.data.filepath).name, "object": rock.name, "material": mat.name,
        "mesh": {"name": rock.data.name, "vertices": len(rock.data.vertices), "faces": len(rock.data.polygons),
                 "sha256": coordinates_hash(rock.data), "matrix_world": rounded(rock.matrix_world)},
        "frame": scene.frame_current, "engine": scene.render.engine,
        "camera": {"name": camera.name, "type": camera.data.type, "matrix_world": rounded(camera.matrix_world),
                   "ortho_scale": rounded(camera.data.ortho_scale), "lens_mm": rounded(camera.data.lens),
                   "shift": rounded((camera.data.shift_x, camera.data.shift_y))},
        "lights": lights, "world": {"name": world.name, "color": rounded(bg.inputs['Color'].default_value),
                                   "strength": rounded(bg.inputs['Strength'].default_value)},
        "render": {"resolution": [scene.render.resolution_x, scene.render.resolution_y],
                   "percentage": scene.render.resolution_percentage,
                   "pixel_aspect": rounded((scene.render.pixel_aspect_x, scene.render.pixel_aspect_y)),
                   "transparent": scene.render.film_transparent, "format": "PNG", "channels": "RGBA",
                   "depth": scene.render.image_settings.color_depth},
        "display": {"device": scene.display_settings.display_device, "view": scene.view_settings.view_transform,
                    "look": scene.view_settings.look, "exposure": rounded(scene.view_settings.exposure),
                    "gamma": rounded(scene.view_settings.gamma)},
        "texture": {"coordinates": "Generated", "mapping_type": mapping.vector_type,
                    "mapping": {k: rounded(mapping.inputs[k].default_value) for k in ('Location', 'Rotation', 'Scale')},
                    "pigment_scale": rounded(pigment.inputs['Scale'].default_value)},
        "ramp": {"interpolation": "CONSTANT", "stops": [[rounded(e.position), rounded(e.color)]
                                                        for e in palette.color_ramp.elements]},
    }
    return values, (tree, shader, mapping, palette)


def inspect_interview():
    from importlib.util import module_from_spec, spec_from_file_location
    sys.dont_write_bytecode = True
    sibling = spec_from_file_location("rock_interview", Path(__file__).with_name("interview.py"))
    interview = module_from_spec(sibling)
    sibling.loader.exec_module(interview)
    values, graph = inspect()
    values["source_sha256"] = hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest()
    offer, rows = interview.proposal(values)
    accepted, status = interview.accepted_values(offer, rows)
    missing = [row["id"] for row in rows if row["id"] not in accepted]
    questions = [{**row, "approved": accepted.get(row["id"])} for row in rows]
    return values, graph, {"offer": offer, "status": status, "missing": missing, "questions": questions, "mesh_observations": {k: values["mesh"][k] for k in ("vertices", "faces", "sha256")}}


def apply():
    import shutil
    import uuid


    values, graph, request = inspect_interview()
    if request["missing"]:
        print(json.dumps(request, ensure_ascii=False, indent=2))
        raise ValueError("User replies still required. Present the questions and wait.")
    confirmations = request["questions"]
    plan = {row["key"]: row["approved"] for row in confirmations if row["key"]}
    output = Path(plan.pop("destination"))
    if output.is_absolute() or not output.parts or ".." in output.parts or not output.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError("The user must confirm a new project-relative destination")
    plan["source_sha256"] = values["source_sha256"]
    expected = {"source_sha256", "bright_stop", "noise_scale", "noise_detail", "noise_roughness",
                "noise_distortion", "linear_light_fac", "voronoi_w", "voronoi_scale",
                "voronoi_exponent", "voronoi_randomness"}
    if set(plan) != expected:
        raise ValueError(f"Supply exactly these confirmed settings: {sorted(expected)}")
    if hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest() != plan["source_sha256"]:
        raise ValueError("The source has changed since inspection. Inspect and confirm again.")
    for key in expected - {"source_sha256"}:
        if type(plan[key]) not in (int, float) or not math.isfinite(plan[key]):
            raise ValueError(f"Expected a finite number for {key}")
    if not (values['ramp']['stops'][1][0] <= plan['bright_stop'] <= 1):
        raise ValueError("Choose the original bright-stop position to keep the width, or a larger position up to 1")
    if output.exists():
        raise ValueError("Choose an unused output directory")
    tree, shader, mapping, palette = graph
    base_x = min(n.location.x for n in tree.nodes)
    base_y = min(n.location.y for n in tree.nodes) - 600

    def node(kind, column, row=0):
        result = tree.nodes.new(kind)
        result.location = (base_x + 220 * column, base_y - 290 * row)
        return result

    def set_value(target, value):
        target.default_value = value
        if not math.isclose(target.default_value, value, rel_tol=1e-6, abs_tol=1e-7):
            raise ValueError(f"Value {value} exceeds the range for {target.node.name}.{target.name}")

    def connect(a, out, b, inp):
        tree.links.new(a.outputs[out], b.inputs[inp])

    destination = output.as_posix()
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = output.parent / f".rough-shadow-{uuid.uuid4().hex}"
    staging.mkdir()
    try:
        scene = bpy.context.scene
        def render(name):
            scene.render.filepath = str(staging / name)
            bpy.ops.render.render(write_still=True)

        render("smooth.png")
        normal = node("ShaderNodeNewGeometry", 0)
        noise = node("ShaderNodeTexNoise", 0, 1)
        noise.noise_dimensions = '3D'
        noise.noise_type = 'FBM'
        noise.normalize = True
        for socket, key in [('Scale', 'noise_scale'), ('Detail', 'noise_detail'),
                            ('Roughness', 'noise_roughness'), ('Distortion', 'noise_distortion')]:
            set_value(noise.inputs[socket], plan[key])
        set_value(noise.inputs['Lacunarity'], 2)
        mix = node("ShaderNodeMixRGB", 1)
        mix.blend_type = 'LINEAR_LIGHT'
        mix.use_clamp = False
        set_value(mix.inputs['Fac'], plan['linear_light_fac'])
        cells = node("ShaderNodeTexVoronoi", 2)
        cells.voronoi_dimensions = '4D'
        cells.feature = 'F1'
        cells.distance = 'MINKOWSKI'
        cells.normalize = False
        for socket, key in [('W', 'voronoi_w'), ('Scale', 'voronoi_scale'),
                            ('Exponent', 'voronoi_exponent'), ('Randomness', 'voronoi_randomness')]:
            set_value(cells.inputs[socket], plan[key])
        set_value(cells.inputs['Detail'], 0)
        connect(mapping, 'Vector', noise, 'Vector')
        connect(normal, 'Normal', mix, 'Color1')
        connect(noise, 'Color', mix, 'Color2')
        connect(mix, 'Color', cells, 'Vector')
        connect(cells, 'Position', shader, 'Normal')
        render("rough-before.png")
        palette.color_ramp.elements[1].position = plan['bright_stop']
        render("rough-wide.png")
        scene.render.filepath = "//rough-wide.png"
        bpy.ops.wm.save_as_mainfile(filepath=str(staging / 'Rock.blend'), copy=True, relative_remap=False)
        record = {"method": "rough-shadow-boundary", "lessons": [25],
                  "source_notes": ["https://github.com/XYBuilds/3d-to-2d/blob/064c0f10de6c6d02e19484940e8b287e67302f83/docs/lessons/25/README.md"],
                  "source": values, "settings": plan, "destination": destination, "confirmations": confirmations,
                  "final_bright_stop": rounded(palette.color_ramp.elements[1].position),
                  "fixed_recipe": {"noise": "3D fBM, Normalize on, Lacunarity 2",
                                   "mix": "Linear Light, Clamp off",
                                   "voronoi": "4D F1 Minkowski, Normalize off, Detail 0"},
                  "outputs": ["smooth.png", "rough-before.png", "rough-wide.png", "Rock.blend", "settings.json"]}
        (staging / "settings.json").write_text(json.dumps(record, indent=2) + "\n", encoding='utf-8')
        try:
            staging.rename(output)
        except PermissionError:
            # Restricted Windows workspaces may permit new files but deny a directory rename.
            output.mkdir()
            try:
                for name in record["outputs"]:
                    shutil.copyfile(staging / name, output / name)
            except Exception:
                shutil.rmtree(output)
                raise
    finally:
        if staging.exists():
            shutil.rmtree(staging)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["inspect", "apply"])
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if args.action == "inspect":
        print(json.dumps(inspect_interview()[2], ensure_ascii=False, indent=2))
    else:
        apply()
