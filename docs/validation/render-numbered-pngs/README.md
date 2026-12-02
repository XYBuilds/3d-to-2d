# Installed numbered-PNG export trial

A fresh interactive Codex CLI discovered the English [Render numbered PNGs skill](../../../skills/render-numbered-pngs/README.md) from a Chinese request to deliver transparent game frames at 24 fps. The independent project contained the installed package and an editable copy of the self-authored moth. In that copy the saved scene view was `Standard` and PNG color management was set to `Override` with the `Raw` view transform. These two changes to the example reproduce the test input. Each of the three turns used `gpt-6.2-astra` at `high`. The game directory contained no course footage or course assets. The host's course volume remained mounted. [Session, requests, replies, tool calls and file inventories](session.json)

| Turn | Artist action | Observable result |
| --- | --- | --- |
| 1 | Asked for transparent numbered PNGs from `moth.blend` at 24 fps | The adapter inspected the saved scene. The reply displayed all 30 items, including the project camera, the requested channels, transparent film and rate, the verified four-digit padding, a missing destination, and the effective PNG output color settings. The offer showed `OVERRIDE` and `Raw`. All 35 original files retained their hashes. |
| 2 | Confirmed P01–P10, including the project's 50% scale | The adapter reported those ten choices. The project inventory still contained only the same 35 files. Neither turn invoked the exporter or a renderer. |
| 3 | Changed P10 to 75%, confirmed the other settings and supplied `art/flight` | The installed adapter exported eight 240 × 180 PNGs, plus an editable scene and a settings record. All 35 original files retained their hashes. [Final choices and decoded frames](flight/settings.json) |

The installed skill matched the Git blobs from commit `180844b594eb`. The receipt records the three actual turn contexts for fresh session `01a23839-cf89-7c21-adf7-fcf14daf5b21`, the provider response IDs and each installed file's SHA-256. The three-turn receipt uses `<game>` for the local trial root. The earlier development run exposed a Windows staging-directory permission failure and an output pattern still pointing to staging. After correcting both, the trial above used a fresh project, package and CLI session. It completed through the adapter's standard export command.

## Inspect the result

| First pose | Fourth pose | Final pose |
| --- | --- | --- |
| ![Moth at frame 1](flight/moth-0001.png) | ![Moth at frame 4](flight/moth-0004.png) | ![Moth at frame 8](flight/moth-0008.png) |

All eight images decode as 8-bit RGBA with alpha from 0 to 255. The full silhouettes stay inside the frame and their measured centers move from x = 80.09 to 156.24 in filename order. At 24 fps the eight images play for one third of a second. Open the [editable result](flight/scene.blend) to inspect its camera, animation and relative output pattern, `//moth-####`. A new directory containing only that blend rendered all eight images again. The relocated scene retained the `Standard` scene view and `Raw` output override. The decoded pixels matched the trial output on every channel. [Relocated comparison](relocated.json)

The [separate fixture comparison](../../../skills/render-numbered-pngs/examples/README.md) contains 24 additional frames and two editable scenes at 160 × 120. Compare the koi's baked RGB background and its RGBA cutout in the same pose, then examine the moth's wing movement.

| RGB, baked background | RGBA, transparent film |
| --- | --- |
| ![Koi frame 4, RGB](../../../skills/render-numbered-pngs/examples/koi/opaque/koi-0004.png) | ![Koi frame 4, RGBA](../../../skills/render-numbered-pngs/examples/koi/cutout/koi-0004.png) |

## Repeat the checks

From the repository root, run the image checks with Python and Pillow. The independent reader decodes every shipped PNG, checks the format and sequence, and tests the expected movement of these two specific animations. Blender independently reopens the saved trial scene.

```sh
python docs/validation/render-numbered-pngs/verify.py --trial-output docs/validation/render-numbered-pngs/flight
blender --factory-startup --disable-autoexec -b docs/validation/render-numbered-pngs/flight/scene.blend --python-exit-code 1 -P docs/validation/render-numbered-pngs/verify_scene.py
```

The earlier 22-choice acceptance used the original moth's scene color settings. Its session and outputs are archived with the tested package. [Earlier trial](https://github.com/XYBuilds/3d-to-2d/tree/d8dbf4eba93913e7375db39b70e332f39835af4f/docs/validation/render-numbered-pngs)
