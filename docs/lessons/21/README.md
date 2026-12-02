# Lesson 21 · Paint textures and repair stretched camera projections

**Original and starting point.** B471 English `21.mp4` opens on a cube. Give the object UVs and a writable paint image, or select an existing texture to retouch. At 02:05, the green image at left and the cube at right show the same white strokes. Save painted images explicitly. The later house example starts with a working camera projection. Lesson 20 demonstrates how to create one. [Projection](../20/README.md)

**Candidate method.** Keep the original projected image and the `Projection` UV map. Create the second map `Clear`, unwrap, then bake the projected color through an `Emission` shader into a separate active image. At 09:08 the `Clear` UV path drives the `Vector` inputs of `Clear.001` and `mask`. At 09:42 Cycles shows `Bake Type` set to `Emit` and the bake is at 2%. At 09:50 the house paint appears in the new layout. Paint corrections on the newly visible faces. A black/white mask lets the artist choose the clean or projected shading locally at 10:41–11:14.

For the supplied brush library and installation clip, see the [Chapter 3 companion list](../materials-projection-and-paint.md#companion-materials). External-editor retouching starts from an existing paint image in [lesson 22](../22/README.md).

Learn to paint UV-mapped images, control where the brush deposits paint, and combine several paint images in a material. Then bake a camera projection into a second UV layout, retouch the bake, and paint a mask that keeps the original projection wherever it still works well.

Original frame at 698.640 s.

The finished house wall shows the retouched pale return beside the colored window, mint stonework, and plants. Clear.001 is visible as a separate atlas. The final Mix Shader uses black portions of mask for the repaired atlas and white portions for the original Projection.

## You will need

The main demonstration shows Blender 3.6.0. The brush asset, header popover, and keymap cutaways show Blender 4.5.0. Locate the paint slot and brush controls in your version and check Preferences > Keymap before relying on a shortcut.

Starting scene: Start the practice exercises in a new Blender scene with the default Cube selected and its existing UV map. Continue on that cube when the lesson returns to the green Texture_1 image and its later crate-style paint. The Blender 4.5.0 cutaways use a separate prepared Cube.001 with Material.001. For equivalent brush tests, use a second UV-mapped cube with an editable Base Color image and contrasting paint dabs. A pressure-sensitive pen and tablet are needed to test pressure response. Repeating the brush-image exercises requires a local white-on-black mask image and a brush texture image. Repeating the library import requires the original brush asset file or an equivalent Blender brush asset file. For the Clone and projection-repair exercises, use a working copy of the original house project if you have it. A distributed copy of House_demo_1_2.blend, House_demo_1_3.blend and the exact Projection image remains unverified. The local Chapter 3 companion directory contains brushes4_3.blend and its installation video. For an equivalent exercise, prepare a UV-mapped wall or prop with recognizable surface detail and an already aligned camera projection. Preserve that alignment before adding the Clear UV map. The study note itself requires no additional files.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| First Base Color image | Add Paint Slot opens at 1024 × 1024 px, with Alpha enabled, Generated Type Blank, and 32-bit Float disabled. Later fields show several candidate sizes. Choose the working dimensions and green fill. The accepted dimensions and exact green value are unresolved. |
| Brush shortcut example | The demonstrated F and Shift+F adjustments settle at Radius 67 px and Strength 0.394. Check the local Sample Color binding separately. |
| Cube image blend | Mix data type Color, blend mode Add. Factor 0.500 is readable in the preceding Mix state and is a starting value for Add. The completed Add readout is soft. |
| Smart UV Project dialog | Angle Limit 66°, Margin Method Scaled, Island Margin 0.000, Area Weight 0.000, Correct Aspect enabled, Scale to Bounds disabled. These are dialog values before confirmation. |
| Generated image mask | 2048 × 2048 px, Alpha enabled, Generated Type Blank, 32-bit Float disabled, black Color swatch. The numerical color and alpha values are unresolved. |
| UV routing and bake source | Two Point Mapping nodes, each with Location 0 m, Rotation 0°, and Scale 1.000 on all axes. Projection drives Emission Color at Strength 1.000 for the bake. |
| Cycles Bake | Bake Type Emit, Target Image Textures, Clear Image enabled, Margin Type Adjacent Faces, Size 16 px. |
| Final Mix Shader | mask Color feeds Fac. The Clear.001 BSDF goes into the upper Shader input and the Projection BSDF into the lower Shader input. Shader feeds Material Output Surface. |

## 1. Enter Texture Paint on the default cube (00:00–00:36)

1. Open a new scene and select Cube.
2. Click the Texture Paint workspace tab. You can also choose Texture Paint from the 3D Viewport mode selector.

Original frame at 30.000 s.

The Texture Paint workspace shows the cube's UV outlines, the magenta cube, and the open mode menu.

The default cube supplies UV coordinates for the first paint image. The workspace places the flat image and the 3D surface side by side. The subtitle mentions Tab, but the key combination is unclear from the frame.

Expected result: The mode selector reads Texture Paint and the Image Editor shows the cube's UV layout.

Select Cube in the Outliner first if the paint mode is unavailable. Use the mode selector if the keyboard binding is unclear.

## 2. Open Add Paint Slot for Base Color (00:37–00:56)

1. In Active Tool settings, find Texture Slots and set Mode to Material.
2. Click + beside No Textures and choose Base Color. Check the settings in Add Paint Slot before confirming.

Original frame at 55.000 s.

The first Base Color paint slot is open with its initial image settings.

Adding the slot creates an image the material can use as a paint target. The cube remains magenta while the dialog is open.

Expected result: Add Paint Slot exposes Name, Width, Height, Color, and an OK button.

If Texture Slots is elsewhere in your layout, look for the paint-slot popover in the 3D Viewport header as shown in the next example.

## 3. Locate the paint target and trace its shader in Blender 4.5.0 (00:57–01:05)

1. In the separate Cube.001 example, open the paint-slot popover in the 3D Viewport header. Find Untitled in Material mode.
2. Trace Texture Coordinate UV to the Mapping Vector input, Mapping Vector to the Untitled Vector input, Untitled Color to Principled BSDF Base Color, and Principled BSDF BSDF to Material Output Surface.

Original frame at 60.000 s.

The viewport-header popover identifies Untitled, and the Shader Editor shows how it feeds the material.

This cutaway uses a prepared material. The slot identifies the editable image, and the shader graph shows how the surface reads it.

Expected result: You can identify the selected paint image and trace its UV and Base Color connections.

Recommendation. On another mesh, check the material assignment, the active image, and the UV placement of a small test mark.

## 4. Choose the size and green fill for Texture_1 (01:06–01:52)

1. Return to the open dialog on Cube. Name the image Texture_1 and keep Generated Type set to Blank.
2. Choose a light, vivid green in Color. Match the swatch by eye if you want the demonstrated appearance.
3. Choose Width and Height for the detail you need and click OK. The lesson shows several trial sizes. Use the initial 1024 × 1024 px setting if it meets the needs of the practice cube.

Original frame at 112.000 s.

Texture_1 has a green swatch. Width reads 2048 px and the active Height field displays 1024 before confirmation.

The fields change during the demonstration. The earlier readable HSV values belong to the neutral swatch. The accepted dimensions and exact numerical green value are unresolved. The narration relates resolution to visible detail, the number of textures, and GPU memory.

Expected result: After confirming, Texture_1 appears in Texture Slots and the cube takes on its green fill.

Recommendation. If several images exceed your working memory budget, lower the resolution where less detail is visible or work on the images in separate scenes.

## 5. Paint Texture_1 and compare the two editors (01:53–02:03)

1. Select Texture_1 as the paint target. Use Draw with white as the primary color and make a short stroke on the cube.
2. Compare the mark with its placement over the UV outlines in the left Image Editor. With that editor in Paint mode, add a short test mark inside a UV face and check it on the cube.

Original frame at 120.000 s.

The green Texture_1 image shows a white zigzag and the green cube shows light paint marks.

The two editors show the same image in different ways. The flat view follows UV orientation. The still does not identify which editor received the first stroke.

Expected result: A mark inside a used UV region appears in the corresponding place on the model.

If the editors show different marks, check that both are displaying Texture_1 and that the test mark is inside a used UV region.

## 6. Open the viewport sidebar for Active Tool controls (02:04–02:23)

1. With the pointer over the 3D Viewport, press N to open the sidebar.
2. Select Tool and expand Active Tool.

Original frame at 135.000 s.

The viewport sidebar is open with the Tool tab on its edge. The Properties editor sits farther right.

The video opens a sidebar within the viewport. The pictured sidebar is on Screencast Keys, so select Tool to reach the controls named in the narration.

Expected result: You can reach the paint tool's controls from the viewport sidebar while keeping Texture_1 active.

If N affects the wrong editor, move the pointer over the 3D Viewport and try again.

## 7. Find brush presets and Brush Settings (02:24–02:31)

1. In the Blender 4.5.0 example, open the brush asset picker and browse Essentials > Brushes > Mesh Texture Paint.
2. On the Blender 3.6.0 cube, use Brushes and Brush Settings under Active Tool > Draw to locate the current brush, Blend, Radius, Strength, and Color Picker.

Original frame at 144.000 s.

The Essentials picker is open with Paint Hard highlighted in Mesh Texture Paint.

Use the brush picker to choose a preset. Use Brush Settings to adjust how the selected brush paints.

Expected result: You can identify the active brush and find its Radius and Strength controls.

If you are following the green cube exercise, confirm that Texture_1 is still selected before painting with the chosen brush.

## 8. Adjust Radius and Strength with the mouse (02:32–02:44)

1. With the pointer over the 3D Viewport, press F, move the mouse to resize the brush, and confirm the adjustment.
2. Use Shift+F to adjust Strength. Confirm, then compare a test stroke with the earlier paint.

Original frame at 162.000 s.

After the shortcut adjustments, Brush Settings reads Radius 67 px and Strength 0.394.

Radius changes the brush footprint. Strength lets you compare how much paint the brush applies. Watch the live readout during adjustment and confirm the settled value in Brush Settings.

Expected result: The brush circle responds to the Radius change and the settled Strength field reflects the second adjustment.

If a shortcut fails to respond, change Radius or Strength directly in Brush Settings and test the stroke again.

## 9. Sample paint color and verify the local key binding (02:45–03:02)

1. Hover over an existing painted dab and invoke Sample Color. Watch the primary brush swatch for the sampled color.
2. In Edit > Preferences > Keymap, search by Name for sample and read the entries under Image Paint. Use the binding shown in your installation, or deliberately remap it if needed.

Original frame at 180.000 s.

The later Preferences view lists S and Shift Ctrl X under Image Paint > Sample Color.

The sample swatch changes from blue to red. The earlier Preferences frame lists Shift X and Shift Ctrl X for Image Paint. The later frame lists S and Shift Ctrl X. These are two displayed keymap states, so check the active binding locally.

Expected result: Sampling a contrasting dab updates the primary swatch.

If the swatch stays the same, check the Image Paint group in Preferences and try the binding with the pointer over the painted surface.

## 10. Test Radius and Strength pen pressure separately (03:03–03:11)

1. On the green cube, find the stylus buttons beside Radius and Strength in Brush Settings.
2. Recommendation. With a pressure-sensitive pen, enable one property at a time and compare light and firm strokes on a spare patch.

Original frame at 186.000 s.

The inset points to the pen pressure buttons. The live TexDraw settings behind it show their own values.

Separate tests let you see the difference between changes in stroke width and changes in paint strength. The inset and the live controls show different values.

Expected result: Stroke width or paint strength varies with pressure according to the enabled control.

If you are using a mouse, use this step to identify the toggles and leave the pressure-response test for a tablet.

## 11. Load a white-on-black brush Texture Mask (03:12–03:35)

1. Expand Texture Mask and click New. Use the control beside the texture field to open its settings in Properties. The caption calls the control Show Texture Path.
2. In the Brush Mask texture context, use Type Image or Movie and open a local white-on-black mask image under Image.
3. Follow the caption's instruction to try View Plane and give the setup an identifiable name. Check the mapping field and make a test stroke.

Original frame at 210.000 s.

The loaded 1.png shows a white angled mark on black. The visible mapping field still reads Tiled.

Texture Mask changes the brush footprint on the editable paint image. The caption asks for View Plane, while the visible settings still show Tiled. The applied mapping and renamed texture are unresolved.

Expected result: The thumbnail shows the high-contrast brush mask and a test stroke reveals its effect on Texture_1.

If the pattern repeats when you want a view-aligned footprint, check the mapping field. Use an equivalent high-contrast image if 1.png is unavailable.

## 12. Draw a straight stroke with Line (03:36–03:49)

1. In Stroke, set Stroke Method to Line. Choose a contrasting color such as the blue used in the example.
2. Drag out a line on a cube face and check its matching mark in the Image Editor.

Original frame at 225.000 s.

A blue segment runs down the cube face and appears sideways in the corresponding UV region.

The line follows the dragged segment on the model. Its direction in the image depends on the orientation of the face's UVs.

Expected result: A straight blue mark is visible in both editors.

If you get a freehand mark, reopen Stroke and confirm that Stroke Method reads Line.

## 13. Register a folder for brush assets (03:50–04:21)

1. If you have the lecture brush asset file or an equivalent asset file, place it in a local directory of your choice.
2. Open Edit > Preferences > File Paths > Asset Libraries. Add or use an existing library and set its Path with the folder chooser. Click Accept for the chosen folder.
3. Open the Asset Browser or brush asset shelf and look for the library's brushes in Texture Paint.

Original frame at 242.000 s.

File Paths shows the User Library and its registered Blender_library directory.

The folder registers a library that can be used across projects. The filtered file view contains brushes4_3.blend, but the exact lecture attachment name is unresolved.

Expected result: The library path appears in Preferences and assets from a valid brush library file are available to browse.

If the library is empty, verify that its Path points to the containing folder and that the file contains brush assets. The following Mask exercise uses a brush from the default set.

## 14. Create a UV-based Stencil Mask image (04:22–04:44)

1. On the separate paintable gray cube, choose the Mask brush. Open the masking popover beside the viewport's paint-slot selector.
2. Enable Stencil Mask, click New under Stencil Image, and choose a working resolution. Set UV Layer to the UV map you intend to use. The example shows UVMap.
3. Keep Cavity Mask off while testing the stencil on its own.

Original frame at 276.000 s.

Stencil Mask is enabled with New and Open available, UVMap selected, and a black Display Color.

Stencil Image holds the mesh's UV-based paint mask. The earlier brush Texture Mask supplies a brush footprint. The Stencil Image creation settings are unresolved.

Expected result: Stencil Mask is enabled and Stencil Image contains an image on the intended UV layer.

If the mask lands on the wrong part of the mesh, verify UV Layer before painting into it.

## 15. Paint protection into the stencil and test with Paint Hard (04:45–04:58)

1. Use Mask over a patch you want to protect. Switch to Paint Hard and paint across its edge.
2. Recommendation. Toggle Stencil Mask off briefly and check the underlying Base Color image. Re-enable it to continue painting with protection.

Original frame at 296.000 s.

Red paint surrounds a dark patch with Stencil Mask enabled and 1233 assigned on UVMap.

The dark Display Color shows the mask's footprint. Inspect the Base Color image to judge where the test stroke landed. The footage leaves the pixels under the overlay obscured.

Expected result: The crossed test stroke paints up to the protected patch, whose existing Base Color remains visible when you hide the overlay.

If the stroke covers the protected patch, check that 1233 or your own Stencil Image is still assigned and Stencil Mask is enabled.

## 16. Limit paint to selected faces on the crate-style cube (04:59–05:16)

1. Return to the Texture_1 exercise. Use a mesh with separately selectable face regions. In Edit Mode, select the faces you want to paint.
2. Return to Texture Paint and enable the face-selection paint mask using the square control beside the mode selector.
3. Make a test stroke across a selection boundary. Use the Select menu's invert operation if you want the complementary selection.

Original frame at 315.000 s.

The mask control is active. Pale overlays cover the outer front bands, and the center band remains full color.

Mesh face selection sets the paint boundary. The blue top and pink-and-blue X are already present when this exercise begins. Use any equivalent painted mesh with distinct face regions.

Expected result: The test stroke deposits paint on the selected faces. Invert the selection to test the complementary region.

If the whole side behaves as one region, inspect its topology in Edit Mode. The next exercise shows how to trace a new boundary.

## 17. Trace a custom paint boundary with Knife (05:17–05:24)

1. On Cube.001 in Edit Mode, use Knife to trace an outline where paint should stop. Cross the shared edge wherever the boundary continues onto the next face.
2. Recommendation. Confirm the cut, verify the resulting faces are individually selectable, and select the desired region before using the face-selection paint mask.

Original frame at 321.000 s.

An in-progress Knife outline crosses the top-front edge twice.

A cut supplies selectable face boundaries for the same paint-masking workflow. This frame captures the path before confirmation.

Expected result: Once confirmed, the traced edges divide the intended faces and the resulting regions can be selected independently.

If the region cannot be selected after confirmation, inspect the joins around the outline and check whether the cut connects across the shared edge.

## 18. Position a brush Texture stencil and try Soften and Smear (05:25–05:36)

1. On the crate-style cube, load a brush image in Texture and set Mapping to Stencil. Use the right mouse button to position the stencil and the left mouse button to paint a test mark.
2. Inspect Soften and Smear. Recommendation. Try Soften across a hard edge and use Smear to pull existing paint across an adjacent patch.

Original frame at 330.000 s.

Brush_3 uses Stencil mapping for Texture.008, and the crate front shows irregular blue coverage.

This Stencil mapping positions the brush image in the view. The exact stencil transform is unresolved. The later shot selects Soften and mentions Smear, leaving their separate effects for a practice test.

Expected result: The stencil gives the test paint an irregular footprint. In separate tests, Soften diffuses a sharp transition and Smear carries existing color in the stroke direction.

If the brush image will not reposition, check that Mapping in Texture is set to Stencil and that the pointer is over the viewport.

## 19. Position the 3D Cursor for Clone sampling (05:37–05:56)

1. On a textured wall or an equivalent prop, select Clone in Texture Paint and orbit until a recognizable source detail is visible.
2. Use the captioned Shift + Right Mouse Button gesture to place the 3D Cursor for the source setup. Verify the gesture in your keymap if needed.
3. Recommendation. Try a short sample-to-destination stroke on a working copy. Return to the practice cube for the image-layer exercise.

Original frame at 348.000 s.

In House_demo_1_2.blend the 3D Cursor is being moved onto the pale wall below the window.

This example starts from a house wall with the Clear image displayed. The sequence establishes cursor placement for the Clone setup. The corresponding transfer and final cursor position remain unresolved.

Expected result: The chosen source detail is visible and the 3D Cursor is positioned for a Clone test.

If a test samples an unexpected area, check the Clone source settings and active paint image, then try again using a recognizable detail.

## 20. Add a second Base Color paint image (05:57–06:15)

1. On the prepared cube with one painted image, open Texture Slots in Material mode. Click +, choose Base Color, and confirm the new image in Add Paint Slot.
2. Select each slot in turn to see which image is active. Recommendation. Compare the result with Material Preview or Rendered before adding the blend node.

Original frame at 360.000 s.

The second Add Paint Slot dialog shows Material.001 Base Color with an initial 1024 × 1024 px size.

The selected slot controls where the brush writes. The shader links control which image the material displays. This dialog is from the Cube.001 cutaway. The later graph uses Texture_1 and Material Base Color.

Expected result: Texture Slots has two selectable entries and you can identify the second editable image.

If the material still shows the original image, inspect the Base Color link in the Shader Editor before making further paint edits.

## 21. Combine the cube's two images with a Color Mix node (06:16–06:44)

1. In the Shader Editor, add Mix and set its data type to Color. Connect Texture_1 Color to A, Material Base Color Color to B, and Result to Principled BSDF Base Color. Keep Principled BSDF BSDF connected to Material Output Surface.
2. Set the blend mode to Add. Use 0.500 as a starting Factor and compare the image contributions.
3. Select the Image Texture node you intend to edit and confirm the matching row in Texture Slots before painting.

Original frame at 397.000 s.

The completed Add wiring feeds Base Color and Material Base Color is selected for painting.

Both images contribute through the Mix node. Factor 0.500 is readable in the intermediate state. The completed Add slider appears halfway, with softer digits.

Expected result: Both images feed the Color Mix node, Result reaches Base Color, and the intended image is highlighted in Texture Slots.

If an image has no effect, verify its cable reaches A or B. If a stroke changes the wrong image, check the active slot separately.

## 22. Save the paint images and add the save command to Quick Favorites (06:45–07:16)

1. Use Save All Images in Texture Slots, then save the Blender project.
2. To write a separate image file, select the image in the Image Editor and use Image > Save As as described in the narration. Choose the format, filename, and destination.
3. For repeated access, right-click Save All Images and choose Add to Quick Favorites.

Original frame at 434.000 s.

The Save All Images context menu contains Add to Quick Favorites.

The lesson treats image edits and the project save as separate operations. The demonstrated views show the controls. The output path, format, and completed save are unresolved.

Expected result: You can reach Save All Images from Texture Slots and reopen your project with the paint intact after saving or packing the images.

If paint is missing after reopening, verify that each edited image was written to disk or packed before saving the .blend.

## 23. Inspect the house wall's existing camera projection (07:17–07:49)

1. Open the earlier projected wall or prepare an equivalent wall with an aligned source image. Compare the projected facade in the viewport with the source in the image pane.
2. Orbit the wall to inspect where detail stretches around a corner. Enter Edit Mode and find Object Data Properties > UV Maps.

Original frame at 450.000 s.

The source Projection image and the projected window and wall artwork are visible together.

This stage starts from an already aligned projection. The window provides a recognizable alignment reference while you inspect surfaces that need repair.

Expected result: The original projection is visible on the wall and you can identify the existing UV map before editing it.

If the window is misaligned from the intended camera view, correct the source projection on a working copy before adding the paint layout.

## 24. Preserve Projection and add the Clear UV map (07:50–08:03)

1. In Object Data Properties > UV Maps, name the existing camera-projected map Projection. Use + to add the Clear map.
2. Keep Projection render-active as shown by the camera icon for this setup. Select the Clear row before starting the unwrap.

Original frame at 475.000 s.

Clear is selected for editing while the camera icon remains enabled beside Projection.

Projection preserves the existing image alignment. Clear will hold the separate unwrap. The row highlight identifies the editing map and the camera icon identifies the render-active map.

Expected result: Projection and Clear appear in UV Maps, with Clear selected for the new unwrap.

Check the row highlight before unwrapping so the original Projection coordinates remain intact.

## 25. Unwrap Clear with Smart UV Project (08:04–08:33)

1. In Edit Mode, select the wall faces to unwrap and choose Clear in UV Maps. Run Smart UV Project.
2. Use the demonstrated dialog as a baseline and confirm with OK. Inspect the resulting islands in the UV Editor.
3. Recommendation. On a substitute wall, test the island splits and choose padding appropriate to your texture resolution and bake margin.

Original frame at 510.000 s.

Clear has a distinct island layout, and the house wall still displays the projected image.

The new layout gives the bake and hand painting their own atlas. The 0.000 margin is visible before confirmation. The final applied margin is unresolved. The graph in the result shot already includes some later setup.

Expected result: Clear displays a separate set of usable UV islands while the wall still shows the source projection.

If the wrong map changed, undo the unwrap, select Clear, and run it again. Check island separation where different faces need independent paint.

## 26. Create editable images for the bake and mask (08:34–08:40)

1. In Texture Paint, keep the Projection image and add a generated paint image for the Clear bake. Identify it as Clear.001 in the Shader Editor.
2. Create a separate generated image named mask. Match the visible dialog settings for mask and click OK. Choose the Clear.001 size and creation settings for your project.

Original frame at 517.000 s.

The Add Paint Slot dialog shows mask at 2048 × 2048 px with a black Color swatch.

Clear is the UV map, Clear.001 receives the baked and retouched color, and mask supplies the blend factor. The Clear.001 creation settings and the numerical values behind the black swatch are unresolved.

Expected result: The material retains Projection and has two writable Image Texture nodes for the next steps.

If similar names cause confusion, check the image name inside the Image Texture node and the separate map name inside UV Maps.

## 27. Route Projection through Emission for the color bake (08:41–09:00)

1. Add or reuse a UV Map node set to Projection. Connect UV to the Mapping Vector input, and Mapping Vector to the Projection Image Texture Vector input.
2. Set the Mapping Type to Point with zero Location and Rotation and unit Scale on each axis.
3. Connect Projection Color to Emission Color. Set Strength to 1.000 and connect the Emission output to Material Output Surface.

Original frame at 540.000 s.

Projection Color drives Emission, and Emission is connected to Material Output Surface.

The source branch reads the original camera UVs. The temporary Emission surface provides the projected color for the Emit bake.

Expected result: The facade still follows the original projection, and Emission drives Surface.

If the alignment shifts, confirm that the UV Map field reads Projection and that the Mapping transform matches the original projection.

## 28. Route Clear UVs to Clear.001 and mask (09:01–09:12)

1. Set a second UV Map node to Clear. Connect UV to a second Mapping node's Vector input and keep its Point transform at zero Location and Rotation and unit Scale.
2. Connect that Mapping Vector output to both Clear.001 Vector and mask Vector. Leave the Projection Emission source connected to Surface while preparing the bake.

Original frame at 551.500 s.

One Clear Mapping node feeds both generated images while Emission remains connected to Surface.

Using the same Clear coordinates aligns the repaired color image with the painted mask. The bake destination UV selection is a separate check in the Bake step.

Expected result: Two Vector links leave the Clear Mapping node, one for each image texture.

If the mask and atlas disagree on where a patch belongs, trace both Vector links back to the same Clear UV Map node.

## 29. Bake the projected color into Clear.001 in Cycles (09:13–09:37)

1. Select the house-wall mesh, change Render Engine to Cycles, and make the Clear.001 Image Texture node active. Verify that Clear is the destination UV layout before baking.
2. In Render Properties > Bake, set Bake Type to Emit and Target to Image Textures. Use Margin Type Adjacent Faces and Size 16 px. Enable Clear Image for this initial bake.
3. Click Bake and wait for completion.

Original frame at 570.000 s.

The Bake panel shows Emit, Image Textures, Clear Image, and a 16 px Adjacent Faces margin.

The temporary Emission material supplies the color and the active image receives the result. The pre-bake UV selection action is unresolved in the footage, so verify the destination layout in your project.

Expected result: Texture Bake progress appears. After completion, Clear.001 contains projected color in the destination UV islands.

If the result uses the wrong layout, verify the bake UV selection and active Image Texture. Recommendation. Preserve a copy of any hand-painted atlas before using Clear Image again.

## 30. Inspect and save the baked atlas (09:38–09:48)

1. Display Clear.001 with the Clear UV outlines in the lower-left image pane. Check for recognizable wall, window, and stone details in the expected islands.
2. Save the baked image externally or pack it into the working .blend before starting paint edits.

Original frame at 584.700 s.

Clear.001 is visible with its Clear UV outlines after Blender reports that the bake was saved to the internal image.

The atlas confirms that projected detail has been transferred to the new layout. The displayed report concerns the internal image. The external filename, format, and save or pack completion are unresolved.

Expected result: The projected colors are arranged on the Clear islands and the working image can be reopened.

If the image resembles the original projection sheet layout, confirm the destination UV selection and the active Image Texture before rebaking.

## 31. Restore a lit preview and begin repainting the wall (09:49–10:02)

1. Use Clear.001 Color as Principled BSDF Base Color. For a single-image cleanup preview, connect that BSDF to Material Output Surface and keep the Projection branch available for the final mix.
2. In Texture Paint, select Clear.001 in Material-mode Texture Slots. Use Draw with a nearby wall color to cover a misplaced projection patch. Adjust Radius and Strength to fit the patch.

Original frame at 600.000 s.

Clear.001 is selected while pale paint covers part of the misplaced red artwork.

The caption says Principled BSDF was reconnected so lighting and shadows affect the texture. The pane with the immediate output wiring is outside this view. The demonstrated Draw settings vary with the patch.

Expected result: The painted wall remains lit while unwanted projected color is gradually replaced.

If the wall remains flat under lighting, trace the connection into Surface. If the bake image fails to change, confirm that Clear.001 is active in Texture Slots.

## 32. Refine the baked paint with Clone and lighter Draw strokes (10:03–10:26)

1. Keep Clear.001 active. Use Clone where nearby surface detail would improve the repaired area, then return to Draw at a lower Strength to blend wall colors.
2. Follow the narration's suggestion to prioritize surfaces and seams visible from the intended camera. Choose the source patch, color, and brush settings for your own view.

Original frame at 615.000 s.

The later Draw pass shows a retouched pale wall beside recognizable window and stone detail.

Clone can borrow nearby detail for a repair. The following lower-strength Draw pass gives finer control over color transitions. The exact Clone source-setting gesture for this pass is unresolved.

Expected result: The pale wall looks continuous across the repaired area and the intended facade detail remains recognizable.

If a stroke changes another image, stop and reselect Clear.001 before continuing. Compare the repair both from the intended camera angle and from the corner.

## 33. Assemble the two materials under a mask-controlled Mix Shader (10:27–10:58)

1. Connect Projection Color and Clear.001 Color to Base Color on separate Principled BSDF nodes.
2. Follow the captioned order. Connect the Clear.001 BSDF to the upper Shader input of Mix Shader and the Projection BSDF to the lower Shader input. Connect mask Color to Fac and Mix Shader Shader to Material Output Surface.
3. If you want the shown reroutes, hold Shift and drag across the relevant links with the right mouse button. Trace each cable through its reroute to the exact destination socket.

Original frame at 655.500 s.

The intermediate graph shows three reroutes and crossed branch order. Use the captioned order, confirmed by the closing graph.

The intermediate graph puts Projection in the upper input and Clear.001 in the lower input. The caption directs the opposite order, which the closing graph confirms. Input order determines which branch the black and white mask areas select.

Expected result: The two BSDFs reach their intended Shader inputs and mask Color controls Fac. At Fac 0 the mix uses Clear.001. At Fac 1 it uses Projection.

If the mask selects the wrong surface, trace each green link through its reroute to the actual Mix Shader socket.

## 34. Preview and paint the black-and-white mask (10:59–11:17)

1. Select mask in Texture Slots. If your setup supports the captioned Ctrl+Shift+left-click on the mask Image Texture node, use it to inspect the mask by itself. Recommendation. For a manual preview, route mask Color through a temporary Emission shader to Surface.
2. Paint black where the repaired Clear.001 atlas should show and white where Projection should show. Rotate around the wall and check coverage.
3. Restore Mix Shader Shader to Material Output Surface after inspecting the mask. Confirm the intended upper and lower Shader inputs.

Original frame at 660.000 s.

The mask is active for painting and appears as white painted areas on a black surface in the viewport.

The grayscale preview makes coverage visible independently of the facade detail. Use the final input order for the intended black and white assignments. The shortcut's local configuration and exact preview connection are unresolved.

Expected result: The preview shows black and white wall regions. After restoring the mix, the two regions show the intended texture sources.

If the preview command changes the active slot, reselect mask before painting. If the textured result is reversed, check both Mix Shader input sockets.

## 35. Verify and save the finished projection repair (11:18–11:38)

1. Trace the final graph. Clear through Mapping feeds Clear.001 and mask. Projection through its own Mapping feeds the Projection image. Both Color outputs drive their respective Principled BSDF Base Color inputs.
2. Verify that the Clear.001 BSDF enters the upper Shader input, the Projection BSDF enters the lower input, mask Color enters Fac, and Mix Shader Shader enters Material Output Surface.
3. Inspect the repaired wall beside the preserved facade detail. Save or pack Clear.001 and mask, then save the working .blend.
4. Recommendation. If later reprojection matters to this asset, adjust the projection on a working copy and compare black and white mask regions. Test mesh movement separately if the project needs it.

Original frame at 690.000 s.

The closing graph resolves the Shader input order and the Mix Shader link to Material Output Surface.

The final material combines two lit texture branches. It uses the retouched atlas for masked repair areas and retains the camera projection for detail elsewhere. Later reprojection and mesh movement are separate tests.

Expected result: The final viewport shows a pale repaired wall beside the colored window, mint stonework, and plants, with the Mix Shader connected to Surface.

If a repaired region shows the old projection, check its mask color and the Mix Shader input order, then compare it with the Clear.001 atlas.

## Finishing the lesson

Keep the original Projection UV map, the Clear unwrap, the retouched Clear.001 image, and mask available in the working project. Use Save All Images or save the edited images individually, then save the .blend. Recommendation. Reopen the project and check that the painted images persist and that the restored Mix Shader gives the expected result across a mask boundary. Source: B471 English original, lesson 21, 11:38.735.

Source: B471 English original, lesson 21 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
