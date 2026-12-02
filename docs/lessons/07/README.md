# Blender Viewport and Mesh Editing Shortcuts

B471 English original · `7.mp4` · 329.19 s · [Extraction receipt](run.json)

Practice Blender shortcuts in context. Start by navigating and editing simple meshes, then use the same viewport to organize objects, share data, and shape a surface. Work through the examples in order, using separate practice copies where the recording switches setups.

Original frame at 329.090 s.

The closing Object Mode viewport shows two stepped, photo-textured blocks and a wide, rounded textured form with a raised point. The left block, Cube.002, is active. Your practice file can use plain meshes and separate examples for the topology and object operations. The lesson leaves some intermediate shaping and the full material setup unspecified.

## You will need

The opening frame shows Blender 3.6.4. Blender 4.1 and 5.1.2 were not tested. The viewport shortcuts depend on the active editor, mode, and keymap. Verify Tab, double A, and I in your installation. Where the recording cuts away before a command is confirmed, use the described visual check on your own mesh.

**Starting scene.** Start from Blender's default scene. Keep the mesh cube, remove the camera and light from your practice scene, and duplicate the cube twice so all three meshes can be selected independently. Use plain cubes for shortcut practice. Keep a fresh cube for bevel and inset exercises, a cube with a recessed corner for the miter example, and a separate cube and UV sphere for data linking and Proportional Editing. These are practice setups you can create in Blender. Matching the recorded appearance and workspace requires the unavailable demonstration project hom_blender.blend and its image, steamuserimages-a.akamaihd.jpg. The original cube dimensions, spacing, and complete material wiring are unspecified. An optional image of your choice can help you compare materials and UV layouts.

No learner files supplied.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Loop Cut preview | Number of Cuts 4, Smooth 0.00 at 01:10. |
| Uneven Edge Slide preview | Factor 0.2511, Even OFF, Clamp ON at 01:24.500. Toggle Even and choose the final placement on your mesh. |
| Extrusion preview | 1.87 m along the normal at 01:29. The committed distance is unspecified. |
| Top-perimeter bevel previews | Width 0.117 m with 1 segment, then Width 0.239 m with 2 segments. Profile 0.500 in both previews. |
| Recessed-corner Bevel panel | Width Type Offset, Width 0.105 m, Segments 4, Shape 0.500. Outer Miter still reads Sharp with Arc available in the menu. |
| Inset Faces preview on Cube.001 | Thickness 0.1375 m, Depth 0 m (OFF), Outset OFF, Boundary ON, Individual OFF at 02:01. The earlier inset rings on Cube.002 have unspecified thicknesses. |
| Purple setup Subdivision panel | Catmull-Clark, Levels Viewport 0, Render 2, Optimal Display checked at 04:45. |
| Proportional Size (Smooth) previews | 4.177 m on Sphere at 05:05 and 7.4 m on Cube.003 at 05:10. Choose a radius to suit the mesh you are editing. |

## 1. Set up three independently selectable cubes (00:00–00:27)

1. In Object Mode, start with a mesh cube and make two copies for practice. Space them so you can click each one separately.
2. Select the middle cube and find the orange outline that marks it as active in the opening view.

Original frame at 25.000 s.

Three spaced textured cubes in the opening viewport, with Cube.001 active in the middle.

The cubes and their image material already exist when the viewport first appears in the reviewed footage. Plain cubes are sufficient for the selection and navigation exercises.

**Check.** You can select any one cube without overlapping either of the other silhouettes.

If a copy overlaps the original, select it and use G to give it a visible gap before continuing.

## 2. Isolate the left cube with Local View (00:28–00:37)

1. Select the left cube. With the pointer over the 3D Viewport, press Numpad Slash.
2. Inspect the isolated cube, then press Numpad Slash again to restore the shared view.

Original frame at 35.000 s.

The isolated Cube.002 fills the viewport, whose label includes User Perspective (Local).

Local View temporarily limits what this viewport displays, so you can inspect a selected object in isolation and then return to the group.

**Check.** Only the selected cube is visible in Local View. The other cubes reappear when you leave it.

If the shortcut does not respond, move the pointer into the 3D Viewport and use its View menu to find Local View.

## 3. Switch between object and mesh editing with Tab (00:38–00:41)

