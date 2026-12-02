# Lesson 28 · Paint a flame on a moving mesh

In the B471 English original `28.mp4`, a painted, transparent image provides the flame's warm shapes. Displacing the mesh changes the surface normals, which changes how that image appears to the camera. Compositing supplies the surrounding glow.

**Starting state.** At 00:16 the title bar shows an unsaved Blender 4.2 project. At 02:17 it reads `flame_deno.blend`, matching the local companion. Reading that file in Blender finds the `Sphere` mesh, an `Empty`, a camera and the packed 2048 × 2048 image `flame`. For a new version, prepare an elongated mesh and a paint image with a transparent background. Set up the viewing camera before deciding whether marks sit correctly on the mesh. This lesson can be followed independently of the [procedural flame shader](../27/README.md).

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:00–01:04 | Elongate a sphere and apply scale. Smooth it, remesh, then create a Voronoi displacement texture. At 00:45 the uneven unpainted form is visible. Put subdivision after displacement to soften the outline. |
| 01:04–02:29 | At 01:17 the instructor searches for `Vector Transform`. Feed `Texture Coordinate` **Normal** to its **Vector** input, convert **World** to **Camera**, then pass **Vector** through `Mapping` into the image. At 02:17 image **Color** is connected to the **Color** socket under **Emission** in `Principled BSDF`. Connect image **Alpha** to **Alpha**. Save the image and the working file. |
| 02:29–03:53 | Frame the displaced sphere in the camera. Set **Coordinates** to **Object** in the Displace modifier and choose the Empty. At 03:46 the Empty's **Location Z** is driven. Scrub to check that the outline changes while the mesh stays in shot. The companion stores Displace **Strength** approximately −0.7 and the Empty's Z driver `frame/5`. |
| 03:53–05:27 | Paint opaque warm shapes into the image in the Image Editor. At 04:44 the displayed **Scale** is (2, 2, 1) while **Location** still reads zero. At 06:49 the final mapping shows **Location** (1, 1, 0) and the same scale. Use **Texture** mapping and erase paint alpha where you want holes. Enable the demonstrated backface culling setting to control doubled marks. |
| 05:27–07:19 | Paint an additional inner color and use compositor `Glare` in **Bloom** mode. Enable viewport compositing with **Always** so the preview includes the effect. At 06:49 the Image Editor shows the red silhouette, pale accent and yellow core beside a glowing camera-facing result. Save the edited image as well as the project. |

### Build the compositor's Bloom image path (05:41–05:56)

1. Open Compositing and enable Use Nodes if needed. Add Viewer and Glare.
2. Set Glare to Bloom at Medium quality. Connect Render Layers Image to Glare Image, then Glare Image to Composite Image and Viewer Image.
3. Use Mix 0.000, Threshold 1.000, and Size 8 for the first comparison.

### Tune Bloom while preserving readable openings (06:26–06:50)

1. Set Mix to 0.210 and Threshold to 0.510, keeping Bloom and Medium selected.
2. Compare Size 5 with Size 3 and check the rendered viewport. Size 3 is the last visible node value. If your painted colors, emission, or exposure differ, test the glow again in your scene.

**Companion check.** `Material.001` in the local file links `Texture Coordinate` **Normal** → `Vector Transform` → `Mapping` → `Image Texture`. Both **Color** and **Alpha** remain connected to the surface shader. The node's conversion is **Vector**, **World** to **Camera**. The `flame` image is packed, so the local example can be examined without a separate texture file. The saved modifier order is Displace → Subdivision.

**Production decision.** Try moving the camera while holding the flame still, then scrub with the camera fixed to distinguish view-dependent placement from animated displacement. Brush shape, palette, discarded areas of alpha, glow and animation rate belong to the receiving shot. A comparable result on a second asset remains unverified.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
