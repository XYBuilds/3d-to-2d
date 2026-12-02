# From a Blender camera to a numbered PNG sequence

Use an animated, saved Blender shot with a renderable camera, resolved scene assets and a writable project directory. The camera supplies the whole frame, including any visible foreground or background geometry. Choose a single full-frame view with no camera-switch markers or active Sequencer edit. A compositor that writes extra files needs its own export procedure. The adapter checks these conditions before the interview. Test the look on another subject using [the editable examples](examples/README.md).

## Source and independent evidence

| Decision | Evidence |
| --- | --- |
| Base size, scale, square pixels and timing | Lesson 44, 01:40–02:53, shows 2560 × 1440, a 25% test at 640 × 360, square pixels, 24 fps and frames 1–400 in steps of 1. Read the artist's project values for a new shot. |
| Opaque numbered pass | Lesson 44, 03:15–03:55, shows PNG, RGB, 8 bits and compression 15%, numbered files and playback. The file browser shows `Render/1/` and the output panel shows `Render/2/`. The source does not establish which exact pass fed the next lesson. |
| Transparent game cutout | An earlier panel in lesson 44 shows RGBA. The pixel evidence for transparency comes from the independent koi and moth exports. Choose RGBA **and** transparent film. Geometry behind the subject still appears. |
| Playback handoff | Lesson 47, 00:11–00:38, sets the canvas and 24 fps, then imports 0001–0400 as one strip. Numbered PNGs carry individual pictures. Set the consuming player's frame rate. For a source step above one, the manifest gives a sampled playback rate of source fps divided by step to preserve elapsed source time. |
| Transfer to two assets | The 8-frame koi and moth scenes both render at 320 × 240 scaled to 50%. Eight RGB koi frames and sixteen RGBA koi/moth frames were decoded at 160 × 120. Each cutout frame has transparent and opaque pixels, a complete silhouette and a subject moving in filename order. |

[Lesson 44 source note](https://github.com/XYBuilds/3d-to-2d/blob/d8dbf4eba93913e7375db39b70e332f39835af4f/docs/lessons/44/README.md) · [Lesson 47 source note](https://github.com/XYBuilds/3d-to-2d/blob/d8dbf4eba93913e7375db39b70e332f39835af4f/docs/lessons/47/README.md) · [Independent examples and measurements](examples/README.md)

## Run and inspect the pass

Select the scene and camera, then choose inclusive start/end and frame step. A step of one exports every source frame. With larger steps the last output is the last sample at or before the end. Decide base dimensions and percentage, pixel aspect and playback rate (fps divided by fps base). Choose RGB for a baked background or RGBA with transparent film for a cutout. Set PNG depth, lossless compression, portable filename prefix, minimum padding and a new output directory. The [interview](SKILL.md) presents the plan and its sources before rendering.

The exporter renders a full-frame animation in a new staging directory, checks its numbered names, opens every PNG, compares the decoded images and headers to the approved format and records alpha ranges. It saves an editable scene with the confirmed camera and a relative output pattern. A missing pose, unintended background or unexpected motion is a visual finding. Open frames in chronological order and compare the first, middle and last poses against the source camera. Place a transparent frame over a contrasting color to inspect the edges. Files from an external project remain the artist's dependencies. Keep those assets reachable when moving its edited copy.

Use the published folder's `settings.json` to recover the offer, source fingerprint, input color settings, proposed and final values, Blender readbacks, playback rate and each PNG's decoded properties. Open `scene.blend` to change the animation or camera. For timing in Blender's Sequencer, import the numbered PNGs together and use the intended playback rate. Video encoding and the portrait edit in lesson 47 are subsequent operations.
