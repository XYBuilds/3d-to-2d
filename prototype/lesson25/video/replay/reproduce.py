
import math
from pathlib import Path
import bpy
from mathutils import Vector

OUTPUT_DIR = Path(__file__).resolve().parent

def _clear_scene():
    # Start from Blender's canonical empty factory state, not the user's
    # startup.blend.  This removes startup World/Compositor settings and all
    # startup datablocks before either a linked source or generated scene is
    # allowed to enter the replay.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    if scene is None:
        raise RuntimeError("canonical empty factory scene is unavailable")
    scene.use_nodes = False
    compositor = getattr(scene, "node_tree", None) or getattr(
        scene, "compositing_node_group", None
    )
    if compositor is not None:
        compositor.links.clear()
        compositor.nodes.clear()
    for world in list(bpy.data.worlds):
        bpy.data.worlds.remove(world)
    scene.world = None
    scene["video2blender_canonical_blank"] = True

def _load_linked_source_if_configured():
    import json
    config_path = OUTPUT_DIR.parent / "linked_source.json"
    if not config_path.exists():
        return
    config = json.loads(config_path.read_text(encoding="utf-8"))
    relative = config.get("selected_model_relative", "")
    source = (OUTPUT_DIR.parent / "linked_source" / relative).resolve()
    try:
        source.relative_to((OUTPUT_DIR.parent / "linked_source").resolve())
    except ValueError:
        raise RuntimeError("linked source escaped its staged directory")
    if not source.is_file():
        raise RuntimeError("configured linked source model is missing")
    import hashlib
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != config.get("selected_model_sha256"):
        raise RuntimeError("linked source model hash mismatch")
    suffix = source.suffix.lower()
    if suffix == ".blend":
        bpy.ops.wm.open_mainfile(filepath=str(source), use_scripts=False)
    elif suffix == ".fbx":
        bpy.ops.import_scene.fbx(filepath=str(source))
    elif suffix == ".obj":
        try:
            bpy.ops.wm.obj_import(filepath=str(source))
        except Exception:
            bpy.ops.import_scene.obj(filepath=str(source))
    elif suffix in {".glb", ".gltf"}:
        bpy.ops.import_scene.gltf(filepath=str(source))
    else:
        raise RuntimeError("unsupported linked source model format")
    scene = bpy.context.scene
    scene["video2blender_type2_source_sha256"] = digest
    source_objects = list(scene.objects)
    for obj in source_objects:
        obj["video2blender_linked_source"] = True
    def fingerprint(obj):
        mesh = getattr(obj, "data", None)
        return (
            tuple(round(value, 7) for row in obj.matrix_world for value in row),
            tuple(slot.material.name if slot.material else "" for slot in obj.material_slots),
            tuple((modifier.name, modifier.type) for modifier in obj.modifiers),
            len(getattr(mesh, "vertices", ())),
            len(getattr(mesh, "polygons", ())),
            bool(obj.hide_render),
        )
    return {
        "config": config,
        "source_objects": source_objects,
        "source_names": {obj.name for obj in source_objects},
        "source_fingerprints": [(obj, fingerprint(obj)) for obj in source_objects],
        "fingerprint": fingerprint,
    }

def _load_supporting_images_if_configured():
    import hashlib
    import json
    config_path = OUTPUT_DIR.parent / "input_assets.json"
    if not config_path.is_file():
        return
    config = json.loads(config_path.read_text(encoding="utf-8"))
    entries = config.get("assets", []) if isinstance(config, dict) else config
    if not isinstance(entries, list):
        raise RuntimeError("input_assets.json must contain an assets list")
    for entry in entries:
        if not isinstance(entry, dict) or entry.get("role") != "supporting":
            continue
        source = Path(str(entry.get("path") or ""))
        if source.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff", ".hdr", ".exr"}:
            continue
        if not source.is_absolute():
            raise RuntimeError("supporting image path must be absolute")
        source = source.resolve()
        try:
            source.relative_to(OUTPUT_DIR.parent.resolve())
        except ValueError:
            raise RuntimeError("supporting image escaped its staged directory")
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        if digest != entry.get("sha256"):
            raise RuntimeError("supporting image SHA-256 mismatch")
        image = bpy.data.images.load(str(source), check_existing=False)
        image.name = "INPUT_" + digest[:12] + "_" + source.name
        image.pack()

