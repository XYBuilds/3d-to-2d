# Lesson 25 · Style shaders and painted masks

**Pause at 00:38 to trace the normal branch.** At 00:59–01:05, the instructor attributes streaks and roughness at the light–shadow boundary to this blend.

The B471 English original is `25.mp4`, Chapter 4, lecture 2. In Blender 3.6.0, the instructor inspects the existing `Shaders_style_2.blend` gallery. The local companion inventory places it under `Chapter 4 VFX/Files/`. Select the object `leaf` and inspect its material `leafs` in the Shading workspace.

## Read the material from its inputs to the surface

| Original time | Operation and evidence |
| --- | --- |
| 00:00–00:16 | Inspect the sample spheres and the material assets in the Shading workspace. Identify which sample is active before following its wires. |
| 00:16–00:26 | At 00:24, trace `Principled BSDF` output `BSDF` to `Shader to RGB` input `Shader`. Its `Color` output drives `Color Ramp` input `Fac`. The ramp's `Color` enters `Overlay` at `Color1`. At 01:04 the wider graph shows the downstream opacity-mask and transparent-shader branch. |
| 00:26–00:33 | Inspect the color branch. `Texture Coordinate` output `Generated` feeds `Mapping`. Its `Vector` output drives both `Gradient Texture` and the base-color `Voronoi Texture`. Follow `Voronoi Texture` output `Distance` to `Mix` input `Color1`, and `Gradient Texture` output `Color` to `Color2`. `Mix` output `Color` enters `Principled BSDF` at `Base Color`. |
| 00:33–00:41 | In the frame labeled `Normal`, follow `Texture Coordinate` output `Generated` through another `Mapping` into `Noise Texture` input `Vector`. Trace `Geometry` output `Normal` to `Linear Light` input `Color1`, and `Noise Texture` output `Color` to `Color2`. The `Color` output of `Linear Light` drives the second `Voronoi Texture` at `Vector`. Its purple `Position` output connects to `Principled BSDF` input `Normal`. |
| 00:41–00:59 | Watch the intermediate previews. At 00:41 Material Properties shows `Geometry` output `Position` as the surface. At 00:45 it shows `Linear Light` with the geometry normal and noise as inputs. Trace the production wiring at 00:38, then listen to the mix explanation at 00:50–00:59. |
| 00:59–01:09 | Listen for the description of streaks in the light–shadow transition. At 01:04, the pink-purple sphere is selected while Material Properties shows `Mix` as `Surface`. This frame shows a painted color preview. To evaluate the normal branch itself, restore the complete shader and compare it under the same light and camera. The instructor then mentions textures added to the emissive part of the material. |
| 01:09–01:24 | Inspect and paint the opacity mask on the sample, then inspect painted glowing areas on the blue sample. Following this part of the demonstration requires writable mask images and a UV-mapped object. Keep a copy of the mask before painting. |
| 01:24–01:42 | Compare the glass, painted and opaque samples in the gallery. Choose the material that answers the current visual question before transferring any settings. |

## Values visible on the demonstration sphere

| Time | Branch | What the interface shows |
| --- | --- | --- |
| 00:24 | Lighting ramp | `Color Ramp` uses `B-Spline`. The selected black stop reads `Pos` 0.329. `Overlay` has `Clamp` enabled and `Fac` 0.500. Other stop positions are unverified. |
| 00:28 | Base color | The gradient mode is `Linear`. The base-color `Voronoi Texture` uses `4D`, `F1`, `Euclidean`, `W` 0.000 and `Scale` 607.600. The color `Mix` has `Fac` 0.850. |
| 00:35, 00:38 | Noise entering the normal branch | `Noise Texture` uses `3D`, `Scale` 4.700, `Detail` 15.000 and `Distortion` 0.000. The field immediately above `Distortion` reads 0.500, with its label clipped in the source. |
| 00:35, 00:38 | Normal/noise blend | `Linear Light` has `Fac` 0.942 and `Clamp` unchecked. Its factor controls this branch's blend. |
| 00:35, 00:38 | Texture downstream of the blend | The normal-branch `Voronoi Texture` uses `4D`, `F1`, `Minkowski`, `W` −0.100, `Scale` 2.300 and `Exponent` 0.500. The final field reads 1.000 and its full label is unverified. |