1. Back in the shared viewport, select the right-hand mesh and tap Tab. Check the mode displayed in the viewport header.
2. Tap Tab again to compare working on the whole object in Object Mode with selecting mesh elements in Edit Mode.

Original frame at 40.000 s.

The shared viewport is back, with Edit Mode in the header and Object Mode highlighted in the mode dropdown.

Object Mode treats the cube as one object. Edit Mode exposes its vertices, edges, and faces.

**Check.** The header changes mode, and the mesh selection controls appear in Edit Mode.

If Tab opens another control in your keymap, choose Object Mode or Edit Mode directly from the header dropdown.

## 4. Choose a mode from the pie and locate the Tab options (00:42–01:01)

1. Use Ctrl+Tab over the active mesh to open the mode pie described in the lesson. Choose Edit Mode for the upcoming mesh exercises.
2. To try the optional Tab gesture, go to Edit > Preferences > Keymap and locate Tab for Pie Menu and Pie Menu on Drag in the 3D View section. Test a tap and a drag in your own viewport before relying on the gesture.

Original frame at 60.000 s.

The Keymap preferences show Tab for Pie Menu and Pie Menu on Drag checked.

The earlier shot records Ctrl+Tab with the pie already closed. The preferences shot establishes which options are checked. The resulting tap and drag behavior is a practice check.

**Check.** You can locate both checkboxes and return to Edit Mode on the active cube.

If the Tab gesture conflicts with your usual keymap, use the viewport mode dropdown to continue.

## 5. Preview four parallel loop cuts (01:02–01:12)

1. In Edit Mode, hover a cube edge and press Ctrl+R for Loop Cut. Move to a different edge if the preview runs in the wrong direction.
2. Scroll while the yellow preview is active until Number of Cuts reads 4. For practice, accept the cuts and choose a slide position.

Original frame at 70.000 s.

Four yellow loop cuts previewed on Cube.003 before placement.

The scroll wheel changes the number of parallel cuts while the preview is active. The pictured reading describes the preview. The next shot uses an already edited mesh with an uneven side profile.

**Check.** Four parallel lines wrap through the strip of faces and Smooth reads 0.00 in the matching preview.

If the preview stops where you expect it to continue, start with an uninterrupted strip of quad faces on a practice cube.

## 6. Compare Even and ordinary Edge Slide on an uneven mesh (01:13–01:25)

1. For practice, use a copy of the divided cube and move part of its cage to create uneven spacing while keeping a strip of quads.
2. Invoke Ctrl+R and left-click to accept the cut preview and enter Edge Slide. Press E during the active slide to toggle Even. Check the distance from the adjacent edge as you move the loop, then confirm a position that suits the mesh.

Original frame at 84.500 s.

Edge Slide is active on an irregular textured mesh, with Even OFF in the pictured state.

The video caption mentions Ctrl+R, right mouse button, then E. The pictured slide is active with Even OFF. The full click sequence, reference edge, and confirmed position remain unresolved, so use the practice sequence to compare the two slide modes.

**Check.** The Even indicator changes to ON when toggled during Edge Slide, and the loop follows an even offset from the chosen neighboring edge.

If right-clicking has centered the cut and closed the slide, start Edge Slide again on the selected loop before pressing E.

## 7. Extrude a narrow top face into a raised wall (01:26–01:31)

1. Press 3 in Edit Mode for face selection and select a narrow rectangular top face on the divided cube.
2. Press E, move the face along its normal, and confirm. Use the pictured distance as a reference and choose a height that suits your practice cube.
3. Orbit to inspect the cap and the side faces that connect it to the original top.

Original frame at 90.000 s.

A narrow wall remains raised after the confirmation click.

The narrow face comes from the divided top. Extrusion forms a raised cap and makes side walls, leaving the broad front available for the next cut.

**Check.** The cap remains parallel to the original top and connects to it along the new side faces.

If a broad part of the top rises, undo and check that only the narrow strip is selected.

## 8. Trace a Knife cut across the front faces (01:32–01:36)

1. Keep the divided cube in Edit Mode and frame its broad front. Press K and click points to trace an angular outline that crosses the existing front edges.
2. Use the Knife control shown for closing the path, then press Enter to confirm. On a plain cube, choose a simple outline that crosses at least one existing edge.

Original frame at 95.000 s.

The active Knife preview outlines the image subject across several front faces.