def _write_linked_source_runtime_receipt(linked_state):
    if not linked_state:
        return
    import json
    source_objects = linked_state["source_objects"]
    live_objects = [obj for obj in source_objects if obj.name in bpy.data.objects]
    generated_objects = [
        obj for obj in bpy.context.scene.objects
        if obj.name not in linked_state["source_names"]
    ]
    modified_source_objects = [
        obj.name
        for obj, before in linked_state["source_fingerprints"]
        if obj.name in bpy.data.objects and linked_state["fingerprint"](obj) != before
    ]
    integrated_source_objects = [
        obj.name
        for obj in live_objects
        if bool(obj.get("video2blender_linked_source_integrated", False))
        and not obj.hide_render
    ]
    source_renderables = [
        obj for obj in source_objects
        if obj.type in {"MESH", "CURVE", "SURFACE", "META", "FONT"}
    ]
    live_source_renderables = [
        obj for obj in source_renderables
        if obj.name in bpy.data.objects and not obj.hide_render
    ]
    actively_used_source_renderables = sorted(
        {
            obj.name
            for obj in live_source_renderables
            if (
                obj.name in modified_source_objects
                or obj.name in integrated_source_objects
            )
        }
    )
    actively_used = bool(live_source_renderables) and bool(
        actively_used_source_renderables
    )
    status = "loaded_and_used" if actively_used else (
        "loaded_but_unmodified" if live_objects else "loaded_but_discarded"
    )
    payload = {
        "schema": "video-replay-linked-source-runtime-receipt.v1",
        "status": status,
        "selected_model_sha256": linked_state["config"].get("selected_model_sha256", ""),
        "source_object_count_loaded": len(source_objects),
        "source_object_count_preserved": len(live_objects),
        "source_renderable_object_count": len(source_renderables),
        "preserved_source_renderable_object_count": len(live_source_renderables),
        "actively_used_source_renderable_count": len(
            actively_used_source_renderables
        ),
        "actively_used_source_renderable_objects": actively_used_source_renderables[
            :256
        ],
        "preserved_source_objects": sorted(obj.name for obj in live_objects)[:256],
        "modified_source_objects": sorted(modified_source_objects)[:256],
        "integrated_source_objects": sorted(integrated_source_objects)[:256],
        "meaningful_use_evidence": (
            "source_object_modified_or_explicitly_integrated_v2"
        ),
        "generated_or_supplemental_object_count": len(generated_objects),
        "generated_or_supplemental_objects": sorted(obj.name for obj in generated_objects)[:256],
        "usage_policy": "video_primary_linked_asset_knowledge_assisted_v1",
    }
    (OUTPUT_DIR / "linked_source_runtime_receipt.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )

def _renderable_objects():
    return [o for o in bpy.context.scene.objects if o.type in {"MESH", "CURVE", "SURFACE", "META", "FONT"} and o.visible_get() and not o.hide_render]

def _bbox(objects):
    mins = Vector((math.inf, math.inf, math.inf))
    maxs = Vector((-math.inf, -math.inf, -math.inf))
    for obj in objects:
        for corner in obj.bound_box:
            p = obj.matrix_world @ Vector(corner)
            mins.x = min(mins.x, p.x); mins.y = min(mins.y, p.y); mins.z = min(mins.z, p.z)
            maxs.x = max(maxs.x, p.x); maxs.y = max(maxs.y, p.y); maxs.z = max(maxs.z, p.z)
    return mins, maxs

def _look_at(obj, target):
    direction = target - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

def _attest_exact_gpu_process():
    import os as _os
    if _video2blender_device_policy() == "local":
        return ""
    expected = _os.environ.get("TOTAL_ASSET_EXPECTED_GPU_UUID", "").strip().lower()
    if not expected.startswith("gpu-"):
        raise RuntimeError(
            "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED expected_gpu_uuid_missing"
        )
    _marker = _os.environ.get(
        "VIDEO2BLENDER_GPU_PROCESS_ATTESTED", ""
    ).strip()
    _marker_uuid = _os.environ.get(
        "VIDEO2BLENDER_GPU_PROCESS_ATTESTED_UUID", ""
    ).strip().lower()
    if _marker != "1" or _marker_uuid != expected:
        raise RuntimeError(
            "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
            f"expected_gpu_uuid={expected} "
            f"process_monitor_marker={_marker or 'missing'} "
            f"process_monitor_uuid={_marker_uuid or 'missing'}"
        )
    return expected

def _video2blender_device_policy():
    policy = __import__("os").environ.get("BLENDER_PIPELINE_RENDER_DEVICE_POLICY", "strict").strip().lower()
    if policy not in {"strict", "local"}:
        raise RuntimeError("unsupported render device policy: " + policy)
    return policy

def _video2blender_local_cycles(scene):
    backend = __import__("os").environ.get("VIDEO2BLENDER_CYCLES_BACKEND", "CPU").strip().upper()
    if backend == "CPU":
        scene.cycles.device = "CPU"
        return
    if backend not in {"CUDA", "OPTIX", "METAL", "HIP", "ONEAPI"}:
        raise RuntimeError("unsupported local Cycles backend: " + backend)
    addon = bpy.context.preferences.addons.get("cycles")
    if addon is None:
        raise RuntimeError("Cycles addon is unavailable")
    prefs = addon.preferences
    prefs.compute_device_type = backend
    prefs.get_devices()
    devices = list(prefs.devices)
    selected = [device for device in devices if str(device.type).upper() == backend]
    if not selected:
        raise RuntimeError("requested local Cycles backend has no devices: " + backend)
    for device in devices:
        device.use = device in selected
    scene.cycles.device = "GPU"

def _video2blender_local_device_evidence(scene):
    evidence = {
        "render_device_policy": "local",
        "device_evidence": "blender_runtime_configuration_not_exact_gpu_attestation",
        "render_device": "renderer_managed",
        "cycles_backend": "",
        "gpu_process_attested": False,
        "observed_gpu_uuid": "",
        "devices": [],
    }
    if scene.render.engine == "CYCLES":
        evidence["render_device"] = str(scene.cycles.device)
        if str(scene.cycles.device) == "CPU":
            evidence["cycles_backend"] = "CPU"
            evidence["devices"] = [{"type": "CPU", "use": True}]
        else:
            addon = bpy.context.preferences.addons.get("cycles")
            prefs = addon.preferences if addon is not None else None
            evidence["cycles_backend"] = str(getattr(prefs, "compute_device_type", ""))
            evidence["devices"] = [
                {"name": str(device.name), "type": str(device.type), "use": bool(device.use)}
                for device in getattr(prefs, "devices", []) if device.use
            ]
    else:
        try:
            import gpu
            evidence["graphics_runtime"] = {
                "backend": str(gpu.platform.backend_type_get()),
                "renderer": str(gpu.platform.renderer_get()),
                "vendor": str(gpu.platform.vendor_get()),
            }
        except (ImportError, AttributeError, RuntimeError):
            evidence["graphics_runtime"] = {"status": "unavailable"}
    return evidence

def _assert_render_result_not_black(_render_path=None):
    # Blender 5.1 background renders from a non-main scene can leave the
    # in-memory Render Result pixel collection empty even though write_still
    # produced a valid image.  The published file is the real contract, so
    # validate that file when one is available.
    _loaded_from_disk = False
    if _render_path is not None:
        try:
            _image = bpy.data.images.load(
                str(_render_path),
                check_existing=False,
            )
            _loaded_from_disk = True
        except Exception as _exc:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_OUTPUT_BLACK "
                f"render_file_unreadable={type(_exc).__name__}"
            ) from _exc
    else:
        _image = bpy.data.images.get("Render Result")
        if _image is None:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_OUTPUT_BLACK render_result_missing"
            )
    try:
        _pixels = list(_image.pixels)
    finally:
        if _loaded_from_disk:
            bpy.data.images.remove(_image)
    _count = len(_pixels) // 4
    _stride = max(1, _count // 16384)
    _lumas = []
    for _index in range(0, _count, _stride):
        _offset = _index * 4
        if float(_pixels[_offset + 3]) <= 0.01:
            continue
        _red, _green, _blue = (
            float(_pixels[_offset]),
            float(_pixels[_offset + 1]),
            float(_pixels[_offset + 2]),
        )
        _lumas.append(
            max(0.0, 0.2126 * _red + 0.7152 * _green + 0.0722 * _blue)
        )
    _mean = sum(_lumas) / max(len(_lumas), 1)
    _maximum = max(_lumas, default=0.0)
    _range = _maximum - min(_lumas, default=0.0)
    if _mean < 0.0002 or _maximum < 0.002 or _range < 0.0001:
        raise RuntimeError(
            "VIDEO_REPLAY_RENDER_OUTPUT_BLACK "
            f"mean_luma={_mean:.8f} max_luma={_maximum:.8f} "
            f"luma_range={_range:.8f}"
        )
    return {
        "mean_luma": round(_mean, 8),
        "max_luma": round(_maximum, 8),
        "luma_range": round(_range, 8),
    }

def _ensure_camera_lights_and_outputs():
    objects = _renderable_objects()
    if not objects:
        raise RuntimeError("build_scene produced no renderable objects")
    mins, maxs = _bbox(objects)
    center = (mins + maxs) * 0.5
    size = maxs - mins
    radius = max(size.length * 0.5, 0.6)
    for obj in list(bpy.context.scene.objects):
        if obj.type in {"CAMERA", "LIGHT"}:
            bpy.data.objects.remove(obj, do_unlink=True)
    data = bpy.data.cameras.new("Paper12_Camera")
    cam = bpy.data.objects.new("Paper12_Camera", data)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam
    cam = bpy.context.scene.camera
    cam.data.type = "ORTHO"
    ortho_scale_mult = float(__import__("os").environ.get("BLENDER_PIPELINE_ORTHO_SCALE_MULT", "1.45"))
    cam.data.ortho_scale = max(size.x, size.y, size.z, 1.0) * ortho_scale_mult
    cam_vec_text = __import__("os").environ.get("BLENDER_PIPELINE_CAMERA_VECTOR", "1.8,-2.4,1.25")
    try:
        cam_vec = Vector(tuple(float(x.strip()) for x in cam_vec_text.split(",")[:3]))
    except Exception:
        cam_vec = Vector((1.8, -2.4, 1.25))
    cam.location = center + cam_vec.normalized() * radius * 3.2
    _look_at(cam, center)
    light_scale = float(__import__("os").environ.get("BLENDER_PIPELINE_LIGHT_SCALE", "1.0"))
    for name, offset, energy in [
        ("Key", Vector((2.5, -3.0, 3.0)), 500),
        ("Fill", Vector((-2.4, 2.2, 2.0)), 160),
        ("Rim", Vector((-2.0, -1.8, 2.5)), 220),
    ]:
        light_data = bpy.data.lights.new(name, "AREA")
        light = bpy.data.objects.new(name, light_data)
        bpy.context.collection.objects.link(light)
        light.location = center + offset.normalized() * radius * 3.0
        light_data.energy = energy * light_scale
        light_data.size = max(radius * 1.8, 1.8)
        _look_at(light, center)
    scene = bpy.context.scene
    if scene.world is None:
        # The canonical blank has no world and model code cannot create one.
        # Supply neutral presentation illumination so transmissive assets have
        # an environment to reflect/refract; never replace an authored world.
        scene.world = bpy.data.worlds.new("Pipeline_Neutral_World")
        scene.world.use_nodes = True
        _background = scene.world.node_tree.nodes.get("Background")
        _background.inputs["Color"].default_value = (0.18, 0.18, 0.18, 1.0)
        _background.inputs["Strength"].default_value = 0.7
    _render_default_samples = "160" if __import__("os").environ.get("BLENDER_PIPELINE_QUALITY_PROFILE", "draft").lower() == "final" else "48"
    _render_samples = int(__import__("os").environ.get("BLENDER_PIPELINE_RENDER_SAMPLES", _render_default_samples))
    _render_engine = __import__("os").environ.get("VIDEO2BLENDER_RENDER_ENGINE", "EEVEE").strip().upper()
    if _render_engine == "CYCLES" and _video2blender_device_policy() == "local":
        scene.render.engine = "CYCLES"
        scene.cycles.samples = _render_samples
        scene.cycles.use_denoising = True
        _video2blender_local_cycles(scene)
    elif _render_engine == "CYCLES":
        if __import__("os").environ.get("VIDEO2BLENDER_CYCLES_GPU_VERIFIED", "0") != "1":
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
                "generation_cycles_gpu_proof_missing"
            )
        scene.render.engine = "CYCLES"
        scene.cycles.samples = _render_samples
        scene.cycles.use_denoising = True
        _backend = __import__("os").environ.get(
            "VIDEO2BLENDER_CYCLES_BACKEND", ""
        ).strip().upper()
        if _backend not in {"CUDA", "OPTIX"}:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
                f"unsupported_cycles_backend={_backend or 'empty'}"
            )
        _addon = bpy.context.preferences.addons.get("cycles")
        if not _addon:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED cycles_addon_missing"
            )
        try:
            _addon.preferences.compute_device_type = _backend
            _addon.preferences.get_devices()
            _devices = list(_addon.preferences.devices)
        except Exception as _exc:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
                f"cycles_device_enumeration={type(_exc).__name__}"
            ) from _exc
        _gpu_devices = [
            _device for _device in _devices
            if str(getattr(_device, "type", "")).upper() == _backend
        ]
        if len(_gpu_devices) != 1:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
                f"{_backend.lower()}_gpu_count={len(_gpu_devices)} expected=1"
            )
        _selected_device = _gpu_devices[0]
        for _device in _devices:
            _device.use = _device is _selected_device
        if any(
            bool(getattr(_device, "use", False))
            for _device in _devices
            if str(getattr(_device, "type", "")).upper() == "CPU"
        ):
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
                "cycles_cpu_device_enabled"
            )
        scene.cycles.device = "GPU"
    else:
        if _render_engine not in {
            "EEVEE", "BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"
        }:
            raise RuntimeError(
                "VIDEO_REPLAY_RENDER_ENGINE_ATTESTATION_FAILED "
                f"unsupported_selected_engine={_render_engine or 'empty'}"
            )
        try:
            scene.render.engine = (
                "BLENDER_EEVEE"
                if _render_engine == "BLENDER_EEVEE"
                else "BLENDER_EEVEE_NEXT"
            )
        except (TypeError, ValueError):
            scene.render.engine = "BLENDER_EEVEE"
        if hasattr(scene, "eevee"):
            scene.eevee.taa_render_samples = max(_render_samples, 64)
    scene.render.resolution_x = int(__import__("os").environ.get("BLENDER_PIPELINE_RENDER_W", "1280"))
    scene.render.resolution_y = int(__import__("os").environ.get("BLENDER_PIPELINE_RENDER_H", "720"))
    # This camera was just created by the trusted wrapper, not authored by
    # the learner. Fit the evaluated projected bounds at the final aspect.
    _framing = fit_orthographic_camera(scene, cam, objects, margin=0.07)
    (OUTPUT_DIR / "camera_framing_receipt.json").write_text(
        __import__("json").dumps(_framing, indent=2), encoding="utf-8"
    )
    # Blender 5 removed/renamed parts of the legacy Filmic enum. Setting a
    # missing enum can abort the Python script while Blender still exits 0,
    # leaving no asset.blend behind. Prefer the current transform while
    # retaining compatibility with older production runtimes.
    for _view_transform in ("AgX", "Filmic", "Standard"):
        try:
            scene.view_settings.view_transform = _view_transform
            break
        except (TypeError, ValueError):
            pass
    for _look in ("AgX - Medium High Contrast", "Medium High Contrast", "None"):
        try:
            scene.view_settings.look = _look
            break
        except (TypeError, ValueError):
            pass
    scene.view_settings.exposure = float(
        __import__("os").environ.get("BLENDER_PIPELINE_EXPOSURE", "0.15")
    )
    world_color = __import__("os").environ.get("BLENDER_PIPELINE_WORLD_COLOR", "").strip()
    if world_color and scene.world:
        try:
            vals = tuple(float(x.strip()) for x in world_color.split(",")[:3])
            if len(vals) == 3:
                scene.world.color = vals
        except Exception:
            pass
    scene.render.film_transparent = __import__("os").environ.get("BLENDER_PIPELINE_FILM_TRANSPARENT", "1") != "0"
    # Preserve the editable asset before producing the auxiliary preview.
    # Some linked Blender files expose a source-specific ImageFormatSettings
    # enum containing only FFMPEG.  Assigning PNG then raises TypeError while
    # Blender itself can still exit 0, which used to lose the entire result.
    bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT_DIR / "asset.blend"))
    _preview = OUTPUT_DIR / "render.png"
    try:
        scene.render.image_settings.file_format = "PNG"
        scene.render.image_settings.color_mode = "RGBA"
        scene.render.filepath = str(_preview)
        bpy.ops.render.render(write_still=True)
    except (TypeError, ValueError):
        # Render a one-frame movie and extract its first frame.  This path
        # keeps the source scene's constrained FFMPEG enum intact while still
        # satisfying the deterministic render.png review contract.
        import shutil as _shutil
        import subprocess as _subprocess
        _preview_movie = OUTPUT_DIR / "render_preview.mp4"
        _frame_start, _frame_end = scene.frame_start, scene.frame_end
        try:
            scene.render.image_settings.file_format = "FFMPEG"
            scene.render.ffmpeg.format = "MPEG4"
            scene.render.ffmpeg.codec = "H264"
            scene.render.ffmpeg.constant_rate_factor = "HIGH"
            scene.render.filepath = str(_preview_movie)
            scene.frame_start = scene.frame_current
            scene.frame_end = scene.frame_current
            bpy.ops.render.render(animation=True)
            _ffmpeg = (
                __import__("os").environ.get("TOTAL_ASSET_FFMPEG")
                or _shutil.which("ffmpeg")
            )
            if not _ffmpeg:
                raise RuntimeError("ffmpeg is unavailable for constrained still output")
            _subprocess.run(
                [_ffmpeg, "-y", "-i", str(_preview_movie), "-frames:v", "1", str(_preview)],
                check=True,
                stdout=_subprocess.DEVNULL,
                stderr=_subprocess.DEVNULL,
            )
        finally:
            scene.frame_start, scene.frame_end = _frame_start, _frame_end
            _preview_movie.unlink(missing_ok=True)
    _preview_visual = _assert_render_result_not_black(_preview)
    _observed_gpu_uuid = _attest_exact_gpu_process()
    import json as _json
    _generation_receipt = {
        "schema": "video-replay-generation-render-receipt.v1",
        "render_engine": scene.render.engine,
        "cycles_backend": (
            __import__("os").environ.get(
                "VIDEO2BLENDER_CYCLES_BACKEND", ""
            ).strip().upper()
            if scene.render.engine == "CYCLES"
            else ""
        ),
        "cycles_cpu_fallback_allowed": False,
        "gpu_process_attested": True,
        "observed_gpu_uuid": _observed_gpu_uuid,
        "visual_probe": {"passed": True, **_preview_visual},
        "render_device_policy": _video2blender_device_policy(),
        **(_video2blender_local_device_evidence(scene) if _video2blender_device_policy() == "local" else {}),
    }
    _generation_receipt_path = OUTPUT_DIR / "generation_render_receipt.json"
    _generation_receipt_tmp = OUTPUT_DIR / ".generation_render_receipt.json.tmp"
    _generation_receipt_tmp.write_text(
        _json.dumps(
            _generation_receipt,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
        ) + "\n",
        encoding="utf-8",
    )
    _generation_receipt_tmp.replace(_generation_receipt_path)


