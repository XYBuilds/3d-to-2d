# Lesson 12 · Shape and cut a polygon mesh

Practice Blender’s object and mesh controls, shape connected geometry with the core Edit Mode tools, and compare direct edits with live Boolean and Mirror modifiers. The lesson uses several independent examples, starting with the default cube and ending with a hard-surface modifier-stack walkthrough.

**Source and task lookup.** In B471 English original `12.mp4`, start at 02:15 for face extrusion, 02:46 for loop cuts, 03:39 for dissolving edges, and 03:57 for beveling the top edge. At 04:06 the expanded Bevel panel shows `Width` 0.189 m, `Segments` 4 and `Shape` 0.500. Try the bevel on a different sized edge and compare the silhouette. A second candidate is a capped planar cut, shown at 06:07–06:32.

**Handoff.** At 04:50, `Village_road.blend` shows the pale cab structure alongside the painted tractor. Lesson 13 opens in the same named project and shows how the instructor shapes this vehicle. The remaining examples in lesson 12 are independent exercises. [Vehicle demonstration](../13/README.md) · [Candidate methods](../modeling-and-layered-shots.md)

Original frame at 497.020 s.

At 08:17.020, Cube is active in Object Mode. The gray block has two rounded arms around an open-front rectangular recess, a visible lower surface inside the recess, and a second notch toward the far end. Wire outlines overlap the part. The visible modifier order is Boolean, Boolean.001, then Hops_Mirror. Both Boolean panels are collapsed, leaving their operations and operands unresolved.

## You will need

The source frames show Blender 3.5.1, 3.6.4, 4.5.3 LTS, and 3.3.6 Release Candidate. Check the active keymap and add-on availability in your installation. Use the named commands when shortcut bindings differ.

Starting scene: Open Blender’s default startup scene with Cube selected. You will need Blender and a blank working file. To match the original demonstrations closely, obtain working copies of color_boxes.blend, hom_blender.blend and its hamster texture, and Village_road.blend with the tractor, housing, and sphere. For practice, use a raised block with a narrow top quad strip for extrusion, a divided quad cube for loop cuts and bevels, a mesh with an open rectangular boundary for F2, and a fresh cube for the perimeter exercise. Use two separate overlapping cubes for Boolean practice, an intact cube for Bisect, and a closed mesh plus a low-resolution sphere for normals and shading. A housing with a recessed front lip works for the rim exercises. The demonstrated add-on workflows require F2, Bool Tool, BoxCutter, or Hard Ops as indicated. Matching the final hard-surface example requires its developed scene or a user-provided equivalent. The final part is a reference for reading the visible result and modifier stack.



## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Solid viewport shading | Lighting MatCap, Object Color Material, Cavity enabled with Type Both. World Space Ridge 1.000 and Valley 1.272. Screen Space Ridge and Valley 1.000. The gray MatCap preset name is unreadable. |
| Crossbar extrusion | The second side shows a live normal distance of 1.276 m. The first side and the upright distances are unspecified. |
| Raised cap transforms | The Move preview shows X 0.1435 m, Y 0.6094 m, Z −0.3674 m, and distance 0.7259 m. The Scale preview shows 0.9151 on all axes. The rotation and confirmed transforms are unresolved. |
| Loop Cut and Slide | The preview shows Number of Cuts 2 and Smooth 0.00. The operator panel later shows Number of Cuts 4, then 6, with Smoothness 0.210 and Factor 0.000. The falloff option is unreadable. |
| Dissolve Edges | Dissolve Vertices enabled and Face Split disabled. |
| Practice cube Bevel | Width Type Offset, Segments 4 in both samples. Superellipse shows Width 0.189 m and Shape 0.500. Custom shows Width 0.299 m and Miter Shape 0.500. Default is highlighted in the open Preset menu. |
| Inset Faces preview | Thickness 0.1105 m, Depth 0 m, Outset off, Boundary on, and Individual off. |
| Merge | At Center, with UVs unchecked in the operator panel. |
| Bisect | Axis Threshold 0.00010. The capped-cut setup shows Fill and Clear Inner enabled, with Clear Outer disabled. Choose the cutting plane for your mesh. |
| Housing rim Bevel preview | Offset, Width 0 m, Segments 1, Profile 0.500, Affect Edges, and Profile Type Superellipse at the start of the gesture. The committed settings are unresolved. |
| Hops_Mirror on the final block | Only Y enabled for Axis, Bisect, and Flip. Clipping and Merge enabled. Merge distance 0.001 m and Bisect Distance 0.001 m. Mirror Object empty. |

