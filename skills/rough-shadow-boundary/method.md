# A rough light–shadow boundary with independent shadow width

## Source

The B471 English original, lesson 25, shows the sphere material `leafs` in Blender 3.6.0. At 00:35–00:38, the `Normal` frame connects `Texture Coordinate` (`Generated`) through `Mapping` (`Vector`) to `Noise Texture` (`Vector`). `Geometry` (`Normal`) enters `Linear Light` (`Color1`) and `Noise Texture` (`Color`) enters `Color2`. `Linear Light` (`Color`) feeds `Voronoi Texture` (`Vector`), whose `Position` drives `Principled BSDF` (`Normal`). At 00:50–01:05 the instructor describes streaks at the light–shadow transition. The product includes an independently authored implementation of that branch.

At 00:24, `Principled BSDF` (`BSDF`) feeds `Shader to RGB` (`Shader`), whose `Color` drives `Color Ramp` (`Fac`). The source ramp uses `B-Spline` with a visible black stop at 0.329. Its `Color` feeds `Overlay` (`Color1`). The source supplies one sphere setting. The separate rock experiment uses a two-stop `Constant` ramp and moves its **bright** stop to keep more of the lighting signal in the dark color. The recorded sphere does not demonstrate this width operation.

| Parameter | Source sphere | Rock adapter |
| --- | --- | --- |
| Coordinates and pigment | Generated coordinates passing through Mapping | Reuse the inspected Mapping and preserve all existing pigment controls. The rock's own pigment Scale is 7.5. |
| Noise | 3D, Scale 4.700, Detail 15.000, Distortion 0.000. A field shows 0.500 with its label clipped. | The three visible numbers are initial suggestions. Roughness 0.5 is a tested example choice. The adapter uses fBM, Normalize on, Lacunarity 2. |
| Linear Light | Fac 0.942, Clamp unchecked | The example uses Fac 0.48, Clamp off. |
| Normal Voronoi | 4D, F1, Minkowski, W −0.100, Scale 2.300, Exponent 0.500. A field shows 1.000 with its label clipped. | Use the shown mode and named values as suggestions. Randomness 1 is a tested example choice. The adapter uses Normalize off and Detail 0. |
| Bright threshold | Not specified for this operation | Propose 0.44 for the example starting at 0.32. On another object inspect the existing stop, then ask for the desired larger value. |

## Applicability

Work in a local, opaque Eevee material with lighting converted by Shader to RGB, on a mesh with stable Generated coordinates. The bundled adapter expects one selected mesh in Object Mode, a local single-user node material, one two-stop Constant lighting ramp, an unconnected Principled BSDF Normal input, one mapped pigment Noise Texture, an active camera, directional Sun lighting with a constant world background and PNG RGBA output. The lighting ramp must contribute visibly to the final opaque surface, with the darker color first. Confirm this in the shader editor on a custom material. Use self-contained files. Keep the camera, light, mesh, pigment and render settings fixed across the comparison. Generated coordinates follow the mesh bounding box. A change in its shape, scale, exposure, light direction or shader can require a new trial.

## Reading the result

Compare the complete material with its geometric normal against the new normal branch at the same ramp position. Look for breakup along the boundary on the object itself. Then compare the two rough images. Widening the interval below the bright stop increases dark coverage where the converted lighting falls in that interval. Marks should retain their scale and the silhouette should coincide. The final width is an art-direction choice specific to the shot. For roughness alone, confirm the current bright-stop position as the final value. In that case the image at the confirmed width should match the rough baseline.

[Frame-checked lesson 25 study note](https://github.com/XYBuilds/3d-to-2d/blob/21ee75a877311a30b87b4a3f265836d2dd059554/docs/lessons/25/README.md).