# ---- trusted camera projection fitting ----
"""Projection-aware fitting for pipeline-owned orthographic cameras only."""


import math


def orthographic_scale_factor(bounds, *, margin: float = 0.07) -> float:
    """Zoom out enough to put projected bounds inside a safe camera margin.

    Bounds are raw normalized camera coordinates (left, right, bottom, top),
    not clamped pixel coordinates. Existing orientation and center are kept.
    The camera's projection already accounts for aspect and pixel aspect.
    """
    if not 0.0 <= margin < 0.5:
        raise ValueError("camera margin must be in [0, 0.5)")
    if len(bounds) != 4 or not all(math.isfinite(float(v)) for v in bounds):
        raise ValueError("camera projection bounds must contain four finite values")
    left, right, bottom, top = (float(value) for value in bounds)
    if left > right or bottom > top:
        raise ValueError("camera projection bounds are inverted")
    half_frame = 0.5 - margin
    return max(
        1.0,
        (0.5 - left) / half_frame,
        (right - 0.5) / half_frame,
        (0.5 - bottom) / half_frame,
        (top - 0.5) / half_frame,
    )


def fit_orthographic_camera(scene, camera, objects, *, margin: float = 0.07):
    """Fit evaluated object boxes without changing objects or camera angle.

    Call after selecting the output resolution and camera orientation. This
    helper deliberately rejects perspective cameras; preserving an authored
    perspective composition is a separate source-aware decision.
    """
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    if camera.type != "CAMERA" or camera.data.type != "ORTHO":
        raise ValueError("projection fitting requires an orthographic camera")
    objects = list(objects)
    if not objects:
        raise ValueError("projection fitting requires at least one framing object")
    if not math.isfinite(camera.data.ortho_scale) or camera.data.ortho_scale <= 0:
        raise ValueError("orthographic scale must be positive and finite")
    bpy.context.view_layer.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()

    def projected_bounds():
        points = []
        for obj in objects:
            evaluated = obj.evaluated_get(depsgraph)
            for corner in evaluated.bound_box:
                point = world_to_camera_view(
                    scene, camera, evaluated.matrix_world @ Vector(corner)
                )
                if not all(math.isfinite(value) for value in point) or point.z <= 0:
                    raise ValueError(
                        "framing object lies behind or outside a valid camera projection"
                    )
                points.append(point)
        return (
            min(point.x for point in points),
            max(point.x for point in points),
            min(point.y for point in points),
            max(point.y for point in points),
        )

    before = projected_bounds()
    original_scale = float(camera.data.ortho_scale)
    factor = orthographic_scale_factor(before, margin=margin)
    if factor > 1.0:
        camera.data.ortho_scale = original_scale * factor * 1.000001
        bpy.context.view_layer.update()
    after = projected_bounds()
    epsilon = 1e-5
    if not (
        after[0] >= margin - epsilon
        and after[1] <= 1 - margin + epsilon
        and after[2] >= margin - epsilon
        and after[3] <= 1 - margin + epsilon
    ):
        raise RuntimeError(
            "orthographic camera fit did not contain the framing objects"
        )
    return {
        "schema": "video-replay-camera-framing.v1",
        "method": "evaluated_bbox_raw_camera_projection",
        "camera": camera.name,
        "object_count": len(objects),
        "margin": margin,
        "projection_before": list(before),
        "projection_after": list(after),
        "scale_before": original_scale,
        "scale_after": float(camera.data.ortho_scale),
        "adjusted": factor > 1.0,
        "passed": True,
    }


