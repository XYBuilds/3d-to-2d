# Lesson 18 · Choose between seam-based UVs and a camera projection

**Original and starting point.** In B471 English `18.mp4`, the sphere starts with the primitive's UVs. For an all-around texture, mark the seam and unwrap the selected faces. Pause at 02:30 for the two circular islands. Draw across the surface and compare the width on the image and on the model at 03:00–03:25. Move islands outside the image boundary only when the texture is intended to repeat.

**Candidate method.** Use a fixed camera and the selected faces to project an existing painting onto the tractor. Compare 05:25–05:33 with the rotated view at 05:50–06:02. The oblique view exposes stretching on the wheels. The original painting supplies only what the camera saw. Lesson 17 uses the same named tractor project and lesson 20 applies the fixed-camera procedure to an oasis. The blue van's UV atlas at 04:24 is in `append_test.blend`, the project that illustrates world lighting in [lesson 19](../19/README.md). [Shading](../17/README.md) · [Projection](../20/README.md) · [Method evidence and handoffs](../materials-projection-and-paint.md)

Learn how UV coordinates place an image on a mesh. Unwrap a sphere into two hemispheres, compare paint marks in 2D and 3D, test which images repeat cleanly, and project a reference image onto a model from a fixed camera.

Original frame at 368.360 s.

The last frame places traktor_proj.png beside the textured tractor in Camera Perspective (Local). The cab uprights, hood, and large rear wheel line up closely from that angle. The image has dark window areas, and the model has open window apertures. An earlier off-angle view reveals stretching across the wheel and body, so the camera match and the off-angle appearance are separate checks.

## You will need

Most footage shows Blender 3.6.0. The unwrap instruction insert shows Blender 4.5.4 LTS, and the Unwrap Minimum Stretch menu insert shows Blender 4.5.0. Menu wording, shader socket labels, and loop-selection gestures may vary with the version and keymap. Check whether your UV Mapping menu offers Unwrap Minimum Stretch before attempting that comparison.

Starting scene: The lesson opens with a paper cube net, then uses existing textured cubes in hom_blender.blend. The hands-on unwrap can start in a fresh UV Editing workspace with the mesh area clear. The study note requires no additional files. For cube practice, prepare a UV-mapped cube and a square image with recognizable details. For sphere painting, supply an editable image and use a working copy. For the repeat comparison, prepare a UV-mapped plane, an ordinary photo with visibly different opposite edges, and a seamless texture. To repeat the van inspection, use a model that already has a UV atlas. The distribution of the original hom_blender.blend, append_test.blend, Village_road.blend, demonstration models, images, and brush_2 asset remains unverified. Exact generator reproduction requires the instructor's modified Entagma scene, whose full graph is unavailable. Exact tractor alignment requires the original mesh, camera setup, and traktor_proj.png. For projection practice, supply a comparable multipart mesh and a perspective image you can match with a camera.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Add UV Sphere on Sphere.001 | At 02:02.75, Segments 32, Rings 16, Radius 1 m, Generate UVs checked, Align World, Location 0 m on X/Y/Z, Rotation 0° on X/Y/Z. Use these as practice settings if desired. The first Sphere's creation panel was not shown. |
| Sphere paint material | At 02:50, Mapping is Point with zero Location and Rotation and unit Scale. Image Texture shows Linear, Flat, Repeat, Single Image. Texture Slots Mode is Material. |
| Sphere paint brush | At 02:50, brush_2 shows a black swatch, Blend Mix, Radius 29 px, Strength 1.000, Stroke Line, Spacing 3%, and Dash Ratio 0.803. Dash Length is obscured. The distribution of this exact brush remains unverified. |
| Grass generator Value | 7.100 at 04:39, 6.800 at 04:47.5, and 1.590 at 04:50. Choose a value by checking apparent feature size on your image. |
| Grass generator Format | 1024 × 1024 px at 100% is fully visible at 04:50. At 04:51, Resolution X is 2048 px and Resolution Y is still being typed. Choose both dimensions for your own output. |
| Tractor projection | Project from View is highlighted at 05:35 in Camera Perspective (Local). Camera transform, focal length, operator settings, and any subsequent UV alignment edits are unresolved. |

## 1. Read a cube's faces as a flat net (00:00–00:20)