The Knife adds edges along a custom path. At 01:35 the Knife is still active under the incoming Bevel title. The later dark edges are consistent with a confirmed cut, and the confirmation keystroke is outside the pictured evidence.

**Check.** The preview points disappear and the angular cut remains as mesh edges across the front, below the raised wall.

If the drawing is still a colored preview, check the Knife status prompts and confirm it before switching tools.

## 9. Bevel the top perimeter and increase Segments (01:36–01:46)

1. Switch to a separate cube in Edit Mode. Select its top face and press Ctrl+B to bevel the boundary edges.
2. Move the pointer to control the width. Scroll from one segment to two and inspect how the added segment divides the bevel band. Choose a width that fits your cube before confirming.

Original frame at 101.000 s.

The top-perimeter bevel preview on Cube.001 has two segments and an offset width of 0.239 m.

Width controls the size of the perimeter band and Segments controls its divisions. Both recorded widths belong to active previews.

**Check.** A band replaces the sharp top perimeter, and a second segment adds a visible division across the band.

If the bevel extends onto unintended edges, cancel and select the top perimeter again. Reduce the width if the band crowds nearby geometry.

## 10. Compare Sharp and Arc where bevel strips meet (01:47–01:57)

1. Use a separate mesh with a recessed corner. For practice, inset a face on a fresh cube and extrude the inner face inward to make a recess. In edge selection, choose a connected chain around a corner of the recess.
2. Bevel the chain with Ctrl+B and inspect the junction. Use four segments for a comparison with the pictured sample, adjusting Width to fit your mesh.
3. After confirming the bevel, open its operator settings and choose Arc from Outer Miter. Compare the corner with the earlier Sharp state.

Original frame at 116.000 s.

The Outer Miter menu lists Sharp, Patch, and Arc, with Sharp still displayed in the field.

The gray example already has recessed geometry when it appears. The operator panel shows how to find Arc. Treat the change at the junction as something to inspect on your own mesh, since the recorded menu is still open.

**Check.** The Bevel panel reads Outer Miter Arc after your choice, and the meeting of the bevel strips can be compared with Sharp.

If changing Outer Miter produces little visible difference, verify that the beveled edge chain meets at a corner and inspect the junction close up.

## 11. Create nested borders with Inset Faces (01:58–02:02)

1. On a cube in Edit Mode, select its top face and press I for Inset Faces. Adjust Thickness and confirm to create a smaller inner face with a border.
2. Repeat on the new inner face to build the nested borders seen on Cube.002. For a separate comparison with Cube.001, inspect a live inset with Thickness 0.1375 m and Depth 0 m. Use a thickness that leaves a visible inner face on your own cube.

Original frame at 121.000 s.

A live Inset Faces operation on an inner top quad, with a corresponding quad visible over the image.

The repeated borders are shown on Cube.002. The readable modal values belong to the later inset on Cube.001. The partially visible material is already in place and its full node path is unresolved.

**Check.** An inner face and at least one border are visible. With zero Depth, the inner face remains coplanar with the surrounding top.

If the inner face sinks or rises, return Depth to 0 m. If the border crosses itself, use a smaller Thickness.

## 12. Add a cube and find UV Sphere in the Mesh menu (02:03–02:11)

1. Enter Object Mode, hover the 3D Viewport, and press Shift+A. Choose Mesh > Cube and use G to move the new object away from the others.
2. Open Add > Mesh again and choose UV Sphere for the later object and deformation exercises.

Original frame at 130.000 s.

The Add > Mesh submenu is open with UV Sphere highlighted.

Adding a primitive in Object Mode creates a separate object. The lesson shows a new cube in a move and later shows an active Sphere. The sphere creation click and placement are unavailable in the reviewed frames.

**Check.** A new cube and UV sphere can each be selected independently in the viewport and found in the Outliner.

If the new geometry becomes part of an existing mesh, switch to Object Mode before adding the primitive again.

## 13. Add Y Global to Quick Favorites and find it with Q (02:12–02:31)

1. With an object active in Object Mode, open Object > Mirror and right-click Y Global. Choose Add to Quick Favorites.
2. Press Q over the 3D Viewport and look for Y Global. Leave the command unexecuted if you only want to check the shortcut.

Original frame at 150.000 s.

The Y Global context menu highlights Add to Quick Favorites.