## 1. Find Object Mode and enter Edit Mode (00:00–00:31)

1. Select the startup Cube and open the mode selector at the upper left of the 3D Viewport. Locate Object Mode and Edit Mode.
2. With the pointer over the viewport, tap Tab to enter Edit Mode. Tap Tab again to return to Object Mode and read the header after each switch.

Original frame at 15.000 s.

The selected startup cube with the mode selector open in Object Mode.

Object Mode targets the whole cube. Edit Mode exposes its vertices, edges, and faces for editing.

Expected result: The header changes mode, and the cube’s mesh elements become available in Edit Mode.

If Tab opens a menu, choose Edit Mode from the viewport header and check the keymap in the next step.

## 2. Open the mode pie and enable Tab-drag (00:32–00:58)

1. With the cube active, press Ctrl+Tab in the viewport. Point toward Object Mode or Edit Mode and choose it.
2. Open Edit > Preferences > Keymap. Under the Blender preset, expand Preferences and find the 3D View settings. Enable Tab for Pie Menu and Pie Menu on Drag.
3. Return to the viewport. Hold Tab and move the pointer toward a labeled mode. Verify the chosen mode in the header.

Original frame at 55.000 s.

Both Tab-drag controls are checked in Keymap preferences.

The mode pie gives directional access to the modes available for the active mesh. The Tab gesture depends on the keymap settings.

Expected result: Ctrl+Tab opens the pie. With the demonstrated preferences enabled, holding Tab and moving the pointer also opens it.

If the Tab options are unavailable in your keymap, use Ctrl+Tab or the viewport mode selector.

## 3. Select vertices, edges, and faces (00:59–01:20)

1. Enter Edit Mode. Use the number-row keys 1, 2, and 3 for Vertex Select, Edge Select, and Face Select. Click a mesh element in each mode.

Original frame at 75.000 s.

The three mesh selection buttons sit next to Edit Mode, with Vertex Select active.

The active selection mode determines which kind of element you can target for the next edit.

Expected result: The highlighted header button changes, and you can select a point, an edge, or a face in the corresponding mode.

Use the three header buttons if your number keys invoke another command.

## 4. Compare Material Preview and configure Solid shading (01:21–01:42)

1. Compare Material Preview and Solid on the cube using the shading icons in the viewport header.
2. In Solid, open the Viewport Shading popover. Choose MatCap for Lighting and Material for Object Color. Enable Cavity and set Type to Both.
3. Enter the demonstrated World Space and Screen Space values from the table. For practice, choose a neutral gray MatCap by appearance.

Original frame at 100.000 s.

The Solid shading popover shows MatCap and both sets of Cavity controls.

Cavity changes how ridges and valleys read in Solid shading. The cube’s mesh stays the same during this comparison.

Expected result: The cube shows clearer edge accents, and the Cavity popover shows separate World Space and Screen Space controls.

If you cannot see the Cavity controls, select Solid before opening the popover.

## 5. Compare X-Ray and Wireframe (01:43–01:54)

1. Use the first shading icon to inspect the cube in Wireframe. Return to Solid and compare the view with X-Ray on and off.
2. For practice, enter Edit Mode in Solid, enable X-Ray, and try selecting components behind the front face.

Original frame at 105.000 s.

Wireframe shows the rear edges of Cube.001 with the X-Ray control highlighted.

Wireframe makes the edge structure visible. Solid with X-Ray gives you a translucent view for checking selections through the mesh.

Expected result: The rear edges are visible in Wireframe, and you can recover the opaque Solid view by switching X-Ray off.

If you are selecting the whole cube, enter Edit Mode before testing component selection.

## 6. Control the grid and camera guides with Viewport Overlays (01:55–02:14)

1. Use Show Overlays in the viewport header to compare the scene with guides visible and hidden.
2. Open the adjacent Viewport Overlays popover. Under Objects, toggle Extras and compare the camera guide with the floor grid. Use the header control because the narrated shortcut is unclear.

Original frame at 125.000 s.

Viewport Overlays is open with Extras and Outline Selected enabled.

Show Overlays controls guide visibility across the viewport. Extras lets you test object guides separately.