1. Trace the six squares in the sketch. Imagine folding the net into a cube, then opening it along the cut edges.

Original frame at 20.000 s.

The paper net has four squares in a row, with one above and one below the same square.

Each square represents a face in the flat layout. A UV seam plays the role of a cut edge when the surface is unwrapped.

Expected result: You can follow each of the six flat squares to a different face of the folded cube.

If the fold is hard to picture, start with the square that has neighbors on all four sides.

## 2. Change the portion of the image sampled by the cube (00:20–00:34)

1. In Shading, compare the cube faces with the cross over the image in the UV Editor.
2. With the pointer over the UV Editor, select the cross. Use S to scale it and G to move it. Watch a recognizable image feature on the cube as you adjust the UVs.

Original frame at 30.000 s.

The enlarged UV cross covers more of the image, and the textured cube shows a different placement.

Scaling the UVs changes how much of the image a face samples. Moving the UVs changes which portion it samples.

Expected result: A recognizable image feature shifts or changes coverage while the cube geometry stays in place.

If the cube geometry moves, undo the transform and put the pointer in the UV Editor before using S or G.

## 3. Rotate the UV cross and bring it back into view (00:35–00:55)

1. Enter Edit Mode in the 3D Viewport and press A there to select the mesh. Open UV Editing if your layout has no UV Editor.
2. Select the cross in the UV Editor and use R to inspect the effect of rotation. Zoom out with the mouse wheel until the whole cross fits, then use G in the UV Editor to reposition it.

Original frame at 55.000 s.

The whole cross fits in the editor, with its junction square aligned over the image tile.

Rotation changes the orientation of the sampled image. Zooming the editor helps you see large UVs without changing their coordinates.

Expected result: You can inspect all six UV faces and see which square lies over the image.

If the UV Editor is empty, check Edit Mode and the mesh face selection in the 3D Viewport.

## 4. View the material and its UVs side by side with the mesh (00:56–01:11)

1. Start in UV Editing. Split the left UV Editor into an upper pane and a lower pane. The exact split gesture is unspecified.
2. Use the upper pane's editor-type selector to choose Shader Editor. Keep the UV Editor below it and the 3D Viewport on the right.
3. Select mesh faces in Edit Mode when you want to see their corresponding UVs.

Original frame at 70.000 s.

The Shader Editor is above the UV Editor, and the 3D Viewport is on the right. The lower UV pane currently shows its grid.

The arrangement lets you inspect mesh selection, UV placement, and material sampling in one workspace. The shader graph is already present in the demonstration.

Expected result: The upper pane shows the material and the lower pane can show the UVs of selected faces.

If you see only the grid, select a full face in the 3D Viewport and check the UV selection sync state.

## 5. Align the UV junction square with the image tile (01:12–01:25)

1. Compare the square over the photo with its texture placement on the cube.
2. Select the cross in the UV Editor and use G to line the junction square up with the tile. Choose the offset visually for your own image.

Original frame at 81.500 s.

The move readout has closed and the junction square aligns with the image tile.

Moving the whole cross preserves its shape and changes which image regions it samples.

Expected result: The cross shifts against the image boundary, and the cube's texture visibly responds.

Compare the cross with the image border. If they move together on screen, you may be panning the editor instead of translating the UVs.

## 6. Read a packed UV atlas on a detailed mesh (01:26–01:37)

1. Compare the selected van with the packed atlas. Locate a circular island, a long strip, and a larger panel within the image area.
2. Follow the existing shader wires to see how the van uses its image textures.

Original frame at 95.000 s.

The selected van, packed dif_optimised.jpeg atlas, and material graph are visible together.

A detailed mesh can use many separately placed UV islands within one texture area. The example starts with an existing atlas.

Expected result: You can distinguish several island shapes while keeping the selected van visible in Edit Mode.

If the UV wires are hard to distinguish from the artwork, zoom in on one region of the atlas.

## 7. Add a UV Sphere for the seam exercise (01:38–01:45)

1. Start in Object Mode with the mesh area clear. Put the pointer in the 3D Viewport, press Shift+A, and choose Mesh > UV Sphere.
2. Keep the sphere active. For practice, use a sphere with Generate UVs enabled and a continuous middle latitude loop. Step 9 records one set of suitable creation values.

Original frame at 105.000 s.