Quick Favorites gives you access to a command without reopening its nested menu. The recording also visits Set Origin and later shows origin commands in Q. Those entries can be useful in the upcoming origin exercise.

**Check.** The Object Mode Quick Favorites popup contains Y Global.

If the command is missing, check that the context menu was opened on Y Global itself and that you opened Q in Object Mode in the 3D Viewport.

## 14. Duplicate one cube into a row of three (02:32–02:35)

1. Switch to a simple Object Mode setup with one cube. Press Shift+D and place the duplicate beside the original.
2. Repeat once. Confirm each placement and leave gaps wide enough to select the three cubes separately.

Original frame at 155.000 s.

Three cubes are visible while the left copy is still being placed.

The lesson cuts back to one selected textured cube before duplicating it twice. The live translation in the screenshot describes a single drag. Choose spacing for your view.

**Check.** The original and two duplicates are visible with distinct silhouettes and separate selections.

If a copy is still moving, confirm its placement before invoking Shift+D again.

## 15. Compare all-object and single-object selections (02:36–02:56)

1. Press A over the 3D Viewport and check the three selection outlines. Press G to preview moving the group, then Esc to restore its placement.
2. Try the rapid double press of A described in the lesson and check whether the outlines clear. If your keymap handles it differently, use Select > None.
3. Select only the middle cube, preview another G move, and cancel with Esc. Clear the selection before choosing the pair for Join.

Original frame at 160.000 s.

All three cubes have selection outlines, with the middle Cube.001 active.

A temporary move makes an unintended selection easy to detect. The recording shows all three outlined and later shows the middle cube moving alone. The cleared instant after double A is outside the reviewed frames.

**Check.** All three objects follow the group test, only the middle cube follows the single-object test, and no selection outlines remain after clearing the selection.

If more than the intended object moves, cancel the transform, clear the selection, and select the intended object again.

## 16. Join two meshes and verify that they move together (02:56–03:05)

1. In Object Mode, select the left and middle cubes for practice. Make the intended surviving object active by selecting it last, leaving the right cube outside the selection.
2. Press Ctrl+J. Start a G move to verify that the two pieces travel together and the third cube stays put, then press Esc.

Original frame at 180.000 s.

The left and middle forms move together after Join while the right form remains stationary.

Join puts separate meshes into one object. Since the practice cubes are spaced apart, each cube remains a disconnected island within the joined mesh.

**Check.** The joined pieces move as one Object Mode selection and retain their relative spacing. The third cube remains separately selectable.

If the reference cube moves with the pair, cancel the test move and check which objects were included in Join before proceeding.

## 17. Select and deselect a connected mesh island (03:06–03:20)

1. Enter Edit Mode on the joined object and clear the mesh-element selection. Hover the middle island and press L to select its connected geometry.
2. Use G to test that only the island moves and Esc to cancel. Hover the same island and try Shift+L to deselect its connected geometry, as described in the narration.

Original frame at 195.000 s.

The middle mesh island is selected and displaced in Edit Mode while the other forms remain in place.

The joined object has disconnected islands. Hover selection lets you pick one connected island within that mesh. The pictured movement follows L. Check the subsequent Shift+L behavior in practice.

**Check.** The hovered island selects as a whole, moves independently during the test, and deselects as a unit when Shift+L works in the active keymap.

If L selects more geometry than expected, check for connecting edges and clear any previous selection before hovering the island again.

## 18. Separate the selected island into its own object (03:20–03:30)

1. With the joined object still in Edit Mode, hover the middle island and reselect it with L if needed. Press P and choose Selection from Separate.
2. Return to Object Mode, select the newly separated piece, and use a temporary G move to verify independence. Cancel with Esc.

Original frame at 205.000 s.

The middle form has an orange outline while edit wires remain visible on the flanking forms.

Separate by Selection makes a new object from the elements you selected. The pictured outlines are consistent with separation. The Object Mode move gives you a direct check in your own scene.

**Check.** You can select and move the middle cube as its own object while the other forms stay in place.

If the wrong piece separates, undo, clear the mesh-element selection, and verify that L selects only the intended island before pressing P.

## 19. Inspect and recenter the separated object's origin (03:31–03:50)

