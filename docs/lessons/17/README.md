# Lesson 17 · Shade painted image layers and control their response to light

**Original and starting point.** Open the B471 English `17.mp4`. A cube is enough to learn the node connections. The layered illustration already contains painted images with transparency. At 01:46 the image node is titled `01_trees_2.png`. Its `Alpha` goes to `Alpha` on `Principled BSDF`, and `Color` enters the visibly collapsed `Emission` section. `Base Color` is black. At 02:31 the transparency choices read `Dithered` and `Blended`.

**Candidate method.** Keep the original painted color and transparent tree silhouette while adjusting reflectivity independently. Compare the imported layer above with the tractor material at 03:53–04:26. For placing another image, the cube at 06:37 shows distinct `Generated` and `UV` outputs on `Texture Coordinate`. Use the authored UV layout for a deliberately placed painting. The tractor appears again in the UV lesson. [UV editing](../18/README.md) · [Method evidence and handoffs](../materials-projection-and-paint.md)

Learn to read and build a Principled BSDF material, use images for color, opacity, emission, and roughness, and troubleshoot how lighting and texture coordinates affect the preview.

Original frame at 405.970 s.

At 405.97 seconds, the upper Texture Coordinate node's UV output drives a Point Mapping node that feeds the Flat wolf Image Texture. The image supplies Base Color. Mapping Location is 0 m on all axes, Rotation is 88.6° on X and 0° on Y and Z, and Scale is 1.000 on all axes. Pale bands cross the visible cube faces. This is the closing Mapping experiment shown in the footage.

## You will need

The footage shows Blender 3.5.1, 3.6.0, and 4.5.0 through 4.5.2. The older tractor graph uses the sockets Emission, Emission Strength, and Specular. The 4.5 footage shows Color and Strength inside Emission, and IOR Level inside Specular. The Render Method comparison uses the 4.5 landscape interface. Ctrl+T is the Node Wrangler workflow demonstrated in the lesson. The manual node setup is available as a separate exercise.

Starting scene: The study note requires no additional files. For hands-on practice, start with Blender's default cube in Object Mode. Use a cube with a material for the editor tour and a spare cube or an empty material slot for the creation exercise. Exact reproduction of the later examples requires the demonstration projects and their dependencies (distribution unverified). These include the landscape with its already imported Photoshop-derived image planes and 01_trees_2.png, the village road and tractor setups with traktor_proj.png and the separate mat_7 hood material, the furnished kitchen, and the cube setups including hom_blender.blend, the original photo, the wolf image, and the demonstration UV layout. The lesson starts after the landscape layers have been imported and after the wolf example's UV layout has been made. Recommendation for practice. Substitute overlapping planes with alpha-bearing images, a lit mesh with visible highlights, and a cube with an active UV map. Choose a local photo for Base Color and, if you want to repeat the Roughness exercise, a grayscale roughness map.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| New-material cube in Blender 4.5.0 | Observed at 94 s. Metallic 0.000, Roughness 0.500, IOR 1.500, Alpha 1.000. The Base Color swatch is light and Emission is collapsed. |
| Landscape image layer | Observed at 115–150 s. 01_trees_2.png uses Linear, Flat, Clip, Single Image, Color Space sRGB, and image Alpha Straight. Image Color feeds Emission > Color at Strength 1.000, and image Alpha feeds Principled BSDF Alpha. Render Method is Dithered at 150 s. |
| Landscape Backface Culling | Observed at 155 s. Camera and Shadow are unchecked. Light Probe Volume is checked. Test the relevant option on your own planes if needed. |
| Tractor Point light | Observed at 185 s. Vivid magenta swatch, Power 1.2 W, Radius 0 m, Diffuse 1.00, Specular 1.00, Volume 1.00, Shadow checked. Exact color channels and final absolute position are unspecified. |
| Kitchen View Transform | AgX at 195 s and Standard at 200 s. The Standard sample shows Display Device sRGB, Look None, Exposure 0.000, and Gamma 1.000. Choose the transform for your own scene after comparing it. |
| Tractor Emission and Base Color in Blender 3.6.0 | Observed at 225–230 s. traktor_proj.png drives Emission and Alpha. Emission Strength is 1.000. The unlinked Base Color picker shows HSV Value 0.004 in the sampled near-black state. |
| mat_7 hood, specular and roughness | Sampled IOR Level / Roughness pairs are 0.822 / 0.023 at 245 s, 0.196 / 0.023 at 250 s, 0.000 / 0.597 at 255 s, and 0.000 / 1.000 at 265–270 s. IOR is 1.450. The last sampled Roughness input is unlinked. |
| Cube roughness-map examples | Image Texture Color feeds Roughness at 275 and 285 s. Color Space reads sRGB in the footage. Metallic reads 0.000 and 1.000, respectively, in different sampled setups. Recommendation for your own data image. Use Non-Color. |
| Wolf image, closing Point Mapping samples | At 400 s, Location X/Y/Z is 0.54 m / 0.04 m / 0 m and Rotation X/Y/Z is 120° / 0° / 0°. At 405.97 s, Location is zero on all axes and Rotation X/Y/Z is 88.6° / 0° / 0°. Scale is 1.000 on all axes in both samples. |

