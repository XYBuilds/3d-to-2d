# Blender Viewport Navigation, Object Origins, and the 3D Cursor

B471 English original · `3.mp4` · 292.04 s · [Extraction receipt](run.json)

Learn to navigate the 3D Viewport, frame and isolate an object, constrain transforms to an axis, and use the 3D Cursor to place new objects or reposition an existing object's origin.

Original frame at 291.940 s.

The closing view shows Cube.002 as the only mesh, selected, with the 3D Cursor near the upper corner where three colored faces meet. The operation label reads Snap Selection to Cursor. In your practice scene, the cube's origin should coincide with the cursor. Their exact coordinates are unresolved in the recording.

## You will need

The recording shows Blender 3.5.1. Blender 4.1 and 5.1.2 were untested. The practice shortcuts assume Blender's default keymap. Screencast Keys is an optional add-on. Tablet gestures depend on how the stylus tip is mapped and whether Emulate 3 Button Mouse is enabled.

**Starting scene.** Open Blender's factory startup scene in the Layout workspace. Work in Object Mode with the gray Cube selected. The startup Camera and Light can stay in the scene. The lesson later switches to color_boxes.blend and works with the colored Cube.002. That project is unavailable. Matching its face colors, lighting, and layout requires the original project or an equivalent setup. A startup cube and the copies you make during the exercises are enough to practice every operation.

No learner files supplied.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Screencast Keys → Font Size | 40 in the demonstration. Optional for practice. |
| Blocking cube scale | 3.8082 on X, Y, and Z in the live preview. Choose a scale that creates a partial overlap. |
| Origin snap | Enable the magnet, choose Vertex, and keep Move enabled under Affect. Choose a visible corner. |
| Numeric rotation exercise | Enter 90° around Global Z, as instructed in the narration. The committed angle in the recording is unresolved. |
| Cursor tool | Surface Project checked and Orientation set to View in the demonstration. Choose your placement points and test surface projection on the mesh you are using. |

## 1. Read the keystroke display and preview the transform shortcuts (00:00–00:32)

1. Select Cube in the 3D Viewport. If you have the Screencast Keys add-on and want the same display, open its Sidebar tab and enable the Screencast Keys checkbox.
2. Practice recommendation: Tap G for Move, R for Rotate, and S for Scale separately. Press Esc after each preview to keep the starting transform.

Original frame at 25.000 s.

The selected startup cube with R and S in the Screencast Keys overlay and the default transform visible.

The lower-left overlay records recent input. You can follow the lesson with the overlay off.

**Check.** Cube remains selected with zero Location and Rotation and Scale at 1.000 on each axis after the practice previews.

If you enabled the add-on and see no overlay, check its Sidebar checkbox with the pointer over the 3D Viewport.

## 2. Orbit around the selected cube (00:33–00:42)

1. With the pointer over the 3D Viewport, hold the middle mouse button and drag. Close the Sidebar with N first if you want more room.
2. The lesson also describes Alt plus stylus contact. Practice recommendation: If the stylus tip maps to the left mouse button, enable Emulate 3 Button Mouse and test an Alt-drag on the cube.

Original frame at 35.000 s.

Middle Mouse is visible in the overlay, and the cube is seen from a new angle.

Orbit changes your viewing angle around the scene.

**Check.** The visible faces or their proportions change while the cube's Rotation fields stay at 0°.

If the Rotation fields change, cancel or undo the object rotation, then drag with the middle mouse button held.

## 3. Pan the view across the grid (00:43–00:51)

1. Hold Shift and the middle mouse button, then drag in the 3D Viewport.
2. Practice recommendation: With middle-button emulation, try Shift + Alt with a left-button drag or a stylus-tip drag. Test the gesture with your input device.

Original frame at 47.500 s.

The overlay shows Shift + Middle Mouse during the pan.

Panning slides the view sideways or vertically at the current viewing angle.

**Check.** The cube and grid move together across the screen at the same angle.

If the view orbits, hold Shift before starting the middle-button drag.

## 4. Zoom in and out with the mouse wheel (00:52–01:00)

1. With the pointer in the 3D Viewport, scroll up to zoom in and down to zoom out.
2. Pan toward the edge of the viewport while keeping Cube selected for the next exercise.

Original frame at 60.000 s.

The input history shows wheel zoom followed by panning, with a sliver of the selected cube at the right edge.

Wheel zoom changes how much of the viewport the cube fills. The selection stays available in the Outliner even when the cube moves out of the view.

