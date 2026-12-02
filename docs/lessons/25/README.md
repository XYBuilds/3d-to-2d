# Lesson 25 · Style shaders and painted masks

**To find the rough light–shadow boundary, pause at 00:38.** The enlarged graph shows how the material combines surface normals and procedural noise. Listen at **00:50–01:05** for the instructor's explanation of why that branch gives the transition a streaked, rough appearance.

The source is the B471 English original `25.mp4`, Chapter 4, lecture 2. The instructor inspects an existing material gallery in Blender 3.6.0. To follow the exact graph, open the demonstration project `Chapter 4 VFX/Files/Shaders_style_2.blend`, select the object `leaf` and inspect its material `leafs` in the Shading workspace. A smooth UV-mapped object, editable material and fixed directional lighting provide a starting point for a separate reconstruction. The neutral sphere supplied to the extraction and replay process serves that second purpose.

## Read the material from its inputs to the surface

| Original time | Operation and evidence |
| --- | --- |
| 00:00–00:16 | Inspect the sample spheres and the material assets in the Shading workspace. Identify which sample is active before following its wires. |
| 00:16–00:26 | At 00:24, trace `Principled BSDF` output `BSDF` to `Shader to RGB` input `Shader`. Its `Color` output drives `Color Ramp` input `Fac`. The ramp's `Color` enters `Overlay` at `Color1`. An opacity mask and a transparent shader complete a separate downstream branch. |
| 00:26–00:33 | Inspect the color branch. `Texture Coordinate` output `Generated` feeds `Mapping`. Its `Vector` output drives both `Gradient Texture` and the base-color `Voronoi Texture`. Follow `Voronoi Texture` output `Distance` to `Mix` input `Color1`, and `Gradient Texture` output `Color` to `Color2`. `Mix` output `Color` enters `Principled BSDF` at `Base Color`. |
| 00:33–00:41 | In the frame labeled `Normal`, follow `Texture Coordinate` output `Generated` through another `Mapping` into `Noise Texture` input `Vector`. Trace `Geometry` output `Normal` to `Linear Light` input `Color1`, and `Noise Texture` output `Color` to `Color2`. The `Color` output of `Linear Light` drives the second `Voronoi Texture` at `Vector`. Its purple `Position` output connects to `Principled BSDF` input `Normal`. |
| 00:41–00:59 | Inspect the intermediate normal/color signal in the viewport. At 00:50 the instructor describes mixing the geometry output with noise, then identifies the blend mode. Pause at 00:38 to see the socket names and the wiring together. |
| 00:59–01:09 | Listen for the description of streaks in the light–shadow transition. At 01:04, the pink-purple sphere is selected while Material Properties shows `Mix` as `Surface`. This frame shows a painted color preview. To evaluate the normal branch itself, restore the complete shader and compare it under the same light and camera. The instructor then points out textures contributing brush marks in the emissive part of the material. |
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

## Taking the effect to another object

**Ask the user** which object and material to modify, which coordinates and orientation the pattern should follow, how large the marks should look at the intended camera distance, and which palette, light, camera and output should be preserved. The source gives values for one sphere. The values to execute on the user's object require their confirmation.

**Test on the target** by holding geometry, light, camera and palette fixed and comparing the complete normal branch enabled and bypassed. For a separate shadow-width trial, hold the normal graph and noise settings fixed, vary only the selected ramp boundary, and compare dark-region coverage alongside visible texture scale. The lesson supplies one visible ramp-stop position and does not demonstrate an independent shadow-width control on a rock.

[Decoded-frame checks and corrections](source-check.md) · [Fresh extraction and replay evidence](run.json) · [Pipeline-generated study note](generated-note.md) · [Replay result and review](replay.md)