1. Select the separated cube in Object Mode. Inspect the origin with Viewport Overlays and preview a rotation with R, then cancel with Esc.
2. Choose Object > Set Origin > Origin to Geometry. If you already added the command to Quick Favorites, you can choose it with Q. Preview a second rotation with a pivot setting that uses the selected object's origin.

Original frame at 230.500 s.

Origin to Geometry is highlighted in Quick Favorites during the transition to the next topic.

A separated object's inherited origin can be offset from its mesh. Origin to Geometry centers the origin on the geometry. Origin to 3D Cursor places the origin at the cursor, and Geometry to Origin moves the mesh to the existing origin. The recording shows the menu choice highlighted and leaves the committed origin coordinates unspecified.

**Check.** The separated cube stays in place when its origin is recentered and rotates around its own geometry during the second test.

If the cube still appears to orbit a distant point, check the pivot setting and confirm that you chose Origin to Geometry. Cancel each test rotation before proceeding.

## 20. Insert a practice keyframe and try Box Select (03:50–03:54)

1. With a cube active, press I over the 3D Viewport. If Insert Keyframe Menu opens, choose Location for the pictured example. If I keys directly in your setup, inspect the resulting channels. Check the Timeline to confirm that something was keyed at the intended frame.
2. With the popup closed, press B, drag a box around the practice objects you want, and check the selected outlines.

Original frame at 233.000 s.

Insert Keyframe Menu is open with Location highlighted as the lesson introduces the selection box.

Key insertion records a property at a frame. Box Select chooses eligible items inside a drag rectangle. The recording shows the open keyframe menu and the caption introducing B. Check the keyframe marker and the completed box selection yourself.

**Check.** The intended channel has a key at the current frame, and the completed box leaves the intended objects selected.

If the popup remains open, close it before pressing B. If you need only Location, check the keyed channels before continuing.

## 21. Hide and reveal objects and mesh faces (03:54–04:14)

1. In Object Mode, select a cube and press H to hide it, then Alt+H to reveal it. Select the cube you want to keep visible and press Shift+H to hide the unselected objects.
2. Reveal the objects, enter Edit Mode on one cube, and press 3 for face selection. Repeat H, Alt+H, and Shift+H on a set of faces, then reveal the faces before leaving Edit Mode.

Original frame at 253.500 s.

Hidden faces expose the inside of the left cube in Edit Mode.

These shortcuts apply to objects in Object Mode and to mesh elements in Edit Mode. Shift+H leaves the selected items visible. The lesson later cuts to a different scene for data linking.

**Check.** The chosen objects or faces disappear with H, return with Alt+H, and remain visible when Shift+H hides the unselected items.

If Alt+H restores a face while a whole object remains hidden, return to Object Mode and reveal objects there as well.

## 22. Compare linking a material with linking a mesh (04:14–04:30)

1. Set up a receiving cube, a UV sphere, and a separate mesh with a distinct source material. In Object Mode, select the receiver first and Shift-select the material source last so it is active. Press Ctrl+L and choose Link Materials.
2. Check the receiver's material slot and shape. If you used an image, compare its appearance on the receiver and the source using their existing UV layouts.
3. Clear the object selection. Select the receiving cube first and the sphere last, open Ctrl+L again, and choose Link Object Data. Compare the mesh datablocks and the objects' placements.

Original frame at 270.000 s.

The left object is still named Cube but appears spherical beside the larger Sphere and the textured Cube.002.

The recorded receiver first stays box-shaped and displays the source photo, then appears spherical at its own location. These changes are consistent with material linking followed by mesh-data linking. The frames leave the exact menu selections, the active source at execution, and any intermediate UV edits unresolved. The receiver-first order is a practice recommendation for making the intended source active.

**Check.** The first operation gives the receiver the source material while retaining its cube shape. The second gives it spherical geometry at its own location, with both objects sharing the same mesh datablock.

If the source changes unexpectedly, undo and check which object is active before opening Ctrl+L. If the photo crops differently on the receiver, compare its UV layout with the source mesh's UV layout.

## 23. Move the selected object to a collection (04:30–04:37)

1. Select the intended mesh in Object Mode and press M. Choose an existing destination or create a collection and confirm its name.
2. Use 123 if you want to match the dark-view example. Verify the object's collection membership in the Outliner.

Original frame at 275.000 s.

A status message confirms that Cube.001 moved to 123.