Sphere is active in Object Mode and the UV Editor shows its grid.

The latitude and longitude edges give you a visible route for the seam exercise.

Expected result: The new sphere has an orange object outline in the 3D Viewport.

If you see a triangular pattern across the whole surface, check that you chose UV Sphere in the Add menu.

## 8. Inspect the sphere's generated UV map (01:46–01:55)

1. Switch to Edit Mode and press A with the pointer in the 3D Viewport to select the entire mesh.
2. In the UV Editor, compare the quad rows and triangular polar rows with their counterparts on the sphere.

Original frame at 115.000 s.

The whole sphere is selected beside its rectangular generated UV layout.

This generated map provides a baseline for comparison with the two islands made by cutting the sphere at the middle latitude.

Expected result: The UV Editor shows selected rows of quads with a triangular row along each of the top and bottom edges.

If the layout is missing, check that the sphere has a UV map and that its faces are selected in Edit Mode.

## 9. Read the UV Sphere creation settings (01:56–02:02)

1. Read Generate UVs and the geometry settings in the Add UV Sphere panel on Sphere.001.
2. Recommendation for practice. Use these settings when adding your exercise sphere if you want the same visible primitive controls. Use the existing practice sphere if it already has the required latitude and a UV map.

Original frame at 122.750 s.

The Add UV Sphere panel shows Generate UVs enabled and the complete creation fields.

This panel documents Sphere.001. The earlier Edit Mode view supplies the generated-map example for Sphere, whose creation settings were not shown.

Expected result: You can identify the Generate UVs checkbox and tell the Object Mode outline here from the full Edit Mode selection in the previous step.

If the creation panel has closed, use the earlier image for the map comparison. A second practice object is optional.

## 10. Select the sphere's middle latitude loop (02:02–02:16)

1. Activate Sphere, enter Edit Mode, and enable edge selection. Find a horizontal edge on the middle latitude.
2. Use the loop-selection gesture in your keymap. The demonstration calls for a quick left-button double-click. Check that the path continues around the back of the sphere.

Original frame at 136.000 s.

The highlighted edge path runs across the middle latitude on the visible surface.

A closed middle cut can separate the two hemispheres. The early highlighted path runs longitudinally, so check the direction before marking the seam.

Expected result: The selection follows the middle circumference in one continuous loop.

If the selected path runs toward a pole, pick a horizontal edge on the middle ring and repeat the loop selection.

## 11. Mark the middle loop and unwrap two hemispheres (02:16–02:31)

1. With the middle loop selected, open the Edge menu with Ctrl+E and choose Mark Seam. The caption names the operation. Its menu selection falls between the reviewed views.
2. Put the pointer in the 3D Viewport, press A to select the mesh, then press U and choose Unwrap. The first solver is unresolved.
3. In the UV Editor, hover an island and press L to select its linked UVs. Recommendation. Use G to move it aside if the two islands are hard to distinguish.

Original frame at 150.000 s.

Two circular islands are visible. One is selected and being moved while the other stays unselected.

The marked middle cut allows the hemispheres to unwrap as separate UV islands. Moving one island demonstrates that the other is independent.

Expected result: You can select and move one hemisphere's UVs without moving the other.

If you still have one connected island, inspect the whole middle loop for a gap in the seam and unwrap the complete mesh again.

## 12. Try Minimum Stretch on the same seam layout (02:32–02:46)

1. Recommendation. In a build that offers it, select the whole mesh, press U, and choose Unwrap Minimum Stretch on the same seam layout.
2. Compare the spacing near each island's pole and outer rim with your first unwrap. Keep the seam layout fixed while you compare the solvers.

Original frame at 160.000 s.

The UV Mapping menu is open. The caption names Unwrap Minimum Stretch while Unwrap Angle Based is highlighted.

The narration proposes Minimum Stretch to redistribute UVs. The visible views establish two round islands and leave the committed solver and the amount of redistribution unresolved.

Expected result: The two hemispheres remain separate islands, letting you compare the spacing within each island.

If your UV Mapping menu lacks the entry, keep the first unwrap for the following paint comparison.

## 13. Open the same paintable image on the sphere and in 2D (02:47–03:10)