**Check.** The cube grows or shrinks on screen when you scroll.

If further panning takes the cube out of view, recover it with Frame Selected in the next step.

## 5. Recover an off-screen cube with Frame Selected (01:01–01:11)

1. Pan until Cube leaves the view. Keep it selected, move the pointer over the 3D Viewport, and press Numpad Period to run Frame Selected.
2. Scroll down for more space around the cube if the framing feels tight.

Original frame at 70.000 s.

Cube is back near the center after Numpad . and two wheel-down steps.

Frame Selected aims the viewport at the selection and fits it in view.

**Check.** The off-screen cube comes back into view. Scrolling down leaves more space around it.

If the shortcut has no visible effect, select Cube in the Outliner and return the pointer to the 3D Viewport before pressing Numpad Period.

## 6. Frame different cubes to retarget the orbit (01:12–01:29)

1. Continue with your framed startup cube. In Object Mode, press Shift + D, move the duplicate, and click to confirm. Repeat once to make a group of three cubes. Choose offsets that keep the cubes individually selectable.
2. Zoom out to see the group. Select another cube, press Numpad Period, then zoom out as needed and orbit with the middle mouse button. Repeat with the next cube.

Original frame at 85.000 s.

Cube.001 is selected after reframing and orbiting, with the other two cubes still visible.

The lesson switches to color_boxes.blend for this exercise. The same selection and framing sequence works with your gray cubes. On an irregular mesh, test whether the resulting view centers the part you want to inspect.

**Check.** Each newly framed selection comes to the center of the view, and the following orbit sweeps around that target.

If the orbit still feels centered on the previous cube, check which object is selected and run Frame Selected again.

## 7. Reveal an obscured cube with Local View (01:30–01:42)

1. Select one cube as the blocker and press S to enlarge it. Choose a size and angle that partly obscure a second cube while leaving enough of it visible to select.
2. Select the partly obscured cube and press Numpad Slash. Inspect it in Local View, then press Numpad Slash again to return to the full view.

Original frame at 97.000 s.

Cube.002 is isolated in User Perspective (Local), while the other objects remain listed in the Outliner.

Local View temporarily limits the viewport to the selected object. The demonstration's scale multiplier is a live preview you can use as a reference for staging the overlap.

**Check.** The viewport label includes (Local) while the target is isolated. The other cubes return after the second toggle.

If Local View shows the blocking cube, toggle it off, select the partly obscured cube, and toggle it on again.

## 8. Use the navigation gizmo to face the cube from the right (01:43–01:55)

1. Keep a single cube easy to see. Practice recommendation: Temporarily hide the other two cubes. To try the staging move shown in the input history, press G then X, choose a distance, and click to confirm.
2. Click the positive X endpoint of the navigation gizmo at the upper right of the 3D Viewport. Read the view label at the upper left. Drag with the middle mouse button to return to an oblique view.

Original frame at 110.000 s.

Right Perspective shows Cube.002 face-on with the red X marker centered in the gizmo.

The gizmo gives you direct access to an axis view. The recording resumes with one mesh for this part of the lesson.

**Check.** The right-side view shows the cube face-on. An orbit brings adjacent faces back into view.

If the view stays oblique, click the colored axis endpoint itself.

## 9. Switch view direction and projection with the numpad (01:56–02:16)

1. Press Numpad 7 for Top. From Top, press Numpad 9 to flip to Bottom, as the recorded input shows.
2. Practice recommendation for the default keymap: Use Ctrl + Numpad 7 for direct access to Bottom, Numpad 1 and Ctrl + Numpad 1 for Front and Back, and Numpad 3 and Ctrl + Numpad 3 for Right and Left. Numpad 8 orbits the view upward.
3. Orbit to an oblique angle and press Numpad 5 to switch between Perspective and Orthographic. Read the viewport label after each change.

Original frame at 132.000 s.

The cube is shown obliquely in User Orthographic after Numpad 5.

Direction chooses which side you see. Projection controls how depth appears. The caption gives conflicting axis shortcuts at several points, so use the visible viewport label to confirm the result.

**Check.** Top and Bottom show opposite faces. The projection toggle switches between User Orthographic and User Perspective while keeping the cube selected.

If the numpad inputs have no effect, check Num Lock and the active keymap.

## 10. Identify the object origin and the 3D Cursor (02:17–02:36)