## 1. Open the Shading workspace with a selected cube (00:00–00:31)

1. Select the startup cube and open Shading. Find the 3D Viewport above the Shader Editor and identify the cube's active material slot.
2. Use Material Preview for the editor tour. Recommendation for your workspace. Drag an area divider if the graph or viewport needs more room.

Original frame at 20.000 s.

The selected Cube appears above its existing Material in the Shading workspace.

Shading brings the object preview and material graph together so you can relate a shader setting to the surface you see.

Expected result: You can see the selected cube in the viewport and its material graph in the editor below.

If the graph is empty, check that the cube is selected and has an active material. You can create one in step 3.

## 2. Maximize the Shader Editor and follow the surface link (00:32–01:08)

1. Hover over the Shader Editor and press Ctrl+Spacebar. Trace the Principled BSDF output BSDF to Material Output input Surface.
2. Open Add and look through the categories for input, shader, and texture nodes. Recommendation for your workspace. Use an area's editor-type selector if you want an Image Editor or UV Editor alongside the graph in the split layout.

Original frame at 45.000 s.

Back to Previous is visible above the maximized cube material graph.

Material Output receives the shader that defines the visible surface. The Add menu gives you access to nodes you can use to build that shader.

Expected result: Back to Previous is visible and you can follow the BSDF-to-Surface wire. The Add menu opens over the graph.

If a different editor fills the window, toggle it back with Ctrl+Spacebar and move the pointer over the Shader Editor before trying again.

## 3. Create a material and find Base Color, Emission, and Alpha (01:09–01:36)

1. Return to the split layout with Ctrl+Spacebar or Back to Previous. Select a cube with an empty active material slot.
2. Click New in the Shader Editor. The narration also offers New in Material Properties.
3. Inspect the generated Principled BSDF and Material Output. Locate Base Color and Alpha, then find the collapsible Emission section in the 4.5 layout.

Original frame at 94.000 s.

Cube.001 has Material.002 with Base Color and Alpha visible and Emission collapsed.

New provides a basic surface shader. Base Color supplies the main surface color, Emission adds emitted color, and Alpha is the input used for opacity. The footage cuts between the empty-slot view and the later cube material, so the sampled values are a reference for reading the controls.

Expected result: The cube has a material with Use Nodes enabled and BSDF wired to Surface. You can locate Base Color, Alpha, and Emission.

If the active slot already shows a material, select an empty slot or use a spare cube before trying New.

## 4. Trace and lay out the landscape layer's image shader (01:37–01:57)

1. Switch to a layered project with an assigned image material. In the original project, select 01_trees_2 and locate the Image Texture for 01_trees_2.png, Principled BSDF, and Material Output.
2. Drag each node by its header or select it and press G to give the graph enough room to read. Expand Emission on Principled BSDF.
3. Trace image Color to Emission > Color, image Alpha to Alpha, and BSDF to Surface. Recommendation for a substitute layer. Use an image with a meaningful alpha channel and check the transparent regions in the rendered viewport.

Original frame at 115.000 s.