1. Keep the Shader Editor, Image Editor in Paint mode, and 3D Viewport in Texture Paint visible. In Texture Slots, use Material mode and make the same editable image active in both paint views.
2. To match the visible setup, connect Texture Coordinate UV to Mapping Vector, then Mapping Vector to Image Texture Vector. Connect Image Texture Color to Principled BSDF Base Color and Emission. Connect Principled BSDF BSDF to Material Output Surface.
3. Recommendation. Use a working copy of a landscape or another image with an identifiable landmark. In the standard keymap, use Numpad 3 for Right Orthographic and zoom in on the upper hemisphere.

Original frame at 170.000 s.

Village_road copy.jpg is visible in Paint mode and on the sphere, with the material graph above.

A shared active image lets you compare the same landmark on the flat island and the curved surface. The solver used for this pre-existing paint scene is unresolved.

Expected result: You can identify the same landmark in both views and see where the island center and rim sample the image.

If the two editors show different images, check the active Texture Slots entry and the image selected in the Image Editor before painting.

## 14. Compare two dark strokes across the paint views (03:11–03:40)

1. Recommendation. Use a dark Draw brush with Stroke set to Line on your image copy. Drag a near-vertical test line in the 3D Viewport from near the top of the hemisphere toward the midline.
2. Make a second nearby line. Compare the curvature and spacing of the two marks on the sphere and in the Image Editor. The reviewed footage establishes the second line's viewport gesture. The first line's originating editor and full drag are unresolved.

Original frame at 215.000 s.

Both completed marks are visible. The newer left mark angles outward in the flat image.

The same strokes can look different in the flat image because the mapping distributes the curved surface unevenly. This pair shows differences in shape and spacing without measuring texel density or stroke width.

Expected result: Two nearly vertical marks on the sphere can spread apart or change direction toward the island rim in the flat view.

If a new mark appears in only one editor, verify that both views use the same paint image. Choose a higher-contrast mark if the image hides it.

## 15. Add a longitudinal cut before another unwrap (03:41–03:50)

1. Return to Edit Mode and edge selection. Keep the equatorial seam and select a longitudinal edge path from the upper pole across the middle toward the lower pole.
2. To try the narrated workflow, choose Mark Seam from Ctrl+E for the additional path, then press A, U, and choose Unwrap. Switch the flat pane from Paint to the UV Editor to inspect the new layout.

Original frame at 230.000 s.

The longitudinal path is highlighted across the red equatorial seam. The flat pane still shows the painted marks and its existing overlay.

New seams change the boundaries available to the next unwrap. The paint marks are in the image, so their position on the mesh depends on the resulting UV coordinates. The additional seam's commitment and the second layout are unresolved in the video views.

Expected result: In your test, the new cuts show as seams after deselection, and the UV Editor lets you compare the new island boundaries with the two-island layout.

If the new boundary is unclear, switch the flat pane to the UV Editor and confirm that the intended edge path was marked before unwrapping the full mesh.

## 16. Move the cube's UV cross outside the base image tile (03:50–04:05)

1. Use the square image in the cube's UV Editor as the base 0–1 tile. Recommendation for practice. Set the substitute Image Texture extension to Repeat.
2. Select the UV cross and use G to move it left beyond the tile. Watch the top and side faces as recognizable image regions shift.
3. Return the cross over the image and compare the transitions where the cube faces meet.

Original frame at 237.500 s.

During the move, the cross is left of the base image and the cube still displays the texture.

With Repeat, UV coordinates beyond the base tile wrap back into the image. The cube's visible response is consistent with Repeat. Its extension control and the method used to restore the later UV position are unresolved.

Expected result: The texture stays visible beyond the tile, and image features shift across the faces during the move.

If your substitute texture disappears beyond the tile, check Repeat on the Image Texture that feeds the material.

## 17. Expose an ordinary photo's repeat boundaries on one face (04:05–04:12)

1. Keep the UV Editor and textured plane visible together. For practice, use a non-seamless square photo and set its Image Texture extension to Repeat.
2. Select the UV rectangle and press G in the UV Editor. Move it across the left and bottom edges of the image tile.
3. If you want the photo to appear once, return the rectangle to the intended area of the image.

Original frame at 250.000 s.

The UV rectangle crosses two edges of the tile, and four image portions meet inside the plane's single face.