Expected result: The main toggle changes overlay visibility. With overlays on, Extras changes the auxiliary camera display independently of the grid.

If Extras appears to have no effect, enable Show Overlays and place the camera guide within view.

## 7. Extrude a narrow top strip into a raised rib (02:15–02:27)

1. Use the prepared center mesh in color_boxes.blend or a substitute with a narrow top-facing quad strip. Enter Edit Mode and press 3 for Face Select.
2. Select the narrow top face for the practice exercise. Press E, move the new face upward, and left-click to confirm a short rib.

Original frame at 145.000 s.

A short raised rib is visible on the divided central block in Face Select.

The new cap remains attached to the original surface by side faces. The starting face and displacement are approximate when using a substitute.

Expected result: A short upright stands on the central block with a narrow cap ready for more extrusion.

If a broad portion rises, undo and select a single narrow top face before pressing E.

## 8. Extend the upright and build a two-sided crossbar (02:28–02:38)

1. Repeat E on the rib’s top cap to build an upright with stacked segments. For a single planar face, follow the default normal direction and confirm each extrusion with a left-click.
2. Orbit with Middle Mouse and pan with Shift+Middle Mouse to expose the sides of the uppermost segment. Extrude one side face outward, then extrude the opposite side outward to make the crossbar.
3. Choose distances for your practice mesh. The second lateral extrusion shows a live 1.276 m reference.

Original frame at 156.000 s.

Both crossbar projections are visible during the second lateral extrusion.

Extruding opposite side faces of the same upper segment creates a bar supported by the narrow upright.

Expected result: The bar projects on both sides of the stem, and each branch ends in a connected cap.

If a branch moves vertically, undo and select a vertical side face on the top segment.

## 9. Raise the right branch’s upper face (02:39–02:42)

1. Confirm the side extrusion and orbit until you can pick the horizontal top face of the right branch.
2. Select that face, press E, extrude upward, and confirm. For practice, choose the height visually and leave the new cap selected.

Original frame at 162.000 s.

The right branch has a raised section with its top cap selected.

The raised section supplies a cap for Rotate, Move, and Scale in the next exercise.

Expected result: The left branch stays level with the bar, and the right branch has one raised section.

If both branches rise, undo and check that only the outer right top face is selected.

## 10. Rotate, move, and scale the selected cap (02:43–02:45)

1. Try R, G, and S on the selected cap. Watch the cap and connecting walls during each preview. For practice, choose the angle, displacement, and scale on your own mesh.
2. Confirm or cancel each preview before starting the next command. Finish the active transform before trying Ctrl+R for Loop Cut.

Original frame at 165.600 s.

The raised cap is in a live uniform Scale preview.

Moving the cap leans the connecting walls, and scaling it changes the width at the top. The displayed values are preview readings. The committed state is unresolved.

Expected result: The cap changes while staying connected to the branch.

If the whole object moves, return to Edit Mode and select only the cap.

## 11. Preview and place two loop cuts (02:45–03:01)

1. In Edit Mode on a connected quad strip, press Ctrl+R and move the pointer over the edge that gives the desired cut direction. Scroll to preview two cuts.
2. Left-click to accept the preview and start sliding. Move the pointer and left-click again to place the cuts. For practice, try Esc once before accepting the preview and once during sliding to see what each stage cancels.

Original frame at 180.000 s.

Two yellow loop previews cross the isolated colored cube.

Loop Cut follows connected quads. After accepting the preview, the slide stage lets you position the new cuts along the neighboring edges.

Expected result: Two yellow rings appear in the preview. After confirmation, the new edges belong to the editable mesh.

If the ring takes the wrong route or stops prematurely, hover over another edge and check that the intended route runs through quads.

## 12. Adjust the cut count and smoothness after placement (03:02–03:20)

1. Immediately after placing a cut, open the lower-left Loop Cut and Slide panel. Compare Number of Cuts at 4 and at 6 with Smoothness 0.210 and Factor 0.000.
2. For practice, test the falloff separately. Its selected value is unreadable in the example. Keep several loops for the selection exercise.

Original frame at 200.000 s.

The operation panel shows six cuts centered on the bowed colored cube.

The operator panel lets you revise the last cut. Comparing the two counts at the same Smoothness and Factor shows the effect of adding divisions.

Expected result: The highlighted loops increase from four to six, and the cube silhouette bows with the illustrated settings.

