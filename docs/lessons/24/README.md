# Lesson 24 · Animated toon bands, stipple and an outline

Use a lit mesh in Eevee to turn changes in illumination into painted bands. Add grain to the band boundary and drive the grain separately from the outline. The working example in the B471 English original `24.mp4` is Suzanne. The chapter's water, fire and clouds appear in the introduction.

**Starting state.** At 01:20 the instructor browses numbered material samples in `Shaders_style_2.blend`. At 01:58 the title bar reads `Monkey'.blend` and a fresh Suzanne is being shaded beside an existing example. Both filenames occur in the local chapter companions. Reading the latter in Blender finds a Suzanne with `Solidify` and `Subdivision`, materials including `line_art`, and the image data block `tree_texture.psd`. The distributed project provides a reference for inspection. The instructor also edits a second object, `Suzanne.001`, during the recording. For your own exercise, prepare a lit mesh, UVs and an image you can use.

## Follow the original

| Time | Action and visible result |
| --- | --- |
| 01:29–02:09 | Inspect the grayscale reference, then add a Monkey mesh and select Eevee. Connect `Principled BSDF` **BSDF** → `Shader to RGB` **Shader**, **Color** → `Color Ramp` **Fac**, then ramp **Color** → `Material Output` **Surface**. Choose **Constant**. At 02:08 the white stop reads **Pos 0.487** and the underside is nearly black. |
| 02:10–02:28 | Add a gray stop between black and white. Move the light to inspect how the boundary follows the lit form. Smooth the exercise mesh. The modifier at 02:08 already shows Catmull-Clark, **Levels Viewport 1** and **Render 2**. |
| 02:28–03:19 | Set `Voronoi Texture` to **4D**. Blend its **Distance** with `Gradient Texture` **Color**. Send the mix to **Base Color** before the lit shader. At 03:15 the graph and cheek show the result. The reference snapshot uses **Factor 0.827** and Voronoi **Scale 587.400**. The presenter suggests experimenting around 500. |
| 03:20–04:04 | Color the ramp, map an image through the UVs and blend it into the lighting input and the final color. Enter the narrated `#frame/1000` in the grain texture's **W**. The number shown during playback is an evaluated value. The exact expression on each of the two examples is unconfirmed. |
| 04:04–04:35 | Create the dark second material and assign it to the back-facing shell. At 04:08 the earlier interface shows **Backface Culling** and **Alpha Clip**. The later cutaway shows **Dithered** in the newer material settings. |
| 04:36–04:56 | Route `Noise Texture` **Color** to the outline material's **Alpha**, switch to **4D** and try the narrated `#frame/3` in **W**. At 04:51 two green heads have visibly different stipple and contour breakup. |

### Blend the image into the lighting input and final color (03:36–03:53)

1. Insert a Mix set to Color and Add before Principled BSDF. Connect Image Texture Color to A and the grain Mix Result to B. Send Add Result to Principled BSDF Base Color.
2. Insert a second Mix set to Color and Mix after the Color Ramp. Connect Image Texture Color to A and Color Ramp Color to B, then connect Result to Material Output Surface.
3. Use Factor 0.500 on each image blend as the reference. Enable Clamp Factor and leave Clamp Result disabled. Tune both factors and the ramp palette for your own image.

### Build a flipped Solidify shell for the outline (04:12–04:23)

1. Add Solidify in Simple mode. Set Thickness to 0.0145 m and Offset to -1.0000. Enable Fill, leave Only Rim and Even Thickness disabled, and enable Flip under Normals.
2. In Materials, set Material Offset to 1 and Rim to 0. Check that the material offset reaches the second slot containing line_art.
3. In a fresh exercise scene, try Solidify below Subdivision first and inspect the contour from several angles. The order relative to Subdivision is unresolved for Suzanne.001. Adjust Thickness for the mesh and viewing distance.

**Production decision.** Recheck ramp placement under the receiving asset's light, image mapping at its UV density, and outline thickness at its final screen size. The source values above are examples. This combined animated outline and material remains a candidate for transfer. The [lesson 25 material comparison](../25/README.md) returns to the named shader library seen at 01:20. Its [rough shadow boundary](../../../skills/rough-shadow-boundary/README.md) has a separate rock trial and parameter set. Carrying the edited Suzanne into that trial is unnecessary.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