The spaced graph exposes the image's Color and Alpha connections and the Emission Strength field.

The imported image supplies both the painted color and the cutout. The existing landscape is already assembled in the footage, so start with an image plane or a comparable layered project for this exercise.

Expected result: You can trace three wires and identify the unlinked black Base Color swatch separately from the image-driven Emission color.

If you start drawing a wire while moving a node, cancel and drag from its header. If the substitute plane stays opaque, check the image alpha and the material settings in step 6.

## 5. Find Node Wrangler and return to the landscape material (01:57–02:15)

1. Return to the split Shading layout. Open Edit > Preferences > Add-ons, search for node, and find Node Wrangler. Enable it if needed for the later Ctrl+T exercise.
2. Expand Node Wrangler to locate Show Hotkey List. Close Preferences and continue with the selected landscape layer and its graph.

Original frame at 130.000 s.

Node Wrangler is enabled and expanded, with Show Hotkey List visible.

Node Wrangler provides the shortcut used later to set up texture coordinates. After the preferences demonstration, the narration directs you toward Material Properties for the same landscape material.

Expected result: You can find the shortcut reference and then return to 01_trees_2 above its graph.

If Node Wrangler is unavailable in your installation, use the manual Texture Coordinate and Mapping setup in step 17.

## 6. Read the landscape material's Render Method (02:15–02:34)

1. Keep 01_trees_2 selected and open Material Properties > Settings > Surface. Find Render Method.
2. Inspect the Dithered baseline. Open the Render Method menu to locate Blended, then identify the image's Color and Alpha links in the graph before testing overlap.

Original frame at 150.000 s.

Render Method is open with Dithered selected and Blended available.

The Alpha link supplies opacity data to the shader. Render Method determines how EEVEE displays transparent surfaces in the landscape example.

Expected result: You can identify the active Render Method and see through the cutout areas to underlying layers or the checkerboard.

If the right-hand panel shows the render engine, switch to Material Properties for the selected plane before looking under Settings.

## 7. Check how overlapping transparent planes appear from different angles (02:35–02:52)

1. Inspect Backface Culling in the landscape material's Surface settings and orbit around the overlapping image planes.
2. Recommendation for your planes. Compare Dithered and Blended from the same angles and watch for missing layers, black areas, or unexpected stacking. Test the relevant culling option if a face disappears from one side.
3. If you see the illustrated artifact in Cycles, try the narration's suggested EEVEE comparison using the same view.

Original frame at 170.000 s.

The Cycles inset shows large black areas across overlapping landscape planes.

The regular landscape view and the Cycles inset show separate sampled states. The inset records the artifact while its underlying material settings and the result of a switch to EEVEE remain unverified.

Expected result: You can inspect the road, trees, and mountains from several angles and tell whether the transparent parts reveal the intended layers.

Return to the Dithered baseline if the comparison becomes hard to read. Change one material or engine setting before comparing the same view again.

## 8. Observe a magenta Point light on the painted tractor (02:53–03:06)

1. Switch to the village road project, or use a painted mesh with a Point light in your own scene. Select Point and open Light Data Properties.
2. Inspect the color and Power, then use G to move the light near the cab and watch the hood and fender. Recommendation for a substitute scene. Choose a position and power that give a visible cast at your scene scale.

Original frame at 185.000 s.

The selected magenta Point light casts pink onto the tractor during a move.

Changing the position and color of a local light changes the colors you see on the painted surfaces. The move readouts in the footage are deltas. The final absolute light position and exact color channels are unspecified.

Expected result: A pink cast appears around the cab and fender while the painted details remain recognizable.

If the cast is difficult to see, check that the viewport uses the scene light. Then adjust its distance or Power for your scene.

## 9. Compare AgX and Standard on the same kitchen view (03:07–03:20)

1. Open the furnished kitchen or a lit scene with bright highlights and saturated objects. In the demonstrated interface, open Render Properties > Color Management > View Transform.
2. Inspect AgX, then choose Standard. Compare the refrigerator trim and the lights around the stove. Recommendation for your scene. Keep the view and exposure fixed during the comparison and choose the transform that gives the appearance you want.

Original frame at 200.000 s.

