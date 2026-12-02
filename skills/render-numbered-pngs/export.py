"""Blender entry point for inspecting and rendering a confirmed camera animation."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import struct
import sys
import uuid

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from interview import choices


def portable_component(name):
    return (re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]*", name) is not None
            and not name.endswith(".")
            and not re.fullmatch(r"(?i:con|prn|aux|nul|com[1-9]|lpt[1-9])", name.split(".")[0]))


def output_color_settings(scene):
    image = scene.render.image_settings
    owner = image if image.color_management == "OVERRIDE" else scene
    display, view = owner.display_settings, owner.view_settings
    values = dict(output_color_management=image.color_management, output_display_device=display.display_device,
                  output_view_transform=view.view_transform, output_look=view.look, output_exposure=view.exposure,
                  output_gamma=view.gamma, output_white_balance=view.use_white_balance,
                  output_use_curves=view.use_curve_mapping)
    if view.support_emulation:
        values["output_display_emulation"] = display.emulation
    if view.use_white_balance:
        values.update(output_white_balance_temperature=view.white_balance_temperature,
                      output_white_balance_tint=view.white_balance_tint)
    if view.use_curve_mapping:
        mapping = view.curve_mapping
        values.update(output_curve_tone=mapping.tone, output_curve_extend=mapping.extend,
                      output_curve_black=list(mapping.black_level), output_curve_white=list(mapping.white_level),
                      output_curves=[[[*p.location, p.handle_type] for p in c.points] for c in mapping.curves])
    return values


def parameters(scene, requests):
    path = Path(bpy.data.filepath).resolve()
    source = path.relative_to(Path.cwd().resolve()).as_posix()
    render = scene.render
    image = render.image_settings
    cameras = sorted(obj.name for obj in scene.objects if obj.type == "CAMERA")
    if not cameras:
        raise ValueError("The scene needs a camera")
    if render.use_multiview or render.use_border:
        raise ValueError("Select a single-view, full-frame camera shot for this method")
    if scene.sequence_editor and scene.sequence_editor.strips and render.use_sequencer:
        raise ValueError("The active render is a Sequencer edit. Select the original camera scene.")
    if render.use_compositing:
        groups = [getattr(scene, "compositing_node_group", None) or getattr(scene, "node_tree", None)]
        seen = set()
        while groups:
            tree = groups.pop()
            if tree and tree.name_full not in seen:
                seen.add(tree.name_full)
                if any(node.type == "OUTPUT_FILE" for node in tree.nodes):
                    raise ValueError("This compositor has additional File Output targets. Use a camera scene without auxiliary file writes.")
                groups.extend(getattr(n, "node_tree", None) for n in tree.nodes if n.type == "GROUP")
    if any(marker.camera for marker in scene.timeline_markers):
        raise ValueError("Choose a single-camera shot without marker-bound camera cuts")

    data = {}
    origins = {}
    fixed = {}
    def add(key, value, source="project", retain=False):
        data[key] = value
        origins[key] = source
        if retain:
            fixed[key] = value

    add("blend", source, retain=True)
    add("scene", scene.name, retain=True)
    add("camera", scene.camera.name if scene.camera else None)
    add("engine", render.engine, retain=True)
    add("frame_start", scene.frame_start)
    add("frame_end", scene.frame_end)
    add("frame_step", scene.frame_step)
    add("width", render.resolution_x)
    add("height", render.resolution_y)
    add("scale_percent", render.resolution_percentage)
    add("pixel_aspect_x", render.pixel_aspect_x)
    add("pixel_aspect_y", render.pixel_aspect_y)
    add("fps", render.fps)
    add("fps_base", render.fps_base)
    add("channels", image.color_mode if image.color_mode in ("RGB", "RGBA") else "RGB",
        "project" if image.color_mode in ("RGB", "RGBA") else "lesson 44 closing RGB pass")
    add("transparent_film", render.film_transparent)
    add("bit_depth", int(image.color_depth) if image.file_format == "PNG" else 8,
        "project" if image.file_format == "PNG" else "lesson 44 closing PNG depth")
    add("compression_percent", image.compression)
    add("prefix", re.sub(r"[^a-z0-9_-]+", "-", path.stem.lower()).strip("-") + "-", "derived from input filename")
    add("digits", 4, "verified koi and moth examples")
    add("destination", None, "user must supply a new project-relative directory")
    add("products", "numbered PNGs + scene.blend + settings.json", "method deliverables", retain=True)
    color_source = "image output override" if image.color_management == "OVERRIDE" else "scene color management"
    for key, value in output_color_settings(scene).items():
        add(key, value, color_source, retain=True)
    for key, value in requests.items():
        if key not in data:
            raise ValueError(f"Unknown request field {key}")
        data[key] = value
        origins[key] = "user request"
    rows = []
    for key, value in data.items():
        identifier = f"P{len(rows)+1:02d}"
        row = dict(id=identifier, key=key, value=value, source=origins[key])
        row["line"] = f"{identifier} | {key} | {json.dumps(value, ensure_ascii=False)} | {origins[key]}"
        rows.append(row)
    with path.open("rb") as file:
        digest = hashlib.file_digest(file, "sha256").hexdigest()
    observed = dict(source_sha256=digest, cameras=cameras, renderable_meshes=sorted(
        o.name for o in scene.objects if o.type == "MESH" and not o.hide_render),
        view_transform=scene.view_settings.view_transform, look=scene.view_settings.look,
        exposure=scene.view_settings.exposure, gamma=scene.view_settings.gamma,
        file_format=image.file_format, existing_output=render.filepath, blender=bpy.app.version_string)
    signature = json.dumps([rows, observed], sort_keys=True).encode()
    return rows, observed, fixed, "PNG-" + hashlib.sha256(signature).hexdigest()[:16]


def normalized(key, value, fixed, cameras):
    if key in fixed:
        if value != fixed[key]:
            raise ValueError("This setting is retained from the source or method. Update the saved source and inspect again.")
        return value
    if key == "camera":
        if value not in cameras:
            raise ValueError("Choose one listed project camera")
    elif key == "destination":
        if not isinstance(value, str) or not all(portable_component(part) for part in value.split("/")):
            raise ValueError("Use a new relative directory with portable path components separated by /")
        target = (Path.cwd() / value).resolve()
        if not target.is_relative_to(Path.cwd().resolve()) or target.exists():
            raise ValueError("Choose an unused directory inside the project")
    elif key == "prefix":
        if not isinstance(value, str) or not portable_component(value):
            raise ValueError("Use a portable filename prefix, e.g. moth-")
    elif key == "channels":
        if value not in ("RGB", "RGBA"):
            raise ValueError("Choose RGB or RGBA")
    elif key == "transparent_film":
        if str(value).lower() not in ("true", "false"):
            raise ValueError("Choose true or false")
        return str(value).lower() == "true"
    elif key in ("pixel_aspect_x", "pixel_aspect_y", "fps_base"):
        value = float(value)
        low, high = (1, 200) if key.startswith("pixel_aspect") else (0.00001, 1000000)
        if not math.isfinite(value) or not low <= value <= high:
            raise ValueError(f"Choose a number from {low} through {high}")
    else:
        if not re.fullmatch(r"[0-9]+", str(value)):
            raise ValueError("Choose an integer")
        value = int(value)
        limits = {"frame_start": (0, 1048574), "frame_end": (0, 1048574), "frame_step": (1, 1048574),
                  "width": (4, 65536), "height": (4, 65536), "scale_percent": (1, 32767),
                  "fps": (1, 32767), "bit_depth": (8, 16), "compression_percent": (0, 100), "digits": (1, 12)}
        low, high = limits[key]
        if not low <= value <= high or (key == "bit_depth" and value not in (8, 16)):
            raise ValueError(f"Choose {'8 or 16' if key == 'bit_depth' else f'{low} through {high}'}")
    return value


def interview(scene, requests):
    rows, observations, fixed, offer = parameters(scene, requests)
    accepted, status = choices(offer, rows)
    values = {}
    errors = {}
    for row in rows:
        if row["id"] in accepted:
            try:
                values[row["key"]] = normalized(row["key"], accepted[row["id"]], fixed, observations["cameras"])
            except (ValueError, TypeError, OSError) as error:
                errors[row["id"]] = str(error)
    if "frame_end" in values and values["frame_end"] < values.get("frame_start", 0):
        errors["frame_end"] = "End must be at or after start"
    if values.get("transparent_film") and values.get("channels") == "RGB":
        errors["channels"] = "For a transparent background choose RGBA, or disable transparent film"
    missing = [row["id"] for row in rows if row["key"] not in values]
    return dict(offer=offer, questions=[r["line"] for r in rows], observations=observations,
                accepted=values, missing=missing, errors=errors, status=status), rows


def check_frame(path, size, depth, channels):
    with path.open("rb") as file:
        header = file.read(29)
    if header[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR":
        raise ValueError(f"Invalid PNG: {path.name}")
    width, height, bits, color = struct.unpack(">IIBB", header[16:26])
    if (width, height, bits, color) != (*size, depth, 6 if channels == "RGBA" else 2):
        raise ValueError(f"Unexpected PNG dimensions, depth or channels: {path.name}")
    image = bpy.data.images.load(str(path), check_existing=False)
    try:
        # Read the decoded pixels, including alpha extrema for fully transparent / opaque frames.
        from array import array
        pixels = array("f", [0.0]) * len(image.pixels)
        image.pixels.foreach_get(pixels)
        if len(pixels) != width * height * image.channels:
            raise ValueError(f"Could not decode {path.name}")
        result = dict(filename=path.name, width=width, height=height, bits=bits, channels=channels)
        if channels == "RGBA":
            alpha = pixels[3::4]
            result["alpha_range"] = [min(alpha), max(alpha)]
        return result
    finally:
        bpy.data.images.remove(image)


def export(scene, receipt, rows):
    v = receipt["accepted"]
    scene.camera = scene.objects[v["camera"]]
    # Set the upper bound first as Blender may clamp start against the current end.
    scene.frame_start = 0
    scene.frame_end = v["frame_end"]
    scene.frame_start = v["frame_start"]
    scene.frame_step = v["frame_step"]
    r = scene.render
    r.resolution_x = v["width"]
    r.resolution_y = v["height"]
    r.resolution_percentage = v["scale_percent"]
    r.pixel_aspect_x = v["pixel_aspect_x"]
    r.pixel_aspect_y = v["pixel_aspect_y"]
    r.fps = v["fps"]
    r.fps_base = v["fps_base"]
    r.film_transparent = v["transparent_film"]
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = v["channels"]
    r.image_settings.color_depth = str(v["bit_depth"])
    r.image_settings.compression = v["compression_percent"]
    r.use_file_extension = True
    scene.frame_set(v["frame_start"])
    readback = dict(width=r.resolution_x, height=r.resolution_y, scale_percent=r.resolution_percentage,
                    pixel_aspect_x=r.pixel_aspect_x, pixel_aspect_y=r.pixel_aspect_y, fps=r.fps, fps_base=r.fps_base,
                    channels=r.image_settings.color_mode, transparent_film=r.film_transparent,
                    bit_depth=int(r.image_settings.color_depth), compression_percent=r.image_settings.compression,
                    camera=scene.camera.name, engine=r.engine, frame_start=scene.frame_start,
                    frame_end=scene.frame_end, frame_step=scene.frame_step)
    readback.update(output_color_settings(scene))
    for key, actual in readback.items():
        matches = math.isclose(actual, v[key], rel_tol=1e-6) if isinstance(actual, float) else actual == v[key]
        if not matches:
            raise ValueError(f"Blender could not retain {key} = {v[key]} (actual {actual})")
    target = (Path.cwd() / v["destination"]).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Inherit the project ACL so the Blender render process can create files here.
    staging = target.parent / f".numbered-pngs-{uuid.uuid4().hex}"
    staging.mkdir()
    try:
        pattern = v["prefix"] + "#" * v["digits"]
        r.filepath = str(staging / pattern)
        frames = range(v["frame_start"], v["frame_end"] + 1, v["frame_step"])
        expected = [f"{v['prefix']}{n:0{v['digits']}d}.png" for n in frames]
        bpy.ops.render.render(animation=True, scene=scene.name)
        if {p.name for p in staging.iterdir()} != set(expected):
            raise ValueError("Rendered files differ from the confirmed filename sequence")
        size = [max(1, n * v["scale_percent"] // 100) for n in (v["width"], v["height"])]
        checks = [check_frame(staging / name, size, v["bit_depth"], v["channels"]) for name in expected]
        if v["transparent_film"] and not any(c["alpha_range"][0] < 1 and c["alpha_range"][1] > 0 for c in checks):
            raise ValueError("The cutout contains no frame with both a visible subject and transparent pixels")
        scene.frame_set(v["frame_start"])
        # Blender keeps its render output path verbatim when remapping asset references.
        r.filepath = "//" + pattern
        bpy.ops.wm.save_as_mainfile(filepath=str(staging / "scene.blend"), copy=True, relative_remap=True)
        record = dict(method="render-numbered-pngs", lessons=[44, 47],
                      source_notes=[f"https://github.com/XYBuilds/3d-to-2d/blob/d8dbf4eba93913e7375db39b70e332f39835af4f/docs/lessons/{lesson}/README.md"
                                    for lesson in (44, 47)], offer=receipt["offer"],
                      source=receipt["observations"], settings=v, blender_readback=readback,
                      confirmations=[dict(id=row["id"], key=row["key"], proposed=row["value"],
                                          source=row["source"], final=v[row["key"]]) for row in rows],
                      source_frame_rate=r.fps / r.fps_base, sampled_playback_rate=r.fps / r.fps_base / scene.frame_step,
                      frames=checks)
        (staging / "settings.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        try:
            staging.rename(target)
        except PermissionError:
            # Windows workspace permissions sometimes permit creating files but deny renames.
            target.mkdir()
            try:
                for name in [*expected, "scene.blend", "settings.json"]:
                    shutil.copyfile(staging / name, target / name)
            except BaseException:
                shutil.rmtree(target)
                raise
        print(f"Exported and reopened {len(checks)} PNGs in {v['destination']}.")
    finally:
        if staging.exists():
            shutil.rmtree(staging)



def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["inspect", "export"])
    parser.add_argument("--request", action="append", default=[], metavar="KEY=VALUE")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    requested = {}
    for item in args.request:
        key, value = item.split("=", 1)
        try:
            parsed = json.loads(value)
        except ValueError:
            parsed = value
        requested[key] = parsed
    scene = bpy.context.scene
    receipt, rows = interview(scene, requested)
    print(json.dumps(receipt, ensure_ascii=False, indent=2), flush=True)
    if args.action == "export":
        if receipt["missing"] or receipt["errors"]:
            raise ValueError("Explicit final choices still required. Return to the interview.")
        export(scene, receipt, rows)


if __name__ == "__main__":
    main()
