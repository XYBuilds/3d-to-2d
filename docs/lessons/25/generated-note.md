# Style Shaders and Painted Masks in Blender

Trace how the `leafs` material builds its lighting and color, preview and edit its opacity mask, and compare that workflow with painted glow on `mat_1` and the gallery’s glass and opaque finishes.

Original frame at 94.000 s.

The late overview shows the three rows of material samples together, with glowing white lettering still visible on the blue sphere at the lower right. The close-up of `mat_1` shows the lettering and underline, and the glass close-up shows the lilac translucent finish.

## You will need

Compatibility targets: Blender 4.1 / 5.1.2. The demonstration shows Blender 3.6.0. Blender 4.1 and 5.1.2 were untested, including the behavior of `start.blend`. The render-engine selector is outside the reviewed views. For practice, try the `Shader to RGB` branch in Eevee and test the surface settings for transparency and refraction in your Blender version before painting. The node and socket names below follow the demonstration.

Starting scene: The lesson begins with an existing material gallery. At 00:12, `Shaders_style_2.blend` is open in the Shading workspace, with twelve sample spheres in three rows. The study note itself requires no additional files. To follow along in Blender, open the supplied `start.blend`, save a working copy, and check for the gallery, editable material graphs, UV maps, and packed or linked images. The contents of `start.blend` are unverified. Exact reproduction requires access to the demonstration gallery or its original materials and mapped images, including the painted color textures and the opacity and glow masks. If those assets are unavailable, a recommended practice setup is a smooth UV-mapped sphere with an editable material, directional lighting, two color images, and writable masks. Choose your own artwork and stroke placement for that exercise.

- Input: `start.blend`; Open the supplied Blender file and save a working copy. Check which sample objects, material graphs, UV maps, and images are present and whether any linked images need to be located before editing.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| `leafs` lighting | `Color Ramp` uses `RGB` and `B-Spline`, with the selected black stop at `Pos` 0.329. `Overlay` uses `Fac` 0.500 with `Clamp` enabled. |
| `leafs` `Base Color` | `Linear` gradient and `4D` / `F1` / `Euclidean` Voronoi at `Scale` 607.600, combined by legacy `Mix` at `Fac` 0.850. |
| `leafs` `Normal` | `Noise Texture` at `Scale` 4.700 and `Detail` 15.000, `Linear Light` at `Fac` 0.942, and `4D` / `F1` / `Minkowski` Voronoi at `Scale` 2.300 and `Exponent` 0.500. |
| `leafs` `ColorTextures` | Color `Mix` at `Factor` 0.500, with `Clamp Factor` enabled and `Clamp Result` disabled. |
| `leafs` opacity paint | `Light_mask.001`, white `TexDraw`, `Mix`, `Strength` 1.000. `Radius` is 20 px in the initial paint view and 65 px in the broad-stroke view. |
| `mat_1` glow paint | `Light_mask.003`, white `TexDraw`, `Mix`, `Radius` 5 px, `Strength` 1.000. |
| `glass` and `mat_6` surfaces | `glass` uses a surface `Mix Shader` at `Fac` 0.833. `mat_6` uses `Overlay` at `Fac` 0.242. |

## 1. Locate the material gallery in Shading (00:00–00:15)

1. In the Shading workspace, locate the Asset Browser, 3D Viewport, Image Editor, Shader Editor, Outliner, and Material Properties.
2. Compare the `leafs` asset preview with the active `mat_6` object and material. Locate `leaf` in the Outliner for the next step.
3. If you have the downloadable shaders mentioned in the lesson, you can open them for inspection or add them to your asset library.

Original frame at 12.000 s.

The orthographic gallery shows twelve spheres, with `leafs` previewed in the Asset Browser and `mat_6` active in the scene.

The Asset Browser preview and the active material can show different shaders. Use the object and material names in the Shader Editor to confirm which graph you are reading.

Expected result: You can identify the gallery editors and find the `leaf` object whose material the next step follows.

If the Shader Editor still shows `mat_6`, select `leaf` in the scene and confirm that `leafs` appears in the editor header.

## 2. Trace the lighting ramp and opacity mix in `leafs` (00:16–00:25)

1. Select `leaf` and inspect `leafs`. Follow `Principled BSDF` output `BSDF` into `Shader to RGB` input `Shader`, then follow `Color` into `Color Ramp` input `Fac`.
2. Read the selected ramp stop. Follow the ramp’s `Color` to `Overlay` input `Color1` and note the incoming color cable at `Color2` for later inspection.
3. Follow `Overlay` output `Color` into the upper `Mix Shader` input `Shader` and `Transparent BSDF` output `BSDF` into the lower `Shader` input. In `Opacity`, follow `Light_mask.001` output `Color` into `Fac`.