The kitchen under Standard shows stronger highlights on the refrigerator and around the stove.

View Transform changes how scene colors and highlights are displayed. Standard is the instructor's preference in this demonstration.

Expected result: You can see the difference between the two transforms in a fixed view, particularly around the bright accents.

If the comparison is subtle on your asset, choose a view with bright highlights and keep the camera and light settings fixed while switching transforms.

## 10. Use the tractor's painted image as the emitted color (03:21–03:36)

1. Return to the tractor material. Preserve the existing UV → Mapping → Image Texture coordinate path. Route Image Texture Color to Principled BSDF Emission in the 3.6.0 interface, or to Color inside Emission in the 4.5 interface shown earlier.
2. Keep the image Alpha link where the texture supplies opacity. Inspect the painted contribution with Emission Strength at 1.000, then look at the separate cube's Emission picker to see how to choose a constant emitted color.

Original frame at 210.000 s.

The tractor is isolated in the camera view above its UV-mapped image material.

Emission supplies the painted contribution even where little light falls on the surface. Other parts of Principled BSDF can still contribute to the material's response to light. The separate cube picker illustrates how a constant color can feed Emission.

Expected result: The isolated tractor shows its painted blue cab and brown body. The next close-up makes the Emission and Alpha endpoints legible.

If the socket labels are hidden at your zoom level, enlarge the shader graph. If your interface groups the emission controls, expand Emission.

## 11. Inspect the tractor with an unlinked, nearly black Base Color (03:37–03:57)

1. If a link feeds Base Color in your exercise, cut that wire using the narrated Ctrl+right-mouse drag across it. Keep the image links to Emission and Alpha.
2. Open the unlinked Base Color swatch and lower Value toward black. Use the sampled 0.004 as a near-black reference. Exact black is a learner choice.
3. Close the picker and compare the painted detail and highlights on the tractor.

Original frame at 230.000 s.

The Base Color picker shows a near-black HSV Value of 0.004.

Darkening Base Color reduces the color contribution from diffuse lighting while the paint remains visible through Emission. The captured picker shows a sampled value and leaves the exact value after closing unspecified.

Expected result: Base Color is dark and unlinked. The image still drives Emission and Alpha, and BSDF still drives Surface.

If the paint disappears, trace image Color back to Emission. If Ctrl+right-mouse drag differs in your keymap, use Cut Links on the Base Color connection.

## 12. Compare Specular IOR Level on the tractor hood (03:58–04:12)

1. Switch to the distinct mat_7 hood material in the 4.5.0 EEVEE example. Identify the existing Mix Color link to Base Color and expand Specular.
2. Compare IOR Level 0.822 and 0.196 with Roughness at 0.023. Watch the highlight strength and how clearly the painted markings read. Try IOR Level 0.000 for the next comparison.

Original frame at 250.000 s.

The painted brown hood is visible with IOR Level at 0.196 and Roughness at 0.023.

IOR Level in Specular is the control under comparison. The main IOR field stays at 1.450 in the sampled hood graph. The two previews show different appearances, and the supplied frames leave other intervening edits unspecified.

Expected result: You can identify both IOR controls and compare how the painted hood reads across the sampled IOR Level settings.

If the material shows an image linked to Emission and an unlinked Base Color, you are still looking at the earlier tractor example. Select the mat_7 hood setup or use a separate painted material for practice.

## 13. Compare scalar Roughness before connecting a map (04:13–04:30)

1. On mat_7, set Specular > IOR Level to 0.000 for the comparison. Inspect the hood at Roughness 0.597 and 1.000.
2. Watch the highlights and locate the Roughness socket where a map can be connected. Recommendation for another asset. Keep the view and lighting fixed while you choose a suitable roughness value.

Original frame at 270.000 s.

The wider mat_7 graph shows Roughness unlinked at 1.000 as the narration introduces a map.

This hood exercise uses numeric Roughness values. The following cube example shows a separate setup in which an image drives the socket.

Expected result: The painted hood remains visible, and the unlinked Roughness input shows a numeric value at the end of this comparison.

If the Roughness slider is hidden by an incoming link, use a material with an unlinked Roughness input for the scalar comparison.

