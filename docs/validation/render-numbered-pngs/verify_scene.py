"""Run with Blender -b <installed-trial-scene.blend> --python-exit-code 1 -P verify_scene.py."""
import json
from pathlib import Path

import bpy

path = Path(bpy.data.filepath).resolve()
scene = bpy.context.scene
render = scene.render
actual = dict(camera=scene.camera.name, frame_range=[scene.frame_start, scene.frame_end, scene.frame_step],
              base_resolution=[render.resolution_x, render.resolution_y], scale_percent=render.resolution_percentage,
              pixel_aspect=[render.pixel_aspect_x, render.pixel_aspect_y], fps=render.fps / render.fps_base,
              format=render.image_settings.file_format, channels=render.image_settings.color_mode,
              bit_depth=int(render.image_settings.color_depth), compression_percent=render.image_settings.compression,
              transparent_film=render.film_transparent, output_pattern=render.filepath.replace(chr(92), "/"),
              scene_view=scene.view_settings.view_transform,
              output_color_mode=render.image_settings.color_management,
              output_view=render.image_settings.view_settings.view_transform,
              external_assets=bpy.utils.blend_paths(absolute=False, packed=False))
expected = dict(camera="Sprite camera", frame_range=[1, 8, 1], base_resolution=[320, 240],
                scale_percent=75, pixel_aspect=[1, 1], fps=24, format="PNG", channels="RGBA",
                bit_depth=8, compression_percent=15, transparent_film=True, output_pattern="//moth-####",
                scene_view="Standard", output_color_mode="OVERRIDE", output_view="Raw", external_assets=[])
if actual != expected:
    raise ValueError(f"Saved settings differ from the artist's final choices: {actual}")
for n in (1, 4, 8):
    if Path(render.frame_path(frame=n)).resolve() != path.with_name(f"moth-{n:04}.png"):
        raise ValueError(f"Saved render destination is incorrect for frame {n}")
print(json.dumps(actual, indent=2))
