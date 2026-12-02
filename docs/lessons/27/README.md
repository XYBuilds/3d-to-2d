# Lesson 27 · Procedural emission, transparency and flame flicker

Use two ramps to give an animated sphere both a changing fire pattern and holes through which its background is visible. A separate displaced outline gives the flame motion even at its outer edge. See the B471 English original `27.mp4`.

**Starting state.** Add a UV Sphere and create a material. The early steps work on a new scene. At 02:01 and 03:01 the instructor cuts to `Fire.blend`. At 03:28 the working scene is `Fire_demo.blend`. The local `Fire.blend` companion contains a `Flame Driver` Empty, subdivided and displaced Icospheres, and `eris_flame.001` and `eris_flame.002`. It supplies editable examples of the developed effect. A separate copy of the working file has not been identified.

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:15–00:46 | Build the coverage and color branches separately. At 00:39 the black/white ramp is wired to `Mix Shader` **Fac**. The second ramp supplies `Emission` **Color**. Mix `Transparent BSDF` and `Emission`, then connect to `Material Output` **Surface**. |
| 00:47–01:58 | Combine `Gradient Texture` with `Noise Texture`. Send the mixed pattern to both ramps' **Fac** inputs. Use separate `Mapping` nodes so the noise can move independently, and shape its coordinates with `Vector Curves`. The spoken **Spherical** gradient appears in the reference cutaway. The early working graph shows **Linear**. |
| 01:59–02:34 | The newer material panel shows **Dithered**. In the working material use **Constant** ramp interpolation for cutout edges and discrete hot colors. At 02:29 the sphere has yellow/orange bands and an irregular upper edge. |
| 02:35–02:55 | The caption assigns `#frame/-50` to **Location Z**, while the visible edit is in the first location field, **X**. The narration describes 4D Voronoi, while the working graph shows 4D `Noise Texture`. For the latter, the extracted `#frame/100` in **W** is an inference from the narrated divisor and evaluated values. Choose an axis and verify motion in playback. |
| 02:55–03:49 | Inspect the developed flames at 03:01. Return to the working sphere, subdivide it and use `Displace` with **Object** coordinates and an Empty. Moving the Empty changes which portion of the displacement texture deforms the surface. The caption gives **Size 1.3**, **Contrast 0.3** and `#frame/10` on the Empty's Z location. The committed texture values remain unverified. |
| 03:50–04:56 | At 04:01 the alternate graph has multiple mapped Voronoi branches. Some blends use **Soft Light**, and this version has a **Linear** color ramp. In the working file overlap elongated copies. Compare the broken upper edge and yellow core at 04:25 with the later base accent at 04:41. |

### Insert Vector Curves before the noise Mapping (01:50–01:58)

1. Connect Multiply Value to Vector Curves Fac.
2. Move the noise branch’s Generated connection from Mapping Vector to Vector Curves Vector. Connect Vector Curves Vector to the noise Mapping Vector input.
3. Keep the noise Mapping output connected to Noise Texture Vector. Leave the gradient branch on its direct Mapping path. Use the straight Y curve as the checkpoint before shaping it.

### Elongate a working sphere and overlap flame layers (04:18–04:31)

1. Return to the working sphere with its Gradient Texture and Noise Texture material, then duplicate it. Stretch the copy into a tall flame using the visible silhouette as a guide. The original stretch axis, factor, and edit mode are outside the sampled views.
2. Duplicate the elongated surface again. Offset and resize the copies so the bright areas overlap and some of the upper gaps remain visible.
3. Make a single-user material on a copy before you tune its shader independently.

**Production decision.** Test coverage, color, material render settings, displacement strength and the relative rates at the intended silhouette size. The chapter demonstrates setup and variants. Their transfer to another asset remains a candidate. [Lesson 28](../28/README.md) begins with a fresh mesh in an unsaved Blender 4.2 project and makes a painted image. It can be tried without the procedural ramp network.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