1. Zoom out and orbit to an oblique view. Select the cube and locate its orange origin dot. Find the separate 3D Cursor crosshair to the right in the demonstration.
2. The lesson introduces the transform pivot and briefly starts a Move with G. Practice recommendation: If you try the move here, cancel it with Esc. Use an unedited cube with a centered origin for the next exercise.

Original frame at 150.000 s.

The orange origin dot projects near the middle of Cube.002, with the 3D Cursor visible separately.

The object origin is the cube's reference point. The transform pivot determines the center for an operation such as rotation or scale. The origin and the 3D Cursor can occupy different positions.

**Check.** You can identify the cube's orange origin dot and the cursor crosshair before editing either point.

If the marks overlap in your scene, orbit for another angle. Practice recommendation: For this identification exercise, use the Cursor tool to place the 3D Cursor beside the cube if both marks share the same position.

## 11. Preview an origin-only move (02:37–02:46)

1. With the pointer over the 3D Viewport, press Ctrl + Period using the regular period key. Look for the origin axes on the selected cube.
2. Press G and move the pointer while watching the axes and the cube's outline. Practice recommendation: Cancel the free move with Esc and leave origin-only editing active for the snapping exercise.

Original frame at 165.000 s.

During the live Move, the origin axes have shifted toward a corner while the cube outline stays in place.

Origin-only editing lets you reposition the object's reference point independently of its visible mesh.

**Check.** The origin axes move across the cube while its silhouette stays fixed.

If the entire cube moves, cancel, toggle origin-only editing, and check for the origin axes before pressing G again.

## 12. Snap the object's origin to a vertex (02:47–03:08)

1. Keep origin-only editing active. Turn on the magnet in the 3D Viewport header, open the snapping popover, and choose Vertex. Keep Move enabled under Affect.
2. Press G, hover over a visible corner until the axes snap to it, and confirm. Choose the lower-right corner of the purple face to follow the demonstration or another visible vertex on your own cube.

Original frame at 180.000 s.

The magnet is enabled, the vertex-target icon is visible, and the origin axes project near the lower-right corner of the purple face.

Vertex snapping gives you a repeatable placement target on the mesh.

**Check.** The origin sits at the chosen vertex. The cube outline stays in place during the edit.

If the axes jump to another corner, cancel and orbit until the intended vertex is easy to target. Check the magnet and Vertex setting before retrying.

## 13. Use the offset origin for scale, move, and rotation (03:09–03:22)

1. Press Ctrl + Period again to return to ordinary object transforms.
2. Preview S, G, and R separately. Watch the whole cube translate with G, and watch the corner around which the cube scales and rotates. Choose small amounts and cancel each preview to keep a recognizable starting pose.

Original frame at 195.000 s.

The cube is visibly tilted during the live rotation, with the guide anchored at the corner.

When the single-object pivot uses its origin, an offset origin changes the point around which the whole mesh scales or rotates.

**Check.** S resizes the mesh, G translates it, and R turns it. During scale and rotation, the chosen corner serves as the pivot.

If only the origin axes move, toggle origin-only editing off. If the rotation centers elsewhere, check the active Transform Pivot Point setting.

## 14. Constrain a transform to X, Y, or Z (03:23–03:37)

1. Start G, S, or R, then press X, Y, or Z. Read the active axis in the viewport. Move and scale act along the axis, and rotation acts around it.
2. Try R then Y with Global transform orientation to preview the demonstrated constraint. Practice recommendation: Press Esc to clear the trial before the numeric rotation.

Original frame at 210.000 s.

The live Rotation readout names global Y and the footer lists the three axis keys.

The axis key restricts a free transform to one direction. Use the on-screen controls to confirm the axis when the caption disagrees.

**Check.** The viewport names the chosen axis during the transform. R followed by Y shows a rotation around global Y with Global selected.

If the status names the wrong axis, cancel and start again with the desired axis key.

## 15. Enter a quarter-turn around Global Z (03:38–03:56)

1. Set the transform orientation to Global. With the cube selected, press R, then Z, type 90, and press Enter. The narration gives 90° as the exercise value.
2. Compare the visible faces or edges with their starting positions. Use the corner origin and grid to track the turn, especially on a plain cube.

Original frame at 225.000 s.

A live Global Z rotation shows 42.75° while the caption gives the 90° exercise.

The typed angle gives you a repeatable turn relative to the starting pose. With a corner pivot, the visible mesh sweeps around that corner.