If another edit has replaced the operator panel, undo or repeat Loop Cut and Slide to restore its controls.

## 13. Select an entire inserted loop (03:21–03:38)

1. Press 2 for Edge Select and target an inserted edge. The narration describes two left clicks. For practice in the standard Blender keymap, try Alt+left-click and check which path highlights.
2. To test adding a second loop, try Shift+Alt+left-click. Compare the selection behavior in Vertex Select and Face Select using 1 and 3.

Original frame at 210.000 s.

A selected loop continues from the green side across the gray top.

The edge you target and the surrounding topology determine the path. The frames leave the instructor’s exact click and modifier timing unresolved.

Expected result: The highlight follows the intended insert across adjacent faces.

Orbit to check the hidden side before dissolving the loop. If the highlight runs across the wrong faces, choose an edge on the intended path.

## 14. Dissolve a divider while keeping the surface continuous (03:39–03:56)

1. Press X on the selected inserted loop. For comparison on a practice copy, try Edges, inspect the neighboring faces, and undo.
2. With the loop selected again, choose Dissolve Edges. In the operation panel, enable Dissolve Vertices and leave Face Split off.

Original frame at 235.000 s.

The green side and gray top remain continuous across the dissolved divider.

Dissolving an inserted divider joins the regions across it. The precise menu choice in the instructor’s earlier hole-producing trial is unresolved.

Expected result: The divider disappears and the neighboring faces form a wider continuous surface.

If a hole appears, undo, restore the loop selection, and choose Dissolve Edges from the Delete menu.

## 15. Bevel the top ridge and compare profiles (03:57–04:13)

1. Select the edge run where the gray top meets the green side. Press Ctrl+B, move the pointer to set the width, and scroll to change the segment count.
2. In Bevel, compare the rounded Offset example at Width 0.189 m, Segments 4, Shape 0.500, and Profile Type Superellipse with the Custom example at Width 0.299 m, Segments 4, and Miter Shape 0.500.
3. For practice, reduce the width if the strip runs into nearby geometry. The open Preset menu highlights Default. The selected preset after that moment is unresolved.

Original frame at 245.000 s.

The selected four-segment Superellipse bevel rounds the top ridge.

The bevel creates a strip along the ridge. The profile changes its cross-section, which is easiest to see at the purple end face.

Expected result: The Superellipse sample has a visible rounded arc. The later Custom sample has a flatter diagonal cross-section.

If only part of the ridge changes, undo and make sure the entire intended edge run is selected.

## 16. Review Knife and inset a face (04:14–04:21)

1. Use K for Knife to draw a cut across a practice face. The recap supplies the command, while the original cut path and confirmation are unresolved.
2. In Face Select, choose a top face and press I for Inset Faces. The visible controls establish I for this example. Preview the demonstrated Thickness and Depth, or choose a thickness that fits your face. Confirm with Enter or left-click when the border looks right.

Original frame at 260.000 s.

The Inset Faces preview creates an inner rectangle on the textured top face.

Knife adds edges along a drawn path. Inset Faces creates an inner boundary within the selected face. The supplied inset screenshot is a live preview.

Expected result: The selected face shows a distinct inner region with a visible border.

If the inset runs out of room, reduce Thickness. Check that Outset is off if the boundary expands outward.

## 17. Create a face from a boundary corner with F2 (04:22–04:43)

1. Make F2 available and enable it for this exercise. Use Vertex Select and pick a corner where the edges around an open rectangular boundary can support a new face.
2. Press F. During the placement stage, move the active point and orbit after placement to inspect the adjoining face. For practice, try Esc in a separate placement attempt to see how your setup handles it.
3. Inspect the mouth again in Face Select. The later source view follows a 3 and X sequence, but the selected faces and Delete menu choice are unresolved.

Original frame at 270.000 s.

A new purple face strip spans part of the opening during vertex placement.

This F2 exercise starts from one usable boundary corner. The open mouth makes it possible to see the new face and its working vertex.

Expected result: A face adjoins the original boundary, with a vertex of the new geometry active for placement.

If F does not produce the expected face, check that F2 is enabled and that the selected corner belongs to a suitable open boundary.

## 18. Study a polygonal profile against the tractor reference (04:44–04:57)