## 14. Drive Roughness with a grayscale map and inspect Metallic (04:30–04:47)

1. Switch to the dark cube example. Trace the grayscale Image Texture output Color to Principled BSDF Roughness and inspect the mottled reflections.
2. Compare the Metallic values in the two sampled cube setups. In the second, trace UV through Mapping into the roughness image, then verify that Metallic is still a scalar.
3. Recommendation for your own test. Load a grayscale roughness map, set its Color Space to Non-Color, and connect Color to Roughness. Keep the view and other shader controls fixed while varying Metallic.

Original frame at 275.000 s.

The image wire feeds Roughness on the dark cube material, producing a mottled reflection pattern.

A roughness map supplies a value across the surface, with darker areas smoother and lighter areas rougher. The two source samples use different objects, views, Blender versions, and Specular settings, so use your own fixed setup to isolate Metallic.

Expected result: A wire reaches Roughness in place of the scalar field and the preview shows variation in reflection sharpness. Metallic remains adjustable as a scalar.

If the surface is uniformly sharp or matte, check that the map has visible grayscale variation and that Color reaches Roughness.

## 15. Load a photo and connect it to Base Color (04:48–05:23)

1. Choose a local photo or texture. Continue with the current mesh or open a new scene, then select a mesh with a Principled BSDF material. Recommendation for this exercise. Choose an image with details you can recognize when it shifts or stretches.
2. In the Shader Editor, use Shift+A > Texture > Image Texture. Click Open, choose the image, and click Open Image. Connect Image Texture Color to Principled BSDF Base Color and keep BSDF connected to Material Output Surface.
3. To remove the connection, use the narrated Ctrl+right-mouse drag or Cut Links. Recommendation for swapping the picture. Load another image in the same node to keep the links.

Original frame at 318.500 s.

In hom_blender.blend, the loaded photo feeds Base Color on both visible cubes.

The footage moves from a cube with scalar Roughness and the previous image disconnected to a separate photo material in hom_blender.blend. The photo's open Vector input is the starting point for the coordinate exercise.

Expected result: A wire joins Color to Base Color and the photo is visible in the material preview.

If the object stays plain, confirm that the Image Texture has an assigned file, Color reaches Base Color, and the viewport is showing materials.

## 16. Set up the texture coordinate chain with Node Wrangler (05:24–05:42)

1. Following the narrated setup, enable Node Wrangler, select Principled BSDF in the Shader Editor, and press Ctrl+T.
2. Inspect the generated graph. When you already have a loaded image, connect Mapping Vector directly to that image node's Vector input and keep Color connected to Base Color. If the newly created Image Texture is empty and already feeds Base Color, load your chosen image into it.
3. Trace Texture Coordinate UV through Mapping to the single loaded Image Texture that supplies Base Color. Allow the preview to finish compiling before comparing it.

Original frame at 330.000 s.

Mapping Vector now feeds the loaded photo directly and the photo is visible again on both cubes.

The photo example briefly shows an empty image node in the coordinate path. The later photo frame shows the direct Vector connection. A separate shortcut shot uses an empty Image Texture as the node ready to receive a file.

Expected result: The Image Texture that drives Base Color receives a direct Vector link from Mapping, and its assigned photo appears after the preview updates.

If the chain passes through the Color output of an empty Image Texture, connect Mapping Vector straight to the loaded image's Vector input.

## 17. Build Texture Coordinate and Mapping by hand (05:43–06:01)

1. Use or load a recognizable image in the existing Base Color Image Texture. The demonstration now uses a wolf JPEG in Material with an existing cross-shaped cube UV layout.
2. Add Texture Coordinate with Shift+A > Input > Texture Coordinate and Mapping with Shift+A > Vector > Mapping. Connect Generated to Mapping Vector, Mapping Vector to Image Texture Vector, and image Color to Base Color. Use Flat projection to follow the enlarged demonstration.

Original frame at 355.000 s.

Generated feeds the Point Mapping node, giving a clear image on top and stretched bands on the sides.

Use this manual chain whenever you need direct control over the chosen coordinate output. The lesson first shows an existing UV branch, then shows a Generated branch driving the image in the enlarged material view.