A repeat boundary can be visible within a face when opposite edges of the image differ. Inspecting a single quad makes the image join easy to distinguish from a mesh edge.

Expected result: The photo and lettering jump across an internal horizontal and vertical boundary.

If only one join appears, move the rectangle across image boundaries on both axes.

## 18. Test the same repeat with seamless grass (04:13–04:21)

1. Use a plane with a seamless grass image and Repeat enabled. Translate the rectangular UV selection across two edges of the tile.
2. Move across the opposite pair of edges and compare the plane with the ordinary photo test. Look for a straight join and for changes in grass pattern at the boundary.

Original frame at 260.000 s.

The grass UV rectangle crosses the right and bottom edges, and the viewed grass surface appears continuous.

A seamless image can repeat beyond the base tile with a less visible join. The demonstration starts with Bake already present. How it was created is unresolved.

Expected result: The grass reads as a continuous surface at the sampled joins that were conspicuous with the ordinary photo.

If a straight join appears, check whether the substitute image tiles on both axes at the scale you are using.

## 19. Use the van atlas as the classic unwrap reference (04:22–04:27)

1. Revisit the packed van atlas. Locate the round, strip-shaped, and larger polygonal islands within the image area.
2. Use this arrangement as the reference for the later tractor comparison. Look at how those separately placed regions differ from a UV overlay that follows one projected silhouette.

Original frame at 265.000 s.

Plane.018 is active in Edit Mode beside the packed dif_optimised.jpeg atlas.

The shot illustrates an existing classic unwrap. Its seam-marking sequence, padding, and packing options are unresolved.

Expected result: You can identify several distinct regions of the atlas before comparing them with the tractor's projection.

If you are using a substitute model, choose one that already has clearly separated islands over a texture atlas.

## 20. Load a source image into a prepared tiling generator (04:28–04:43)

1. If you have a prepared generator, locate its source Image Texture in the Shader Editor and use the folder button to load your surface photo. Grass and stone are suggested in the lesson.
2. Compare the source image in the lower-left editor with the pattern on the plane in Camera Orthographic. The demonstrated grass image is already loaded.

Original frame at 279.000 s.

The source Image Texture holds the grass photo, and the plane previews the prepared material.

The operation replaces the source of an existing material. The visible graph exposes its image and shading settings. The upstream Vector network, full output node label, and instructor modifications are unresolved.

Expected result: The lower-left editor shows your source photo and the plane shows the generated surface pattern.

If you lack the prepared generator, use the shown preview for this comparison. For independent practice, use an already prepared generator with a known image input and scale control.

## 21. Adjust the grass pattern size and choose render dimensions (04:44–04:51)

1. Adjust the field in the node labeled Value while watching the plane. Compare the apparent grass blade size before and after the change. Choose the setting for your source image by eye.
2. Set Resolution X and Resolution Y in Output Properties under Format. Choose both dimensions for the intended output, then render as described in the lesson.
3. Recommendation. Repeat your rendered tile across both axes and inspect the joins at the intended viewing scale.

Original frame at 290.000 s.

Value is 1.590, the grass looks coarser, and Format still shows 1024 × 1024 px at 100%.

In this prepared scene, the lower visible Value coincides with larger grass features on a similarly framed plane. The destination of the Value socket and the finished render are unresolved.

Expected result: You can see the change in feature size on the preview. For your own render, check both pixel dimensions and the repeat on both axes.

If the preview looks unchanged, keep the plane framing fixed while comparing two more distinct values. Check both resolution fields before rendering.

## 22. Compare the online examples of softened tile joins (04:52–04:57)

1. Compare the left and right stone and grass samples on the Make seamless texture online page shown in the lesson. Look for the straight repeat boundary and how prominent it is in the processed sample.

Original frame at 295.000 s.

The page shows paired stone and grass examples and a method selector.

The online examples offer a separate way to inspect a processed repeat. They supply no texture to the subsequent tractor demonstration. A user upload, processing run, and export are unresolved.

Expected result: You can identify the stronger joins in the left-hand samples and the softened joins in the processed examples.

Judge each pair at the same zoom so image size does not mask the join.

## 23. Find the limits of the tractor's existing projection (04:58–05:22)

1. Keep traktor_proj.png visible beside the tractor. Compare the view that matches the reference with an off-angle User Perspective view.
2. Inspect the wheel and body for light and dark features stretched across surfaces that turn away from the projection camera.