# ---- isolated model-generated scene builder ----

# Execute model output without sharing the deterministic wrapper namespace.
import builtins as _video2blender_builtins

_video2blender_allowed_import_roots = ('bmesh', 'bpy', 'colorsys', 'math', 'mathutils', 'random')

def _video2blender_safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    root = str(name or "").partition(".")[0]
    if level or root not in _video2blender_allowed_import_roots:
        raise ImportError("generated import is not allowed: " + str(name))
    imported = _video2blender_builtins.__import__(
        name, globals, locals, fromlist, level
    )
    if root == "bpy":
        return _video2blender_safe_bpy
    return imported

class _Video2BlenderSafeBpy:
    __slots__ = ("_video2blender_value", "_video2blender_path")

    def __init__(self, value, path=("bpy",)):
        object.__setattr__(self, "_video2blender_value", value)
        object.__setattr__(self, "_video2blender_path", tuple(path))

    def __getattribute__(self, name):
        if str(name).startswith("_"):
            raise AttributeError("generated bpy private access is forbidden")
        value = object.__getattribute__(self, "_video2blender_value")
        path = object.__getattribute__(self, "_video2blender_path")
        candidate = (*path, str(name))
        if (
            name == "app"
            or "texts" in candidate
            or "script" in candidate
            or candidate[-1] in (
                "console", "extension", "extensions", "preferences",
                "text",
            )
            or "driver" in candidate[-1].lower()
            or candidate[-1] in (
                "addon_enable", "addon_install", "as_module",
                "context_set_value", "driver", "driver_add", "execfile",
                "load_scripts", "modules_from_path", "open_mainfile",
                "package_install", "python_file_run",
                "read_factory_settings", "read_factory_userpref",
                "read_homefile", "recover_auto_save",
                "recover_last_session",
            )
            or (
                len(candidate) >= 3
                and candidate[1] == "ops"
                and candidate[2] in (
                    "console", "extension", "extensions", "preferences"
                )
            )
            or (
                len(candidate) >= 3
                and candidate[1] == "ops"
                and candidate[2] == "text"
            )
        ):
            raise AttributeError(
                "generated Blender text/script execution is forbidden"
            )
        result = getattr(value, name)
        if (
            candidate == ("bpy", "data")
            or (
                candidate[:2] == ("bpy", "ops")
                and len(candidate) <= 3
            )
            or candidate == ("bpy", "utils")
        ):
            return _Video2BlenderSafeBpy(result, candidate)
        return result