The dark project returns with already stepped geometry. You can practice moving a plain cube because collection membership is independent of its shape. Collection 2 is the proposed name shown earlier in the dark dialog and is also used later in the separate purple setup.

**Check.** The selected mesh is listed under the chosen collection and stays in the same place in the viewport.

If the wrong object moved, undo, check the active object's name, and repeat the collection move with that object selected.

## 24. Compare viewport levels on a Subdivision Surface modifier (04:37–04:53)

1. Use a separate cube in Object Mode. Press Ctrl+1, Ctrl+2, and Ctrl+3 in turn and compare its rounded silhouette at each level.
2. Open the Subdivision modifier panel and compare the smoothed result with Levels Viewport set to 0. For the later cage-editing exercise, restore a positive level so the smoothed surface is visible.

Original frame at 285.000 s.

The purple example shows the base cube at Levels Viewport 0, with Render 2 in the Subdivision panel.

The viewport level controls the displayed subdivision. Render is a separate field. The later dark view shows a smoothed form and its coarser mesh cage, with its modifier values outside the view.

**Check.** Positive Catmull-Clark viewport levels round the cube. Level 0 shows the base shape while the modifier remains in the stack.

If the shape stays unchanged, check that the cube is active, that its modifier is enabled for viewport display, and that you changed Levels Viewport.

## 25. Shape a tip and a broader form with Proportional Editing (04:53–05:13)

1. On a UV sphere, enter vertex Edit Mode and select a vertex. Press O to enable Proportional Editing, then begin a G move. Scroll the mouse wheel during the move to change the influence radius.
2. Use Smooth falloff and compare a radius that pulls a small tip with one that makes a broader deformation. Repeat on the subdivided cube while watching its base cage and smoothed surface.
3. Choose the vertex, move direction, and radius for your own mesh, and confirm once the neighboring vertices follow the intended contour.

Original frame at 310.000 s.

Cube.003 in an active proportional move, with its coarse cage, broad textured surface, and influence circle visible.

A proportional move affects nearby vertices by decreasing amounts under Smooth falloff. The sphere and the subdivided cube are separate examples. Their recorded radii describe active drags. The final vertex identity, committed radius, and any edits leading to the closing pointed form are unspecified.

**Check.** A nearby band of vertices follows the selected vertex during the move. Adjusting the influence radius changes how broad the deformation becomes.

If the entire mesh moves almost evenly, reduce the radius. If the contour changes only at the selected vertex, increase the radius and verify that Proportional Editing is enabled.

## 26. Maximize an editor, restore the workspace, and inspect the result (05:13–05:29)

1. Open a workspace with more than one editor, such as Shading. Hover over the Properties editor and press Ctrl+Spacebar to maximize it. Press Ctrl+Spacebar again there to restore the layout.
2. Repeat over the 3D Viewport for a larger look at the final shapes. Return to Object Mode after finishing any practice deformation and inspect the silhouettes.

Original frame at 325.000 s.

The restored Shading workspace shows the three forms, image displays, Shader Editor, Outliner, and Properties together.

The shortcut acts on the area under the pointer. Render settings and the partially visible Material.004 graph are existing context in the recording. The visible UV-to-Vector link establishes one connection. The rest of the material graph and its edits are unresolved.

**Check.** The Properties area maximizes and returns to its previous place. The same shortcut over the viewport expands the three-dimensional view for inspection.

If another editor expands, restore it with Ctrl+Spacebar and move the pointer over the intended area before repeating the shortcut.

## Finishing the lesson

Save a working copy of your practice scene. Check that you can isolate and restore a view, edit and identify mesh islands, separate an island into a selectable object, and distinguish shared materials from shared mesh data. Keep the modifier and deformation examples available for comparison. The source is the B471 English original, lesson 7, running 05:29.190. No source URL was supplied.

Source: B471 English original, lesson 7 (local original)

## Source check and lesson connections

At 01:03 the overlay identifies Ctrl+R as Loop Cut. At 01:35 the bevel title card says B. Blender 5.2’s shipped default keymap binds mesh edge bevel to Ctrl+B and box selection to B. At 01:50–01:54 a close-up shows the geometry around an inside corner. At 02:05 the shortcut graphic says Shift+A for Add, although the caption says Shift R. At 03:10, L selects a connected piece of mesh beneath the pointer in Edit Mode. Use a practice mesh to compare the topology before and after these operations.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