1. Inspect the light polygon in Front Orthographic and compare its boundary with the tractor silhouette.
2. For the next exercise, switch to a fresh cube. A close reproduction of the tractor profile would require the demonstration scene or a reference you choose.

Original frame at 295.000 s.

A light mesh profile overlaps the tractor in Front Orthographic.

The reference introduces the idea of creating a polygonal region from a single starting point. The fresh-cube exercise demonstrates the method on a separate shape.

Expected result: You can identify the overlaid region and its central vertical edge in the reference view.

If you want to trace your own reference, align the view squarely to it before placing vertices.

## 19. Reduce a fresh cube to one starting vertex (04:58–05:11)

1. Enter Edit Mode in Vertex Select. Select the single vertex you want to keep, press Ctrl+I to invert that selection, then press X and choose Vertices as directed in the narration.
2. Select the surviving vertex if needed. For practice, use Numpad 7 or the viewport view controls to work from above.

Original frame at 305.000 s.

The Delete menu is open after selection inversion, with Vertices visible above the highlighted Faces entry.

Inverting the selection makes it possible to remove the rest of the cube in one operation. The menu frame precedes the actual deletion.

Expected result: One loose vertex remains and is selected as the starting point.

If edges or faces remain, undo and choose Vertices from the Delete menu after inverting the single-vertex selection.

## 20. Extrude a chain around an irregular perimeter (05:12–05:20)

1. Press E from the selected point, move the new vertex in the working plane, and confirm. Repeat from each new endpoint to outline an angular region.
2. Choose the lengths and turns visually. Bring the last endpoint close to the first near the upper-right corner, leaving a small visible gap.

Original frame at 320.000 s.

The open angular outline has two endpoints near the upper-right corner.

Each extrusion extends the chain by one edge. The visible input tally is a partial record, and the full segment dimensions are unspecified.

Expected result: An edge-only planar outline has one visible break between its starting and ending vertices.

If a segment drifts out of plane, undo it and continue from a top view or constrain the move to the working plane.

## 21. Close the gap by merging the two endpoints (05:21–05:26)

1. Select one endpoint and add the other with Shift+left-click. Press M and choose At Center.
2. Inspect the former gap and verify that both edges now meet at one vertex.

Original frame at 325.000 s.

At Center closes the break with one merged vertex.

At Center places the merged vertex between the two previous positions. The interior remains open for the following fill exercise.

Expected result: The border is closed, with exactly one joint where the gap was.

If the outline collapses elsewhere, undo and confirm that only the two endpoints are selected.

## 22. Select and verify the closed perimeter (05:27–05:31)

1. Select the complete outline. The narration describes two clicks, and Alt appears separately in the overlay. For practice in the standard keymap, try Alt+left-click on a perimeter edge, or select all elements if this outline is the only geometry.
2. Orbit slightly to verify the former gap and the still-open interior.

Original frame at 330.000 s.

The full edge perimeter is highlighted in an oblique view.

Checking the closed border before filling makes it easier to spot a missed join or stray selection.

Expected result: The highlight follows the entire perimeter, and the viewport grid remains visible through the interior.

If a corner stays unselected, inspect its connection in Vertex Select before filling.

## 23. Fill the perimeter with one face (05:31–05:35)

1. With the whole closed boundary selected in Edit Mode, press F to fill it.

Original frame at 335.000 s.

A filled irregular face spans the selected perimeter.

The closed outline defines one n-gon. The exact operator invoked through the instructor’s F key is unconfirmed in this view.

Expected result: One continuous face covers the previously open interior.

If F adds only an edge or fills part of the region, reselect the entire perimeter and inspect the join.

## 24. Set up an Auto Boolean Difference with two cubes (05:36–05:52)

1. With Bool Tool available, make two separate cube objects overlap in Object Mode. Select the cutter first and the receiving cube last so the receiver is active.
2. Open Bool Tool with Ctrl+Shift+B in the demonstrated keymap and choose Difference under Auto Boolean for the subtraction described in the narration. For practice, keep a duplicate or restore the original pair for the Brush Boolean exercise.

Original frame at 345.000 s.

Bool Tool shows Auto Boolean Difference highlighted over two selected cube objects.

The active mesh supplies the receiving object. The narration describes a subtraction in which the cutter disappears as a separate solid. The frame stops at the menu.

Expected result: In the practice result, the receiver has a cut where the cubes overlapped.

If the wrong cube receives the cut, undo and make the intended receiver active before reopening Bool Tool.