_video2blender_safe_bpy = _Video2BlenderSafeBpy(bpy)

_video2blender_safe_builtins = dict(vars(_video2blender_builtins))
for _video2blender_name in (
    "breakpoint", "compile", "eval", "exec", "exit", "globals", "help",
    "input", "locals", "open", "quit", "setattr", "delattr", "vars"
):
    _video2blender_safe_builtins.pop(_video2blender_name, None)
_video2blender_safe_builtins["__import__"] = _video2blender_safe_import
_video2blender_generated_namespace = {
    "__builtins__": _video2blender_safe_builtins,
    "__name__": "__video2blender_generated__",
    "bpy": _video2blender_safe_bpy,
    "math": math,
    "Vector": Vector,
}
_video2blender_generated_source = "import bpy\nimport math\nimport colorsys\n\n\ndef _set_input(node, names, value):\n    for name in names:\n        socket = node.inputs.get(name)\n        if socket is not None:\n            socket.default_value = value\n            return socket\n    return None\n\n\ndef _new_mask_image(name, size=64, sparse=False):\n    image = bpy.data.images.get(name)\n    if image is None:\n        image = bpy.data.images.new(name, width=size, height=size, alpha=True)\n    pixels = [0.0] * (size * size * 4)\n    for y in range(size):\n        for x in range(size):\n            value = 0.0\n            if sparse:\n                stroke_a = 9 < x < 54 and abs(y - (18 + int(5.0 * math.sin(x * 0.22)))) < 2\n                stroke_b = 16 < x < 48 and abs(y - (42 + int(4.0 * math.sin(x * 0.31)))) < 1\n                fleck = ((x * 17 + y * 31) % 211) < 3\n                value = 1.0 if stroke_a or stroke_b or fleck else 0.0\n            i = (y * size + x) * 4\n            pixels[i] = value\n            pixels[i + 1] = value\n            pixels[i + 2] = value\n            pixels[i + 3] = 1.0\n    image.pixels.foreach_set(pixels)\n    image.update()\n    image.pack()\n    return image\n\n\ndef _make_procedural_material(name, palette, style, mask_image=None):\n    material = bpy.data.materials.get(name) or bpy.data.materials.new(name)\n    material.use_nodes = True\n    material.diffuse_color = (*palette[0], 1.0)\n    nodes = material.node_tree.nodes\n    links = material.node_tree.links\n    nodes.clear()\n\n    output = nodes.new('ShaderNodeOutputMaterial')\n    output.name = 'Material Output'\n    output.location = (1040, 80)\n\n    principled = nodes.new('ShaderNodeBsdfPrincipled')\n    principled.name = 'Principled BSDF'\n    principled.location = (440, 100)\n    _set_input(principled, ['Roughness'], 0.58)\n    _set_input(principled, ['Metallic'], 0.0)\n\n    texcoord = nodes.new('ShaderNodeTexCoord')\n    texcoord.name = 'Texture Coordinate'\n    texcoord.location = (-1240, 160)\n\n    mapping = nodes.new('ShaderNodeMapping')\n    mapping.name = 'Mapping'\n    mapping.vector_type = 'POINT'\n    mapping.location = (-1040, 160)\n    links.new(texcoord.outputs['Generated'], mapping.inputs['Vector'])\n\n    gradient = nodes.new('ShaderNodeTexGradient')\n    gradient.name = 'Gradient Texture'\n    gradient.gradient_type = 'LINEAR'\n    gradient.location = (-820, 440)\n    links.new(mapping.outputs['Vector'], gradient.inputs['Vector'])\n\n    base_voronoi = nodes.new('ShaderNodeTexVoronoi')\n    base_voronoi.name = 'Base Color Voronoi Texture'\n    base_voronoi.voronoi_dimensions = '4D'\n    base_voronoi.feature = 'F1'\n    base_voronoi.distance = 'EUCLIDEAN'\n    base_voronoi.location = (-820, 650)\n    if 'W' in base_voronoi.inputs:\n        base_voronoi.inputs['W'].default_value = 0.0\n    if 'Scale' in base_voronoi.inputs:\n        base_voronoi.inputs['Scale'].default_value = 607.6\n    if 'Randomness' in base_voronoi.inputs:\n        base_voronoi.inputs['Randomness'].default_value = 1.0\n    links.new(mapping.outputs['Vector'], base_voronoi.inputs['Vector'])\n\n    base_mix = nodes.new('ShaderNodeMixRGB')\n    base_mix.name = 'Base Color Mix'\n    base_mix.blend_type = 'MULTIPLY'\n    base_mix.inputs[0].default_value = 0.85\n    base_mix.inputs[1].default_value = (*palette[0], 1.0)\n    base_mix.inputs[2].default_value = (*palette[1], 1.0)\n    base_mix.location = (-350, 430)\n    links.new(gradient.outputs['Color'], base_mix.inputs[1])\n    links.new(base_voronoi.outputs['Distance'], base_mix.inputs[2])\n\n    color_ramp = nodes.new('ShaderNodeValToRGB')\n    color_ramp.name = 'Base ColorRamp'\n    color_ramp.location = (-110, 430)\n    color_ramp.color_ramp.interpolation = 'B_SPLINE'\n    color_ramp.color_ramp.elements[0].position = 0.329\n    color_ramp.color_ramp.elements[0].color = (*palette[0], 1.0)\n    color_ramp.color_ramp.elements[1].position = 0.72\n    color_ramp.color_ramp.elements[1].color = (*palette[1], 1.0)\n    links.new(base_mix.outputs['Color'], color_ramp.inputs['Fac'])\n    links.new(color_ramp.outputs['Color'], principled.inputs['Base Color'])\n\n    noise = nodes.new('ShaderNodeTexNoise')\n    noise.name = 'Noise Texture'\n    noise.noise_dimensions = '3D'\n    noise.location = (-820, -180)\n    if 'Scale' in noise.inputs:\n        noise.inputs['Scale'].default_value = 4.7\n    if 'Detail' in noise.inputs:\n        noise.inputs['Detail'].default_value = 15.0\n    if 'Roughness' in noise.inputs:\n        noise.inputs['Roughness'].default_value = 0.5\n    if 'Distortion' in noise.inputs:\n        noise.inputs['Distortion'].default_value = 0.0\n    links.new(mapping.outputs['Vector'], noise.inputs['Vector'])\n\n    geometry = nodes.new('ShaderNodeNewGeometry')\n    geometry.name = 'Geometry'\n    geometry.location = (-820, -420)\n\n    linear = nodes.new('ShaderNodeMixRGB')\n    linear.name = 'Linear Light'\n    linear.label = 'Geometry Normal + Noise Color, Fac 0.942'\n    linear.blend_type = 'LINEAR_LIGHT'\n    linear.inputs[0].default_value = 0.942\n    linear.use_clamp = False\n    linear.location = (-500, -250)\n    links.new(geometry.outputs['Normal'], linear.inputs[1])\n    links.new(noise.outputs['Color'], linear.inputs[2])\n\n    normal_voronoi = nodes.new('ShaderNodeTexVoronoi')\n    normal_voronoi.name = 'Normal Voronoi Texture'\n    normal_voronoi.voronoi_dimensions = '4D'\n    normal_voronoi.feature = 'F1'\n    normal_voronoi.distance = 'MINKOWSKI'\n    normal_voronoi.location = (-220, -220)\n    if 'W' in normal_voronoi.inputs:\n        normal_voronoi.inputs['W'].default_value = -0.1\n    if 'Scale' in normal_voronoi.inputs:\n        normal_voronoi.inputs['Scale'].default_value = 2.3\n    if normal_voronoi.inputs.get('Exponent'):\n        if 'Exponent' in normal_voronoi.inputs:\n            normal_voronoi.inputs['Exponent'].default_value = 0.5\n    if 'Randomness' in normal_voronoi.inputs:\n        normal_voronoi.inputs['Randomness'].default_value = 1.0\n    links.new(linear.outputs['Color'], normal_voronoi.inputs['Vector'])\n    if normal_voronoi.outputs.get('Position') and principled.inputs.get('Normal'):\n        links.new(normal_voronoi.outputs['Position'], principled.inputs['Normal'])\n\n    toon_ramp = nodes.new('ShaderNodeValToRGB')\n    toon_ramp.name = 'Toon ColorRamp'\n    toon_ramp.color_ramp.interpolation = 'B_SPLINE'\n    toon_ramp.color_ramp.elements[0].position = 0.329\n    toon_ramp.location = (160, -460)\n\n    try:\n        shader_rgb = nodes.new('ShaderNodeShaderToRGB')\n        shader_rgb.name = 'Shader to RGB'\n        shader_rgb.location = (-60, -500)\n        links.new(principled.outputs['BSDF'], shader_rgb.inputs['Shader'])\n        links.new(shader_rgb.outputs['Color'], toon_ramp.inputs['Fac'])\n    except RuntimeError:\n        shader_rgb = nodes.new('ShaderNodeRGBToBW')\n        shader_rgb.name = 'Shader to RGB Compatibility'\n        shader_rgb.label = 'Blender 5.2 compatibility placeholder for the retained toon branch'\n        shader_rgb.location = (-60, -500)\n        links.new(base_mix.outputs['Color'], shader_rgb.inputs['Color'])\n        links.new(shader_rgb.outputs['Val'], toon_ramp.inputs['Fac'])\n\n    overlay = nodes.new('ShaderNodeMixRGB')\n    overlay.name = 'Overlay'\n    overlay.blend_type = 'OVERLAY'\n    overlay.inputs[0].default_value = 0.5\n    overlay.use_clamp = True\n    overlay.location = (390, -450)\n    links.new(toon_ramp.outputs['Color'], overlay.inputs[1])\n    links.new(color_ramp.outputs['Color'], overlay.inputs[2])\n\n    if style == 'metal':\n        _set_input(principled, ['Metallic'], 0.82)\n        _set_input(principled, ['Roughness'], 0.22)\n    elif style == 'rough':\n        _set_input(principled, ['Roughness'], 0.9)\n    elif style == 'gloss':\n        _set_input(principled, ['Metallic'], 0.32)\n        _set_input(principled, ['Roughness'], 0.12)\n        _set_input(principled, ['Coat Weight', 'Clearcoat'], 0.45)\n    elif style == 'glass':\n        _set_input(principled, ['Transmission Weight', 'Transmission'], 0.72)\n        _set_input(principled, ['Roughness'], 0.16)\n        _set_input(principled, ['IOR'], 1.45)\n    elif style == 'stone':\n        _set_input(principled, ['Roughness'], 0.82)\n\n    if mask_image is not None:\n        image_node = nodes.new('ShaderNodeTexImage')\n        image_node.name = mask_image.name\n        image_node.label = mask_image.name\n        image_node.image = mask_image\n        image_node.interpolation = 'Linear'\n        image_node.extension = 'REPEAT'\n        image_node.projection = 'FLAT'\n        image_node.location = (430, 680)\n        links.new(mapping.outputs['Vector'], image_node.inputs['Vector'])\n\n        transparent = nodes.new('ShaderNodeBsdfTransparent')\n        transparent.name = 'Transparent BSDF'\n        transparent.location = (690, -80)\n\n        mix_shader = nodes.new('ShaderNodeMixShader')\n        mix_shader.name = 'Mask Mix Shader'\n        mix_shader.location = (810, 100)\n        links.new(image_node.outputs['Color'], mix_shader.inputs[0])\n        links.new(principled.outputs['BSDF'], mix_shader.inputs[1])\n        links.new(transparent.outputs['BSDF'], mix_shader.inputs[2])\n        links.new(mix_shader.outputs['Shader'], output.inputs['Surface'])\n        material.surface_render_method = 'DITHERED'\n    else:\n        links.new(principled.outputs['BSDF'], output.inputs['Surface'])\n\n    material['tutorial_base_mix_fac'] = 0.85\n    material['tutorial_linear_light_fac'] = 0.942\n    material['tutorial_overlay_fac'] = 0.5\n    material['tutorial_colorramp_position'] = 0.329\n    material['tutorial_preserves_gradient_voronoi_normal_mask_branches'] = True\n    return material\n\n\ndef _make_backdrop_material():\n    material = bpy.data.materials.get('Preview_Backdrop_Material') or bpy.data.materials.new('Preview_Backdrop_Material')\n    material.use_nodes = True\n    bsdf = material.node_tree.nodes.get('Principled BSDF')\n    if bsdf:\n        if 'Base Color' in bsdf.inputs:\n            bsdf.inputs['Base Color'].default_value = (0.22, 0.17, 0.29, 1.0)\n        if 'Roughness' in bsdf.inputs:\n            bsdf.inputs['Roughness'].default_value = 0.93\n    material.diffuse_color = (0.22, 0.17, 0.29, 1.0)\n    return material\n\n\ndef _add_handwritten_mark(parent_sphere, location):\n    font_curve = bpy.data.curves.new('Handwritten_Blender_Curve', type='FONT')\n    font_curve.body = 'Blender'\n    font_curve.align_x = 'CENTER'\n    font_curve.align_y = 'CENTER'\n    font_curve.size = 0.34\n    font_curve.extrude = 0.006\n    font_curve.bevel_depth = 0.004\n    text = bpy.data.objects.new('Handwritten_Blender_Mark', font_curve)\n    bpy.context.collection.objects.link(text)\n    text.location = (location[0], location[1] - 0.82, location[2] + 0.04)\n    text.rotation_euler = (math.radians(90.0), 0.0, 0.0)\n    text.scale = (0.78, 0.78, 0.78)\n    white = bpy.data.materials.get('Hand_Painted_White') or bpy.data.materials.new('Hand_Painted_White')\n    white.use_nodes = True\n    bsdf = white.node_tree.nodes.get('Principled BSDF')\n    if bsdf:\n        if 'Base Color' in bsdf.inputs:\n            bsdf.inputs['Base Color'].default_value = (1.0, 0.98, 0.95, 1.0)\n        if 'Roughness' in bsdf.inputs:\n            bsdf.inputs['Roughness'].default_value = 0.25\n        _set_input(bsdf, ['Emission Color', 'Emission'], (0.55, 0.55, 0.6, 1.0))\n        _set_input(bsdf, ['Emission Strength'], 0.5)\n    font_curve.materials.append(white)\n    text['surface_detail_parent'] = parent_sphere.name\n    text['detail_type'] = 'shallow hand-painted highlight mark'\n    return text\n\n\ndef build_scene():\n    scene = bpy.context.scene\n    scene['subject_relation_decision'] = 'Twelve same-silhouette material-preview variants; no physical parent hierarchy; evidence 00:12 and 01:42 shows a persistent 3x4 comparison layout.'\n    scene['subject_instance_count'] = 12\n    scene['variant_groups'] = ['light painterly', 'dark rough', 'matte', 'stone', 'multicolor', 'glass', 'metallic', 'hand-painted highlight']\n    scene['physical_hierarchy'] = 'Independent preview spheres on one backdrop; handwritten mark is a shallow attached surface detail on mat_1.'\n    scene['evidence_timestamps'] = ['00:12', '00:24', '00:34', '00:58', '01:20', '01:42']\n\n    for obj in bpy.data.objects:\n        if obj.type in {'CAMERA', 'LIGHT'} and obj.name in {'Camera', 'Area'}:\n            obj.hide_render = True\n            obj.hide_viewport = True\n\n    source = bpy.data.objects.get('Sphere')\n    if source is None or source.type != 'MESH':\n        bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1.0)\n        source = bpy.context.object\n    source.name = 'mat_1'\n    source['video2blender_linked_source_integrated'] = True\n\n    for polygon in source.data.polygons:\n        polygon.use_smooth = True\n\n    mask = _new_mask_image('Light_mask.001', 64, True)\n    _new_mask_image('alpha.002', 64, True)\n    _new_mask_image('Light_mask.003', 64, True)\n\n    palettes = [\n        ((0.68, 0.86, 0.94), (0.96, 0.93, 0.67)),\n        ((0.05, 0.07, 0.18), (0.20, 0.05, 0.48)),\n        ((0.72, 0.35, 0.58), (0.98, 0.68, 0.80)),\n        ((0.55, 0.75, 0.88), (0.86, 0.93, 0.98)),\n        ((0.14, 0.48, 0.28), (0.45, 0.66, 0.18)),\n        ((0.10, 0.08, 0.12), (0.43, 0.34, 0.46)),\n        ((0.32, 0.34, 0.40), (0.52, 0.53, 0.58)),\n        ((0.73, 0.61, 0.58), (0.92, 0.84, 0.74)),\n        ((0.16, 0.63, 0.85), (0.96, 0.72, 0.38)),\n        ((0.95, 0.36, 0.56), (0.98, 0.72, 0.79)),\n        ((0.96, 0.65, 0.47), (0.25, 0.12, 0.72)),\n        ((0.03, 0.02, 0.18), (0.16, 0.04, 0.75)),\n    ]\n    styles = ['matte', 'rough', 'matte', 'glass', 'stone', 'rough', 'matte', 'stone', 'gloss', 'matte', 'metal', 'gloss']\n\n    positions = []\n    for row in range(3):\n        for col in range(4):\n            positions.append(((col - 1.5) * 2.05, 0.0, (1.0 - row) * 2.05))\n\n    spheres = []\n    for index in range(12):\n        if index == 0:\n            obj = source\n        else:\n            obj = source.copy()\n            obj.data = source.data.copy()\n            bpy.context.collection.objects.link(obj)\n        obj.name = 'mat_' + str(index + 1)\n        obj.location = positions[index]\n        obj.rotation_euler = (0.0, 0.0, 0.0)\n        obj.scale = (0.82, 0.82, 0.82)\n        obj.hide_render = False\n        obj.hide_viewport = False\n        obj['material_preview_variant'] = index + 1\n        obj['variant_group'] = styles[index]\n        obj['video2blender_linked_source_integrated'] = True\n        obj.data.materials.clear()\n        material_mask = mask if index in {0, 5} else None\n        material = _make_procedural_material('mat_' + str(index + 1), palettes[index], styles[index], material_mask)\n        if hasattr(obj.data, 'materials'):\n            obj.data.materials.append(material)\n        spheres.append(obj)\n\n    _add_handwritten_mark(spheres[0], positions[0])\n\n    bpy.ops.mesh.primitive_plane_add(size=2.0, location=(0.0, 0.92, 0.0), rotation=(math.radians(90.0), 0.0, 0.0))\n    backdrop = bpy.context.object\n    backdrop.name = 'Material_Library_Backdrop'\n    backdrop.scale = (4.75, 3.55, 1.0)\n    if hasattr(backdrop.data, 'materials'):\n        backdrop.data.materials.append(_make_backdrop_material())\n    backdrop['role'] = 'tutorial material-library comparison backdrop'\n\n    scene['tutorial_static_asset'] = True\n    scene['tutorial_material_count'] = 12\n    scene['texture_paint_brush'] = 'TexDraw'\n    scene['texture_paint_blend'] = 'Mix'\n    scene['texture_paint_radius_px'] = 20\n    scene['texture_paint_strength'] = 1.0\n\n    bpy.context.view_layer.objects.active = spheres[5]\n    spheres[5].select_set(True)\n"
_video2blender_builtins.exec(
    _video2blender_builtins.compile(
        _video2blender_generated_source,
        "<model-generated-blender>",
        "exec",
    ),
    _video2blender_generated_namespace,
    _video2blender_generated_namespace,
)
_video2blender_build_scene = _video2blender_generated_namespace.get(
    "build_scene"
)
_video2blender_configure_final_effect_animation = (
    _video2blender_generated_namespace.get(
        "configure_final_effect_animation"
    )
)
if not callable(_video2blender_build_scene):
    raise RuntimeError("Generated code must define build_scene()")
if (
    _video2blender_configure_final_effect_animation is not None
    and not callable(_video2blender_configure_final_effect_animation)
):
    raise RuntimeError(
        "Generated configure_final_effect_animation must be callable"
    )


# ---- deterministic output wrapper ----

if __name__ == "__main__":
    _clear_scene()
    _linked_source_state = _load_linked_source_if_configured()
    _load_supporting_images_if_configured()
    _video2blender_build_scene()
    if _video2blender_configure_final_effect_animation is not None:
        _video2blender_configure_final_effect_animation()
    _write_linked_source_runtime_receipt(_linked_source_state)
    _ensure_camera_lights_and_outputs()