Original frame at 22.000 s.

The `leafs` graph shows the lighting ramp, `Overlay`, and the image-driven `Mix Shader`.

The ramp recolors the converted lighting. From the visible input order, darker mask values should favor the upper shaded input and lighter values should favor the lower transparent input. Test that behavior with the regular surface active.

Expected result: You can point to the links that drive the lighting color and choose between the shaded and transparent inputs.

Follow `Light_mask.001` from its `Color` socket. If you need the other ramp positions or exact colors, read them from the working material because the remaining stops cannot be read precisely in the lesson frames.

## 3. Follow the gradient and Voronoi into `Base Color` (00:26–00:32)

1. Pan upstream from `Principled BSDF` input `Base Color`. Follow `Texture Coordinate` output `Generated` into `Mapping` input `Vector`, then follow `Mapping` output `Vector` to both texture nodes.
2. Trace `Voronoi Texture` output `Distance` into legacy `Mix` input `Color1` and `Gradient Texture` output `Color` into `Color2`. Follow the `Mix` output `Color` back to `Base Color`.

Original frame at 28.000 s.

The mapped gradient and Euclidean Voronoi feed the legacy `Mix` that drives `Base Color`.

Both textures use the same transformed coordinates. The legacy `Mix` combines the Voronoi distance and the linear gradient before the lighting conversion traced in the previous step.

Expected result: You can trace both texture inputs from `Generated` through the same `Mapping` node to `Base Color`.

If you land on the Voronoi that outputs `Position` into `Normal`, return to `Base Color` and trace backward to the Voronoi that uses `Distance`.

## 4. Trace `Normal` and preview the `Linear Light` signal (00:33–00:56)

1. In the `Normal` frame, follow `Generated` through the neutral `Mapping` node to `Noise Texture` input `Vector`.
2. Read `Linear Light` with `Geometry` output `Normal` at `Color1` and `Noise Texture` output `Color` at `Color2`. Follow its `Color` output into the second `Voronoi Texture` input `Vector`, then follow Voronoi output `Position` directly to `Principled BSDF` input `Normal`.
3. Compare the saturated patches in the isolated `Linear Light` preview with the regular surface. On a working copy, keep the Voronoi connection in place while previewing the intermediate signal.

Original frame at 50.000 s.

`Mix (Legacy).001` shows the `Linear Light` settings while the sphere previews the intermediate signal.

The preview exposes the intermediate color signal that the Voronoi uses for its coordinates. The regular surface still uses that Voronoi’s `Position` to drive the shader normal.

Expected result: You can identify the saturated preview and trace the separate path that leads from `Linear Light` through Voronoi `Position` to `Normal`.

For a different asset, restore the full surface and hold the lighting fixed before testing `Fac` or either texture’s scale. Judge the transition between light and shadow in that view.

## 5. Preview the painted color blend and locate its emissive use (00:57–01:08)

1. Open the `ColorTextures` frame. Follow the upper image through `Brightness/Contrast` to color `Mix` input `A`, then follow `Paint_texture.jpg.001` output `Color` to `B`.
2. Inspect the pink pattern with `Mix` listed as `Surface`. In the working file, trace the cables leaving `Result` to confirm which one reaches `Principled BSDF` input `Emission` and where `Overlay` input `Color2` comes from.
3. Locate `Opacity` beside the downstream shader mix and `Material Output` for the next preview.

Original frame at 58.000 s.

The color `Mix` preview shows muted pink brush patches on the sphere and both image inputs in the graph.

The narration describes textures in the emissive part of the shader. The visible links suggest that the color blend may supply both `Emission` and `Overlay` input `Color2`. Verify the cable endpoints in the material before relying on that interpretation.

Expected result: You can identify both image routes into the color `Mix`, recognize the isolated pink texture blend, and locate the opacity branch.

Read the upper image’s full datablock name and `Brightness/Contrast` values from the working file if it contains the original graph. For a practice variant, choose your own two color images and judge the blend in the isolated preview.

## 6. Preview `Light_mask.001` and paint an opacity test stroke (01:09–01:17)

1. Inspect `Light_mask.001` output `Color` feeding both `Mix Shader` input `Fac` and the temporary connection to `Material Output` input `Surface`. Compare the sparse light marks on the dark sphere with the mask in the Image Editor.
2. With `leaf` active, enter `Texture Paint`. In `Texture Slots`, choose `Material` mode and select `Light_mask.001`. The first view shows white `TexDraw` in `Mix` mode at `Radius` 20 px and `Strength` 1.000. The broad stroke is shown at 65 px.
3. On your working copy, paint a short white mark and locate it on both the sphere and the image. Then restore the regular `Mix Shader` connection to `Surface` to test what the mark hides.