## 25. Move the retained cutter in Brush Boolean Difference (05:53–06:06)

1. Restore the overlapping pair with the receiver active. Choose Difference under Brush Boolean for the live workflow described in the narration.
2. Select the retained cutter and move it with G. Change the overlap by eye and check that the receiving mesh updates.

Original frame at 365.000 s.

A selected wire-outline cutter sits beside the colored recess.

The cutter remains available for editing the recess. The screenshot establishes the visible wire outline and recess, while the solver and operand fields remain hidden.

Expected result: The cut changes as the selected cutter moves through the receiving mesh.

If the opening disappears, move the cutter back into the receiver and verify that you selected the wire-outline object.

## 26. Bisect a cube, remove one side, and cap the cut (06:07–06:32)

1. On an intact cube in Edit Mode, select everything with A and activate Bisect by tool name. The on-screen banner at 06:13 reads “Bisect - Ctrl K”. Check the binding in your keymap or search for Bisect.
2. Enable Fill and Clear Inner, leave Clear Outer off, and drag the cut line through the cube. Match Axis Threshold 0.00010 if you want the displayed setup. Choose the line position and angle for your view.
3. During the drag, press F for Flip to reverse the direction. For a cut-edge-only practice pass, turn off Fill and both Clear options and keep both sides.

Original frame at 390.000 s.

An angled Bisect preview leaves a small remnant and shows F Flip in the footer.

The line defines the cut in the viewport. The Clear settings control which side stays, and Fill closes the exposed cross-section when a side is removed.

Expected result: The clear-and-fill pass retains the intended side with a planar cap. The cut-edge-only pass retains both sides with new cut edges.

If the wrong side remains, use Flip during the drag or swap Clear Inner and Clear Outer in the operation settings.

## 27. Apply the cube’s object transforms (06:33–06:46)

1. In Object Mode, select a moved or scaled practice cube and press Ctrl+A to open Apply.
2. Choose All Transforms as directed in the narration. Inspect the Transform fields afterward.

Original frame at 400.000 s.

The Apply menu lists All Transforms below Scale.

Applying transforms on the simple cube preserves its visible placement and size while resetting its object transform fields. The screenshot records the open menu.

Expected result: For the practice cube, Location and Rotation read zero, and Scale reads one on all axes while the cube stays in place.

If the Apply menu differs, check that you are in Object Mode. If only one group reset, confirm that you chose All Transforms.

## 28. Recalculate the closed mesh’s normals outward (06:47–07:03)

1. On the irregular closed practice mesh, enter Edit Mode and select all faces with A. Open Normals with Alt+N and choose Recalculate Outside.
2. For practice, turn on Face Orientation and inspect the shell from several sides. A deliberately flipped face gives you a clear before-and-after comparison.

Original frame at 420.000 s.

The colored mesh is selected in Face Select with A and Alt+N in the input history.

The command uses the mesh connectivity to orient faces consistently around a closed shell.

Expected result: The outside of the practice mesh reports consistent face orientation, including the previously flipped face.

If a region still looks inconsistent, check whether the shell is open and whether all its faces were selected.

## 29. Compare Shade Flat and Shade Smooth (07:04–07:31)

1. In Object Mode, compare Shade Flat and Shade Smooth on a low-resolution sphere and the housing or a substitute. Observe the sphere’s face bands and the housing’s broad lighting transitions.
2. Use the Object menu or Quick Favorites if you have added the commands there. The source menus also show Shade Auto Smooth, with no angle setting established.

Original frame at 450.000 s.

Quick Favorites shows Shade Flat highlighted over the faceted sphere.

Flat shading leaves the lighting changes between faces visible. Smooth shading blends those changes while preserving the mesh silhouette.

Expected result: The sphere shows clear face bands with Shade Flat and blended transitions with Shade Smooth.

If the difference is subtle, use a lower-resolution sphere and keep the viewpoint and lighting fixed for the comparison.

## 30. Bevel the housing’s recessed front lip (07:32–07:40)

1. Enter Edit Mode on the housing. Select the front-lip edges along the top, around the adjacent corner, and down the side.
2. Press Ctrl+B and adjust the bevel until a narrow strip follows the rim. Choose the width and segments for your mesh. The numbers at the start of the gesture are modal readings.

Original frame at 457.000 s.

