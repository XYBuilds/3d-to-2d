import bpy
import json
import hashlib
import struct
import sys
from pathlib import Path


def values(file):
    bpy.ops.wm.open_mainfile(filepath=str(file))
    scene = bpy.context.scene
    mesh = bpy.context.active_object
    tree = mesh.active_material.node_tree
    camera = scene.camera
    mesh_digest = hashlib.sha256()
    for vertex in mesh.data.vertices:
        mesh_digest.update(struct.pack("3f", *vertex.co))
    for face in mesh.data.polygons:
        mesh_digest.update(struct.pack("I", len(face.vertices)))
        mesh_digest.update(struct.pack(f"{len(face.vertices)}I", *face.vertices))

    def row(vector):
        return [round(value, 6) for value in vector]

    def matrix(transform):
        return [row(vector) for vector in transform]

    sun = next(o for o in scene.objects if o.type == "LIGHT")
    bg = scene.world.node_tree.nodes["Background"]
    original_grain = tree.nodes["Noise Texture"]
    ramp = next(n.color_ramp for n in tree.nodes if n.type == "VALTORGB")
    mapping = tree.nodes["Mapping"]
    stable = {
        "mesh": [
            mesh.data.name,
            len(mesh.data.vertices),
            len(mesh.data.polygons),
            mesh_digest.hexdigest(),
        ],
        "camera": [
            camera.name,
            matrix(camera.matrix_world),
            camera.data.type,
            round(camera.data.ortho_scale, 6),
        ],
        "lights": [
            sun.name,
            matrix(sun.matrix_world),
            sun.data.energy,
            row(sun.data.color),
            round(sun.data.angle, 6),
        ],
        "world": [
            scene.world.name,
            row(bg.inputs["Color"].default_value),
            round(bg.inputs["Strength"].default_value, 6),
        ],
        "frame": scene.frame_current,
        "resolution": [
            scene.render.resolution_x,
            scene.render.resolution_y,
            scene.render.resolution_percentage,
        ],
        "palette": [row(e.color) for e in ramp.elements],
        "pigment": [
            original_grain.inputs["Scale"].default_value,
            original_grain.inputs["Vector"].links[0].from_node.name,
        ],
        "mapping": [
            mapping.inputs["Vector"].links[0].from_socket.name,
            row(mapping.inputs["Location"].default_value),
            row(mapping.inputs["Rotation"].default_value),
            row(mapping.inputs["Scale"].default_value),
        ],
        "engine": scene.render.engine,
        "display": [
            scene.view_settings.view_transform,
            scene.view_settings.look,
            scene.view_settings.exposure,
            scene.view_settings.gamma,
        ],
        "external_files": list(bpy.utils.blend_paths(absolute=False, packed=False)),
    }
    connections = sorted(
        [
            f"{link.from_node.name}.{link.from_socket.name} -> {link.to_node.name}.{link.to_socket.name}"
            for link in tree.links
        ]
    )
    return stable, {
        "bright_stop": round(ramp.elements[1].position, 6),
        "links": connections,
        "render_path": scene.render.filepath,
    }


src, dst, out = (Path(name).resolve() for name in sys.argv[-3:])
original, a = values(src)
result, b = values(dst)
if result != original:
    raise ValueError(
        f"Changed scene invariants: {[k for k in result if result[k] != original[k]]}"
    )
if set(a["links"]) - set(b["links"]):
    raise ValueError("Original pigment or lighting links changed")
added = sorted(set(b["links"]) - set(a["links"]))
if (
    not any(link.endswith("Position -> Principled BSDF.Normal") for link in added)
    or b["bright_stop"] <= a["bright_stop"]
):
    raise ValueError("Missing rough normal or wider dark ramp")
out.write_text(
    json.dumps(
        {
            "invariants": original,
            "source_bright_stop": a["bright_stop"],
            "final_bright_stop": b["bright_stop"],
            "added_links": added,
            "output_render_path": b["render_path"],
        },
        indent=2,
    ),
    encoding="utf-8",
)