Original frame at 74.000 s.

The broad white test stroke is visible on `leaf` and in `Light_mask.001` beneath the UV overlay.

The isolated mask preview lets you check where the brush lands. With the regular surface restored, the mix input order suggests that the bright stroke should favor transparency. Check the effect on the mapped surface.

Expected result: The same mark appears on the sphere and in the image during the mask preview. After restoring the shader, check whether the marked area becomes more transparent under the material’s surface settings.

If the mark fails to appear in the Image Editor, confirm the selected paint slot and displayed image are both `Light_mask.001`. If the image changes and the restored surface stays opaque, check the mask’s link to `Fac` and the transparency settings in your Blender version.

## 7. Inspect painted glow on the blue `mat_1` sample (01:18–01:23)

1. Switch to object `mat_1` and inspect its `mat_1` material in `Texture Paint`. In `Texture Slots`, keep `Material` mode and locate `Light_mask.003` and the separate `alpha.002` slot.
2. Inspect the outer `Mix Shader` and locate `Light_mask.003` in the `light` frame beside the inner `Mix Shader` and `Emission`. Confirm the paint target and the inner links in the working file before editing.
3. With `Light_mask.003` selected, use the demonstrated white `TexDraw` settings for a small test mark. Compare it with the glowing lettering and underline while the full blue surface is active.

Original frame at 82.000 s.

`Light_mask.003` is selected as the blue sample displays glowing white lettering and an underline.

`alpha.002` drives the outer surface mix factor, while the paint view has `Light_mask.003` selected in the glow example. The crop leaves the complete inner routing and the exact `Emission` strength unresolved.

Expected result: A test mark on the intended glow image appears over the blue shading in the full material.

If a test mark affects opacity or fails to show a glow, recheck the selected slot and trace it through the inner `Mix Shader` and `Emission` in your file. On a substitute asset, choose the placement and test the glow under the intended renderer.

## 8. Compare the glass sample and inspect its surface mix (01:24–01:29)

1. Inspect object `mat_10` and its `glass` material. Compare its lilac translucency and bright highlight with the blue sample’s painted glow.
2. In Material Properties, read the surface `Mix Shader` factor and the order of its two shader inputs. The lesson frame shows the sphere during a `Trackball` transform.
3. If adapting the variant, check the transparency and refraction controls available in your Blender version and compare the finishes under the same lighting.

Original frame at 86.000 s.

The selected `mat_10` sphere shows the glass finish alongside its surface mix and refraction settings.

The glass sample uses `Glass BSDF` in the lower input of the surface mix. The Image Editor continues to display the previous glow image, so confirm the active material’s own slots before painting another sample.

Expected result: You can identify the glass contribution to `Surface` and recognize the patterned translucent sphere in the gallery.

If you opened the wrong shader, check for object `mat_10` and material `glass` before reading the surface inputs.

## 9. Compare surface finishes across the closing gallery (01:30–01:42)

1. Select `mat_6` and read its `Overlay` surface inputs and factor in Material Properties.
2. Compare the wider view of the three rows with the closing close-up. Look at the highlights, brush patterns, softer shading, and the glowing handwriting on the lower-right blue sample.
3. If you are adapting a material, test `Metallic` and `Roughness` separately under the same lighting. Save any edited images and then save the working `.blend`.

Original frame at 92.000 s.

`mat_6` is active, with its `Overlay` surface and opaque settings visible in Material Properties.

The overview puts the surface variants under a common view, and the close-up makes the painted patterns and highlights easier to inspect. The narration mentions more metallic or glossy finishes without giving a specific edit to copy.

Expected result: You can identify `mat_6` by its `Overlay` surface and compare its finish with the translucent glass and the painted blue material.

If the close view crops a sample you want to compare, return to a wide view that includes all three rows. Use the active material’s panel to verify its settings.

## Finishing the lesson

Trace the lighting, base-color, and normal branches before previewing the color blend and opacity mask. After the opacity paint test, restore the regular surface and compare the result with the painted glow on `mat_1`, then inspect the glass and opaque finishes. If you made edits, save the painted images and the working `.blend`. Source is the B471 English original, lesson 25, “Style shaders.” No source URL was supplied.

Source: B471 English original, lesson 25 (local original)

[Run evidence](run.json)