New selected edge lines follow the lip across the top and down around the corner.

The added strip defines a narrow transition along the lip. The committed width, segment count, and profile are unresolved.

Expected result: The bevel runs evenly around the selected corner, with the recess and neighboring faces still distinct.

If the strip crosses another edge or crowds the recess, reduce its width and inspect the corner again.

## 31. Mark the edges that should retain a sharp shading boundary (07:41–07:47)

1. In Edit Mode, select the rim edges that should read as a distinct boundary. Choose Mark Sharp from the Edge menu as directed by the caption.
2. Inspect the cyan markings with overlays enabled. Return to Object Mode and compare the rim under your chosen smoothing setup.

Original frame at 464.000 s.

Cyan edge marks are visible on the front rim and nearby transitions.

Sharp marks describe where the smoothing setup can preserve a distinct edge transition. At 07:48 the Edge menu visibly includes `Mark Sharp` and `Clear Sharp`. The marks on the example are already visible.

Expected result: The selected edges display cyan marks in Edit Mode, and the rim has a visible shading boundary when the smoothing setup uses those marks.

If the marks are hidden, check overlays in Edit Mode before judging the Object Mode shading.

## 32. Identify BoxCutter and the startup cube’s mode pie (07:48–08:01)

1. In a setup with BoxCutter available, open Preferences, go to Add-ons, and search for box to find the matching entry.
2. Return to the cube viewport and inspect the Mode pie. Choose Edit Mode if following the highlighted item. The source leaves the opening shortcut and confirmed selection unresolved.

Original frame at 475.000 s.

Preferences shows 3D View: BoxCutter enabled in the search results.

The closing showcase restarts from a default cube. The next observed setup already has developed block geometry and a Cutters collection.

Expected result: You can identify the BoxCutter entry and locate Edit Mode in the mode pie.

If the add-on entry is unavailable, use the supplied frame for the menu reference and continue with the modifier-stack walkthrough.

## 33. Read the HOps Boolean menu and identify the selected objects (08:02–08:12)

1. Inspect the HOps Booleans submenu and locate the highlighted Union command. Read the active and selected objects in the Outliner and identify the existing cutter.
2. For practice with Hard Ops available, try Union on a separate overlapping pair and inspect the resulting modifier operation. The lecture frame establishes the highlighted item, while the executed command and earlier block construction are unresolved.

Original frame at 490.000 s.

The HOps Booleans submenu shows Union highlighted while Cube is active.

The Outliner distinguishes the selected blocks from the existing cutter. A menu highlight alone leaves the next operation unresolved.

Expected result: You can identify the Booleans submenu, the two selected meshes, and Cube.001 in Cutters.

If opening the menu changes your selection, recheck the active object before testing an operation.

## 34. Read both modifier stacks and inspect the final hard-surface block (08:13–08:17)

1. Read the modifier stacks by active object. In the step image, Cube.003 has Boolean followed by Hops_Mirror. In the cover, Cube has Boolean, Boolean.001, and Hops_Mirror from top to bottom.
2. Compare the expanded Hops_Mirror settings on both objects. Check Y for Axis, Bisect, and Flip, then read Clipping, Merge, both distance fields, and Mirror Object.
3. Inspect the opening between the rounded arms and the notch toward the far end. For a comparable practice shape, choose the block size, cutter bounds, and corner radius. The original Boolean operands, operation fields, solvers, and corner construction remain unresolved.

Original frame at 495.000 s.

Cube.003 is active in Edit Mode with its Boolean and Hops_Mirror stack visible.

The active object changes between views, so each stack belongs to a different object. The collapsed Boolean panels leave their internal settings unreadable.

Expected result: You can identify both stacks, locate Cube.001 and Cube.002 in Cutters, and see the final opening, round arm corners, and far-end notch in the cover.

If the visible modifier list disagrees with the reference, check the active object and read the stack from top to bottom.

## Finishing the lesson

The perimeter exercise ends with one filled polygon. The cube and housing exercises show how extrusion, loop cuts, dissolve, bevel, Bisect, and shading affect different parts of an editable mesh. The closing hard-surface example shows how to read the modifier order and cutter collection when some settings are hidden. Save your practice meshes in a separate working .blend so you can revisit the editable stages. Source attribution is B471 English original, lesson 12, 00:00–08:17.117. No source URL was supplied.

Source: B471 English original, lesson 12 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