Original frame at 320.000 s.

The reference image stays fixed while the off-angle tractor view reveals elongated markings.

One view can project visible features onto the mesh. Surfaces that turn away from that view can show strong stretching as you orbit.

Expected result: The reference reads most coherently from its matching angle. The off-angle view exposes elongated wheel and body details.

If the stretch is hard to see, orbit farther and track one distinctive stripe or edge against the fixed reference.

## 24. Frame the projection camera and select the target faces (05:23–05:33)

1. Use a fixed perspective camera and enter Camera View. If practicing with a substitute, match the camera framing to the reference before projecting.
2. Select the target mesh objects and enter Edit Mode. Select all polygons on the intended targets while keeping the camera view active.

Original frame at 330.000 s.

Target geometry is selected in Edit Mode from the camera, with the UV wireframe over the reference image.

The next operation uses the current viewport direction. Matching the reference before projecting gives the mesh silhouette and image the best chance to line up.

Expected result: The viewport stays in Camera View and the intended faces are highlighted with corresponding UVs visible.

If the viewport has left Camera View, restore it before using the UV command. Recheck the target object and face selection.

## 25. Project the selected tractor faces from Camera View (05:34–05:41)

1. With the pointer in the 3D Viewport in Edit Mode and Camera View, press U and choose Project from View. The menu also lists Project from View (Bounds) separately.
2. Inspect the UV overlay over the image and check the material from the projection camera before orbiting.

Original frame at 335.000 s.

Project from View is highlighted in the UV Mapping menu while Camera Perspective (Local) is active.

The projected UVs use the selected faces as seen from one view. Faces that overlap in that view can sample the same part of the image. The operator settings and any subsequent UV alignment edits are unresolved.

Expected result: The wireframe follows the tractor silhouette in the reference and the textured model reads coherently from the projection direction.

If the overlay is misaligned, confirm the active camera framing and reference image, then compare the main silhouette features before checking small parts.

## 26. Isolate wheels that may need their own mapping (05:42–05:55)

1. Inspect the large rear wheel from the side, then include the small front wheel and look at both from an oblique angle. Compare the highlighted mesh regions and their UVs.
2. Recommendation for a substitute asset. Try a separate unwrap or texture treatment for parts that stretch. If a whole-wheel unwrap still distorts, compare a separate sidewall and tread treatment.

Original frame at 355.000 s.

The front and rear wheel regions are both highlighted, with wheels.001 visible and traktor_proj.png still in the shader.

The instructor suggests separate unwraps or images for difficult parts. The footage shows selected wheel regions and material names. Specific seams, material assignment clicks, a new image, and a completed independent wheel unwrap remain unresolved.

Expected result: You can identify which wheel faces need separate treatment and compare those faces from the angles your own asset needs.

If the selection includes adjacent body panels, inspect the wheel from the side and check its highlighted UVs before making changes.

## 27. Check the camera match and the remaining off-angle stretch (05:56–06:08)

1. Compare the grille, hood, wheels, and cab to the reference from the fixed camera. Then orbit into User Perspective to inspect the same features from an off-angle view.
2. Return to the camera to confirm the final match. Use the off-angle inspection to decide which parts need a separate unwrap or paint correction on your own asset.

Original frame at 360.000 s.

The selected tractor is back in Camera Perspective (Local) beside the fixed reference.

The final frame verifies the camera-facing match, and the off-angle frames expose where that match breaks down. The narration points to a separate hand-painting lesson for corrections.

Expected result: The cab uprights, hood, and rear wheel align closely from the camera. Off-angle views reveal which details remain displaced or stretched.

If the camera view matches but an off-angle view looks stretched, isolate that part and compare its mapping independently before changing the whole projection.

## Finishing the lesson

Check the sphere's two linked UV islands independently, compare the line marks on the sphere and the image, and move both plane textures across a tile boundary. For the tractor, check the camera view and an off-angle view before deciding where to unwrap or paint individual parts. Save a working copy of the .blend and save any painted image separately if it is an external file. Source: B471 English original, lesson 18. The tiling-generator segment credits Manuel Casasola Merkle in Entagma's Blender Tutorial: Better Tiling Textures.

Source: B471 English original, lesson 18 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