**Check.** Your confirmed operation adds one 90° turn around Global Z relative to the pose at the start of the step.

If the active readout names a different axis, cancel, select Global, and enter the sequence again. If you already confirmed the wrong rotation, undo it first.

## 16. Place the 3D Cursor and add two cubes at chosen points (03:57–04:21)

1. Press T if the left toolbar is hidden. Select Cursor and click a spot near the original cube. Choose a location with room to see the new cube.
2. Press Shift + A and choose Mesh > Cube. Check the new cube's origin against the cursor. Place the cursor at a second location and add another cube the same way.
3. Practice recommendation: If you want to place the cursor on a surface, test Surface Project on the mesh you are using. Inspect the placement from another angle before adding the cube.

Original frame at 260.000 s.

Two light-colored cubes sit beside Cube.002, and the selected new cube's origin projects at the 3D Cursor.

Each newly added cube starts at the cursor position used for that addition. The two additions are temporary objects for this exercise.

**Check.** Three cubes from this exercise are visible. Each added cube has its origin at the position chosen for that addition.

If a cube is added at the previous position, undo the addition, place the cursor at the new point, and use Mesh > Cube again.

## 17. Remove the two new cubes and prepare the cursor target (04:22–04:36)

1. Switch to Select Box. Select the two cubes created in the previous step, checking their names in the Outliner so you keep the original cube. Press X and confirm their removal.
2. With the pointer over the 3D Viewport, press Shift + Spacebar and choose Cursor. Click where you want the original cube's origin to go. To follow the demonstration, aim near the upper corner where the three visible faces meet.

Original frame at 270.000 s.

With the original cube remaining, the Shift + Spacebar tool menu has Cursor highlighted.

The tool menu lets you switch between object selection and cursor placement. The cursor now marks the target for the original object's origin.

**Check.** The two cubes from the previous step are gone and the cursor marks the point you chose for the origin.

If you remove the original cube, undo immediately and select the two most recently added cubes by their Outliner rows before retrying.

## 18. Set the original cube's origin to the 3D Cursor (04:37–04:45)

1. After placing the cursor, switch back to Select Box and select the original cube in Object Mode.
2. Choose Object > Set Origin > Origin to 3D Cursor. Check the orange origin marker against the cursor and compare the cube outline with its placement before the command.

Original frame at 280.000 s.

Before the transfer, the cursor sits near the upper three-face corner and the old origin is visible near the lower-right corner of the purple face.

Origin to 3D Cursor puts the object's reference point at the cursor while preserving the mesh's visible placement. The caption describes the transfer and the following step shows Set Origin in the operation history.

**Check.** The orange origin coincides with the cursor while the cube occupies the same place in the scene.

If the origin lands at the wrong spot, undo, reposition the cursor, and inspect it from another angle before running Origin to 3D Cursor again.

## 19. Run Selection to Cursor from the Snap pie (04:46–04:52)

1. Keep the original cube selected in Object Mode. With the pointer over the 3D Viewport, press Shift + S to open the Snap pie.
2. Choose Selection to Cursor. This command moves the selected object so its origin reaches the cursor. Observe the cube when the two points already coincide after the previous step.

Original frame at 290.000 s.

Selection to Cursor is highlighted in the Snap pie, with Set Origin visible as the previous operation.

Origin to 3D Cursor repositions the origin relative to the mesh. Selection to Cursor moves the whole object when its origin is away from the cursor.

**Check.** The snap finishes with the selected cube's origin at the cursor. If the previous step already put it there, the cube appears stationary.

If the cube moves unexpectedly, undo the snap and verify the origin and cursor positions from another view before repeating it.

## Finishing the lesson

Before saving a working copy, use Frame Selected to bring the remaining practice cube into view and inspect its origin at the 3D Cursor. The lesson used the viewport controls to change how you see the object, origin-only editing to move its origin independently of its mesh, and the cursor to choose where a new object or origin should go. Source: B471 English original, lesson 3.

Source: B471 English original, lesson 3 (local original)

## Source check and lesson connections

Use the actual viewport labels to decode the axis-view demonstration. At 01:58 Numpad 7 gives Top. At 02:00 Numpad 9 switches from that view to Bottom. Numpad 3 gives Right at 02:02 and Ctrl+Numpad 3 gives Left at 02:04. Numpad 1 gives Front at 02:07 and Ctrl+Numpad 1 gives Back at 02:09. Some of the spoken directions differ from the viewport.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