Expected result: You can follow the active Vector chain from Generated to the image. On the source cubes, the top shows recognizable photo detail and at least one side stretches into bands.

If you have two coordinate branches, check which Mapping output actually reaches the loaded Image Texture before judging the preview.

## 18. Test how Mapping transforms change image sampling (06:02–06:12)

1. Follow the upper branch in the sampled graph and feed its Point Mapping from UV. Change Location X or Y and look at which part of the image the faces sample.
2. Inspect Rotation and Scale. Compare the sampled near-right-angle X Rotation with a neutral preview. Recommendation for an independent test. Start with zero Location and Rotation and unit Scale. Try Z Rotation for an in-plane turn of the Flat UV image, then change X or Y Scale separately.

Original frame at 365.000 s.

The active UV-driven Mapping has X Rotation of 88.6° and the cubes show pale bands.

Mapping transforms the sampling coordinates while the mesh stays in place. With Flat projection, an X Rotation near 90° can compress variation along one sampled axis. The recorded preview also includes nonzero Location.

Expected result: Location and Scale affect placement or coverage, and the source's near-90° X Rotation sample shows strong banding.

If the image is stretched and you want a neutral starting point, restore Location and Rotation to zero and Scale to 1.000. The footage shows the highlighted Reset All to Default Values menu item, with execution unverified.

## 19. Compare Generated coordinates with the existing UV layout (06:13–06:33)

1. Use Generated to try Blender's built-in normalized 3D coordinates. Connect that branch all the way through Mapping to Image Texture Vector when you want to see its effect.
2. Use UV to follow the mesh's active UV map. In Edit Mode, inspect the cube's cross-shaped layout over the wolf image in the UV Editor. Start a scale transform on the selected UVs and observe the new coverage before confirming or canceling.

Original frame at 375.000 s.

The cross-shaped UV layout expands over the wolf image during an interactive scale preview.

The UV Editor overlay shows the mesh's existing UV layout. Scaling the selected UVs changes which parts of the photo the faces sample. The displayed 1.8674 is the live UV Editor transform. The later sampled layout is smaller, and confirmation of the illustrated scale is unverified.

Expected result: You can see where the selected faces sample the image. The preview uses whichever coordinate branch actually reaches Image Texture Vector.

If switching a Texture Coordinate output has no visible effect, check that its Mapping output reaches the loaded Image Texture. An open Vector output leaves that branch inactive in the image path.

## 20. Trace the final UV chain and compare the closing previews (06:34–06:46)

1. Trace the switch from the lower branch to the upper branch. Connect Texture Coordinate UV to the active Point Mapping's Vector input and connect its Vector output to the wolf Image Texture Vector. Keep Color connected to Base Color and BSDF connected to Surface.
2. Compare the 400 s preview with the 405.97 s cover. Identify the changed Location and X Rotation values before interpreting the change in image detail. Recommendation for your own comparison. Vary one Mapping control at a time from a neutral setup.

Original frame at 400.000 s.

The upper UV branch drives the wolf image at X Rotation 120°, with some image detail still visible on the cubes.

The same upper branch is active in both closing previews. Location and X Rotation both change, so the pair illustrates different sampling states without isolating the effect of a single setting.

Expected result: You can follow UV → Mapping Vector → Image Texture Vector, then Color → Base Color and BSDF → Surface. The last sampled preview shows pale bands on the cubes.

If the preview does not respond to edits, verify which Mapping output feeds the image. If you want recognizable image placement on your own mesh, return that active Mapping to neutral values and inspect the UV layout.

## Finishing the lesson

Trace each material from its input to Material Output Surface. For the landscape, follow image Color to Emission and image Alpha to Alpha. For the photo and wolf exercises, follow the active Texture Coordinate output through Mapping into Image Texture Vector, then follow image Color into Base Color. For the roughness exercise, follow the grayscale image into Roughness. Recommendation for practice. Save a working copy and compare one setting at a time in a fixed view when you want to identify what changed the appearance. Source attribution is B471 English original, lesson 17. A public source URL was unavailable.

Source: B471 English original, lesson 17 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
