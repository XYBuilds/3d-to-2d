# Lesson 29 · Distant sky layers and shaded cloud puffs

The B471 English original `29.mp4` shows two ways to give a sky motion. Move existing artwork slowly for a far skyline, or adjust the edge image, lighting and noise on an existing shaded cloud for a nearer puff.

**Starting state.** For the skyline, use a camera composition and an editable mesh carrying cloud artwork. At 00:10 the source shows `oasis.blend`. At 00:31 the selected painted cloud band belongs to `Village_road.blend`. The distant cloud example identifies the object `cloud_2.001` and the artwork `cloud_2.png`. The second exercise opens with a developed material in `Cloud_fx.blend`. The local companion contains `Cloud_anime` and the packed images `cloud_texture.png` (2048 × 2048) and `cloud_normal.png` (1080 × 1080).

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:00–00:43 | Place a cloud image behind the landscape and judge its motion in camera view. At 00:31 the selection outline follows a discrete band above the red hills. Move the layer only enough to read as distant. The lesson gives no universal distance per frame. |
| 00:43–00:53 | Add a relative shape key to the editable cloud mesh for internal motion. Move part of the outline in Edit Mode and compare changes with **Value**. The keyed range, timing and interpolation for a finished sky are user choices. |
| 00:53–01:19 | Locate the existing edge-image branch in the cloud shader. At 01:12 the file browser identifies `cloud_texture.png`. Swap in an image with the desired edge breakup, then inspect the cloud's silhouette and holes at the intended scale. |
| 01:19–01:39 | Adjust the cloud lighting colors and the red channel of the object's **Viewport Display** color. At 01:20 the cyan-lit lobes remain distinct from the purple shadows. The `Light` frame shapes the material's light response. |
| 01:39–01:46 | In the `Noise` frame set `Noise Texture` to **4D** and drive **W**. At 01:42, **W 1.210** is a driven value, **Scale 5.700**, **Detail 2.000** and **Roughness 0.500**. The companion stores `frame/100` for the noise's fourth input coordinate and for the object's red display-color channel. These are two distinct controls. |
| 01:46–02:16 | The instructor recommends **Link** for a different scene and also demonstrates collection instancing. At 01:59 two cloud puffs appear side by side in the source scene. At 02:07 the selected placement still shares the source design. An independent destination-file transfer is unverified. |

### Route the light tint into the cloud surface (01:19–01:29)

1. In `Light`, trace `Diffuse BSDF` output `BSDF` to `Shader to RGB` input `Shader`, then `Color` to the lower `Color Ramp` input `Fac`.
2. Wire the lower ramp's `Color` into `A` of the first color `Mix`. Connect that mix's `Result` to `A` of the second, and the second `Result` to the lower `Shader` input of `Mix Shader`. Keep the two existing `Factor` links and keep `Mix Shader` connected to `Material Output` `Surface`.
3. Adjust the tint swatches while watching the lobes. Use the demonstrated cyan, purple, and pink balance as a visual reference and choose colors for your scene.

### Place a collection instance beside the source cloud (01:54–02:03)

1. Create an instance of the cloud source collection `cloud_p` in the procedural project. Move it beside the original cloud and compare the two placements.
2. In the Outliner, identify the separate instance object `cloud_p` and the source collection `cloud_p` that contains `Cloud_anime`. Choose an offset that suits your own view.

**Production decision.** Choose cloud drift from the camera's viewing distance. For the shaded asset choose edge image, tint, noise speed and placement. These are candidate methods for a future transfer trial. At 01:59 the instructor points to [lesson 31](../31/README.md) for volumetrics. At 02:12 that lesson shows the same `cloud_2.png` image and `cloud_2.001` object name in the village landscape during the fog exercise. Its first cloud is built independently from a mesh and a Volume object.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
