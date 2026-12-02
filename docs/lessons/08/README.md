# Blender Animation, Shape Keys, and Camera Composition

B471 English original · `8.mp4` · 704.59 s · [Extraction receipt](run.json)

Learn to key and preview motion, shape a ball bounce in the Dope Sheet and Graph Editor, animate a mesh with relative Shape Keys, and compose a camera shot with selective focus and a background reference.

Original frame at 704.490 s.

The closing Camera Perspective shows the architectural reference and three cubes together while Cube.001 is being rotated. The final camera background depth setting and committed cube transform are unresolved. Earlier exercises produce a two-key cube movement, a four-pose ball bounce with interpolation and Noise comparisons, and an animated Shape Key morph.

## You will need

The footage shows Blender 3.5.1, 4.2.1, 4.5.0, and 4.5.1 LTS in different segments. Blender 4.1 and 5.1.2 were untested. Use the named controls when menu locations, wording, or key bindings differ in your version or keymap.

**Starting scene.** Start with Blender’s default Cube, Camera, and Light in the Animation workspace. For the ball exercises, the instructor opens `Ball_rig.blend`. Open the supplied B471 scene `配套素材/素材/Chapter 1 Base/Home_work/1_squash_Stretch_bouncing_ball_straight.blend`, or append its `Ball_Rig` collection into your own scene. Its armature has whole-ball and deformation controls. An ordinary sphere with Location keys will suffice for the F-Curve exercises. [Exercise files and rig checks](../chapter-01.md#which-scene-should-i-open) The cube Shape Keys exercise can start from a new default cube. The private Shape keys.blend project and the later unsaved Sphere scene are unavailable. For camera practice, prepare three cubes at different distances, add a floor for the focus comparison, and choose a local reference image. Matching the recorded camera scene requires the unavailable hom_blender.blend, its hamster texture, and House_concept.psd.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Cube Location keys | Frame 0: X −0.64185 m, Y −0.026205 m, Z 0 m. Frame 30: X −0.64185 m, Y 4.6184 m, Z 0 m. |
| Cube playback | 24 fps. Initial scene range 1–250. Later scene range 1–72. |
| Ball.Root bounce | Frame 1 high, 10 contact, 15 lower rebound, 20 repeated contact. Preview range 1–25 at 24 fps. Choose heights that fit your asset. |
| Bounce handles and interpolation | Vector comparison at contact frames 10 and 20. Linear and Constant comparisons use the four existing key times. The Graph Editor also shows a smooth Bézier baseline with Auto Clamped handles. |
| Noise modifier | Y Location (Ball.Root), Blend Type Replace. Initial Scale and Strength 1.000. Later range sample uses Scale −0.600, Strength 1.900, Offset −8.100, Phase 1.000, an in-progress Start of −6.800, and End 0.000. |
| Rounded Shape Key base | Catmull-Clark Subdivision with Levels Viewport 3 and Render 2 before applying. Relative Shape Key Value range 0.000–1.000. |
| Camera and focus | Perspective. 108 mm during the lens adjustment. The focus example shows 33 mm, Focus on Object set to Cube, and F-Stop 0.3 during adjustment. The later background panel shows F-Stop 2.8. |
| Camera background sample | House_concept.psd, Source Single Image, Color Space sRGB, Opacity 0.500, Depth Back, Frame Method Stretch, Rotation 0°. The final depth setting is unresolved. |

## 1. Locate the Timeline controls (00:00–00:39)

1. Open the Animation workspace in a default startup scene. Find the playhead, current-frame field, Start and End fields, and playback buttons in the Timeline.
2. Locate the round Auto Keying toggle beside playback. When enabled, a transform change can insert a key at the current frame. Recommended for this exercise: switch Auto Keying off before inserting the cube keys manually.

Original frame at 15.000 s.

The annotated Timeline identifies playback, Auto Keying, and the three frame fields.

A keyframe records a property value at a particular animation frame. The current-frame field controls where you are in time, and Start and End define the scene range.

**Check.** You can identify the current frame of 1 and the initial range of 1–250 in the demonstrated startup scene.

If the animation editor is collapsed, expand the lower area until its header and ruler are visible.

## 2. Record two Location keys on Cube (00:40–00:56)

1. Select Cube, set the current frame to 0, and set Location to X −0.64185 m, Y −0.026205 m, Z 0 m to match the recorded starting pose.
2. Open Insert Keyframe Menu and choose Location. The lesson calls out K. If your keymap differs, use the keyframe control beside Location.
3. Set the current frame to 30, change Y to 4.6184 m, and insert another Location key. Keep X and Z at their starting values.

Original frame at 52.000 s.

At frame 30 the cube is displaced and Location is highlighted in Insert Keyframe Menu.

Only the Y value changes between the two poses. You can set a key at frame 0 while Start remains 1. Recommended for checking both endpoints: enter frame 0 directly when you need to inspect the first key.

**Check.** Two key columns appear at frames 0 and 30, and the cube occupies a different Y position at each.

If the second column is missing, go to frame 30, check the moved Location value, and confirm the Location entry again.

## 3. Play the cube’s in-between motion (00:57–01:05)

1. Start playback in the Timeline and watch Cube travel between its keyed positions.
2. Recommended check: stop playback and scrub frames 0, 13, and 30 to compare both endpoints with an intermediate position.

Original frame at 64.000 s.

Playback is at frame 13 with Cube partway through its movement.

Blender evaluates intermediate property values between the keys. Follow the visible key columns for this exercise. The caption gives frames 1 and 17, while the editor shows 0 and 30. The interpolation mode is unresolved in these shots.

**Check.** The cube occupies a position between its two keyed locations when you scrub to frame 13.

If playback shows a stationary cube, inspect Location at both keyed frames and check that the two Y values differ.

## 4. Read Frame Rate and calculate duration (01:06–01:40)

1. Open Output Properties, expand Format, and find Frame Rate. Use 24 fps for the recorded cube timing.
2. Divide the output frame count by the frame rate to get seconds. The narration’s 75-frame example lasts 3.125 seconds at 24 fps. If you choose 30 or 60 fps for your project, decide how long the shot should last before setting the frame count.

Original frame at 75.000 s.

The Frame Rate list is open and the current value is 24 fps.

A fixed frame count covers less time at a higher frame rate. At a fixed duration, a higher rate requires more output frames.

**Check.** The demonstrated setting reads 24 fps and you can convert a frame count into playback duration.

Read the current field after closing the list. The highlighted item can simply be the one beneath the pointer.

## 5. Display seconds and frames on the ruler (01:41–01:48)

1. Open View in the Dope Sheet and enable Use Timecode. The Blender 4.5.0 menu shows Ctrl+T.
2. Read the ruler with the playhead at frame 70 for the example. At 24 fps, the timecode is 00:02+22.

Original frame at 105.000 s.

The separate cube example displays frame 70 as 00:02+22.

The timecode display changes how you read the ruler. This close-up uses a separate cube scene.

**Check.** The ruler displays seconds plus remaining frames, and the current-frame field still identifies the same animation frame.

Open View with the pointer in the editor whose ruler you want to change.

## 6. Place and name markers for animation cues (01:49–01:57)

1. Recommended practice: put the playhead at a cue of your choice and add a marker from the Marker menu. Select it in the marker lane and move it if the cue needs a different time.
2. With the marker selected, press F2 to open Marker Name. Enter a descriptive cue name and confirm.
3. To match the later scene range, set Frame Start to 1 and End to 72. To align the final cube key with that end as a practice edit, move its column separately in the Dope Sheet.

Original frame at 116.000 s.

Marker Name is open with F_21 selected for editing.

Markers label poses, camera cues, or segment boundaries. The later second key appears to align with frame 72. The edit from its earlier position at frame 30 is unresolved.

**Check.** The marker lane contains a named marker at the cue you chose. The later demonstration’s scene range reads 1–72.

If F2 opens an unrelated rename control, select the marker again with the pointer in the animation editor.

## 7. Inspect Cube’s action in the Dope Sheet (01:58–02:10)

1. Open a Dope Sheet and find Summary, Cube, CubeAction.001, and Object Transforms. Follow the rows across to the key columns.
2. Compare the frame-number ruler with the timecode ruler below. Locate F_21 and end in the marker lane.
3. Recommended practice: on a working copy, select keys and try moving, scaling, and deleting them one operation at a time. Undo between trials to keep the original spacing for comparison.

Original frame at 125.000 s.

The Dope Sheet shows the cube action, two key columns, and the marker lane.

The action rows organize keyed properties, and the column positions show their timing. The marker label end and the scene End field are independent.

**Check.** You can find the two key columns under the cube action and identify the two markers.

If you see only Summary, select Cube and expand its channel rows.

## 8. Open the ball rig or append its collection (02:11–02:40)

1. Open a working copy of the supplied straight-bounce scene for the pose exercise. To keep the cube scene as your destination, use File → Append instead.
2. In Blender File View, enter the source .blend, open Collection, select `Ball_Rig`, and confirm Append. The demonstration shows Active Collection checked and Instance Collections unchecked.
3. Locate the ball and armature in the Outliner. For practice without the lesson file, use a pre-rigged substitute with equivalent controls.

Original frame at 150.000 s.

Blender File View is inside Ball_rig.blend with Ball_Rig selected for Append.

Opening the project gives you its prepared scene. Appending brings the collection into the current scene. The recorded browser reaches collection selection, and the later pose close-ups use the separately opened project.

**Check.** The green ball and its armature are available in the working scene you chose.

If you see individual objects instead of Ball_Rig in the browser, return to the file’s data folders and open Collection.

## 9. Enter Pose Mode and identify the ball controls (02:41–03:03)

1. In the opened rig scene, select the ball_rig armature and use the 3D Viewport mode selector to enter Pose Mode. Read the active bone name in the viewport as you select the wire controls.
2. Locate the rectangles associated with Ball.Root, the rounded Ball.Top control above the ball, and Ball.Bot below it.
3. Recommended controller test: make a small reversible move on Ball.Root and check whether the whole ball follows. Then try Ball.Top and Ball.Bot individually and undo between trials. Confirm the useful axes, direction, and deformation range on your own rig.

Original frame at 166.000 s.

Pose Mode shows Ball.Root active and the rectangular controls highlighted around the green ball.

The narration associates the rectangles with movement and the rounded controls with squash and stretch. The selected widgets are visible. Their exact transform directions, amounts, and deformation results are unresolved in this segment.

**Check.** You can find and select all three controls. Before keying the bounce, return to a neutral pose and choose the whole-ball control.

If the mode selector reads Edit Mode, use it to enter Pose Mode before testing a control.

## 10. Key the elevated starting pose at frame 1 (03:03–03:16)

1. Choose Ball.Root in Pose Mode for whole-ball movement. If you are using an unrigged practice sphere, key the sphere’s Location in Object Mode.
2. Set the playhead to frame 1, raise the ball vertically, and insert a Location key using Insert Keyframe Menu. The lesson calls this K Location. Choose a height that leaves room for a visibly lower rebound.

Original frame at 195.000 s.

At playhead frame 10 the ball is still elevated and the only key column is at frame 1.

This first key stores the release height. The exact Location values are unreadable in this segment.

**Check.** A frame-1 column appears under Ball.Root. Scrubbing forward before adding a second key leaves the ball at the elevated pose.

If only part of the ball deforms, return to neutral and select the whole-ball control before inserting the key.

## 11. Key the first ground contact at frame 10 (03:17–03:22)

1. Set the playhead to frame 10. Lower Ball.Root until the bottom of the ball meets the ground grid at the contact point.
2. While still on frame 10, open Insert Keyframe Menu and choose Location.

Original frame at 198.000 s.

At frame 10 the ball is lowered and Location is highlighted for insertion.

Use visible ground contact as the target. The numeric contact Location is unspecified in the pose view.

**Check.** The ball reaches ground level at frame 10, and the Dope Sheet shows separate key columns at frames 1 and 10.

Use a side view if it is difficult to judge whether the bottom of the ball meets the ground.

## 12. Key a lower rebound peak at frame 15 (03:22–03:31)

1. Set the playhead to frame 15 and raise Ball.Root to a visibly airborne position below the frame-1 starting pose.
2. Insert a Location key after moving the ball. Check for a new column at frame 15.

Original frame at 210.000 s.

The raised ball and its new key column are visible together at frame 15.

The earlier caption names frame 50. The live playhead, raised pose, and resulting key column establish frame 15 for the recorded rebound.

**Check.** Frame 15 shows a clear gap below the ball and a height lower than the pose at frame 1.

Scrub between frames 1 and 15 to compare their heights. Repose and rekey frame 15 if the rebound reaches the starting height.

## 13. Duplicate the contact pose to frame 20 (03:32–03:43)

1. In the Dope Sheet, select the Ball.Root column at frame 10 so its Location keys travel together.
2. Press Shift+D, move the duplicate 10 frames to frame 20, and confirm. Scrub to frame 20 to check the landing.

Original frame at 221.000 s.

The ball rests on the ground at frame 20, with all four bounce columns visible.

Duplicating the column reuses the first contact’s Location values for the second landing.

**Check.** The columns are at 1, 10, 15, and 20. The ball meets the ground at the same visible position on frames 10 and 20.

If frame 10 is empty, restore the original keys and duplicate the column again using Shift+D.

## 14. Set the playhead before posing and keying (03:44–04:06)

1. For a revised pose, first go to its intended frame, then move Ball.Root and insert the Location key before moving the playhead again.
2. Recommended test: make an unkeyed move on your practice copy, then scrub away and see how Blender evaluates the existing animation. Return to the target frame and key the pose if you want to keep it.

Original frame at 240.000 s.

At frame 41, beyond the four keys, the ball still displays the landing pose.

Scrubbing evaluates the recorded animation at the new frame. A temporary transform on an already animated property can disappear during that evaluation.

**Check.** A pose keyed at the intended frame returns when you scrub away and then back to that frame.

If a pose disappears, return to its intended frame, recreate the move, and key Location before scrubbing again.

## 15. Preview the bounce and watch both landings (04:07–04:20)

1. Set a playback range of 1–25 at 24 fps to match the comparison. Play the four poses as a sequence.
2. Watch the approach to each ground contact. The lesson calls out a slight hesitation. Recommended check: scrub neighboring frames near the contacts to compare how much the ball moves on each frame.

Original frame at 255.000 s.

The ball remains on the ground near the end of the playback range.

The short interval after the second landing makes it easier to distinguish the contact from the following ground hold.

**Check.** The ball drops, rebounds to a lower height, lands again, and remains grounded at frames 24 and 25.

If playback continues well past the exercise, set End to 25 and replay from the beginning.

## 16. Apply Vector handles to the two contact columns (04:21–04:57)

1. Select the Ball.Root key columns at frames 10 and 20 in the Dope Sheet. With the pointer in that editor, press V and choose Vector.
2. Replay the bounce and compare the ground approaches with the slower turn at the rebound. If needed, enable View → Show Handles and Interpolation to inspect marker shapes.

Original frame at 286.000 s.

Square markers identify the two edited contacts at 10 and 20.

Changing Bézier handles alters the slope into and out of a key. One caption gives frames 15 and 20. The resulting square markers establish that this pass changed 10 and 20.

**Check.** Frames 10 and 20 show square markers, while the keys at 1 and 15 remain round in the demonstrated comparison.

If the rebound at 15 has changed shape markers, undo and reselect only the two contact columns.

## 17. Compare Linear interpolation across the four poses (04:58–05:21)

1. Hover over the Dope Sheet and press A to select the four key columns.
2. Press T to open Set Keyframe Interpolation and choose Linear. Play the bounce or step through one vertical segment to compare frame-to-frame distances.

Original frame at 315.000 s.

Linear is highlighted in the interpolation menu before confirmation.

Linear produces a constant rate of change within each segment. Different distances and time spans can give different speeds from segment to segment.

**Check.** The four poses stay at their existing times. Within one vertical segment, successive frames show evenly spaced positions.

If only one segment changes, verify that all four columns were selected before confirming Linear.

## 18. Hold each pose with Constant interpolation (05:22–05:36)

1. Select all four key columns, press T, and choose Constant.
2. Scrub between the contact, rebound, and landing keys. Compare the pose at frame 13 with the pose at 19, then advance to the next key at 20.

Original frame at 330.000 s.

At frame 13 the ball holds the preceding ground pose and the editor shows hold lines.

Constant keeps the current keyed value until the next key takes effect. The lesson relates that behavior to reviewing key poses and to stop-motion timing.

**Check.** The ball is grounded at frames 12–13, holds the airborne rebound at frame 19, and jumps to the landing pose when frame 20 is reached.

If the ball glides through the interval, select the entire Location column set and apply Constant again.

## 19. Expand Ball.Root and filter its Location channels (05:37–06:06)

1. Expand ball_rigAction and then Ball.Root in the Dope Sheet. Find X Location (Ball.Root), Y Location (Ball.Root), and Z Location (Ball.Root).
2. Use Only Show Selected to limit visible channels to eligible selections. Recommended practice: compare the channel list with the control selected and deselected, and test Show Hidden separately if you need hidden channels.
3. Look for View → Sync Visible Range if you want time-based editors to share a visible range. Leave it off to frame the upper editor independently in the next step.

Original frame at 360.000 s.

The expanded Ball.Root channels and the Only Show Selected tooltip are visible in the upper editor.

Each component can be edited separately. The later ball view shows an intermediate position and loses the Constant hold lines. The exact replacement interpolation and the effect of the hidden-object toggle are unresolved in this segment.

**Check.** The three Location channel rows appear whenever Ball.Root passes the active editor filters. The four existing key columns remain available.

If only Summary appears, select Ball.Root or turn off Only Show Selected in that editor, then expand the action rows.

## 20. Frame the four key columns in the active Dope Sheet (06:06–06:16)

1. Hover over the upper Dope Sheet and press Home to run Frame All after panning or zooming away from the keys.
2. Check that the four Ball.Root key times fit in the editor.

Original frame at 375.000 s.

The upper editor fits all four columns while the lower editor retains its wider view.

Frame All changes the editor view and leaves keys at their existing frames.

**Check.** The upper Dope Sheet shows frames 1, 10, 15, and 20 together, with the playhead still at 22 in the recorded scene.

If a different area reframes, return the pointer to the upper Dope Sheet and repeat Home.

## 21. Expose Location sliders and inspect extrema (06:17–06:35)

1. In the Dope Sheet, choose View → Show Sliders and read the evaluated Location values at the playhead.
2. Recommended practice: enable View → Show Curve Extremes and look for directional markers at qualifying peaks and troughs.

Original frame at 390.000 s.

Show Sliders is checked and the current Location values are visible beside their channel rows.

The sliders read the values at the current frame. The attached view shows Show Curve Extremes unchecked, so the marker appearance is a practice check.

**Check.** The three Location readouts appear beside their rows. Enabling the extrema option lets you inspect qualifying keys for local peaks and troughs.

If the sliders are hidden after enabling the option, widen the channel list and expand Ball.Root.

## 22. Compare key columns with F-Curves (06:36–07:00)

1. Hover over the upper Dope Sheet and use Ctrl+Tab to switch it to the Graph Editor. Keep the lower Dope Sheet open for comparison.
2. Select Ball.Root in the 3D Viewport so its curves pass Only Show Selected. Compare the same four times in the two editors and inspect the active F-Curve sidebar.

Original frame at 405.000 s.

The Graph Editor and Dope Sheet show the same action, with a key and its handles described in the sidebar.

The Dope Sheet shows key timing. The Graph Editor plots time horizontally and property value vertically, so you can also see how each value changes between keys.

**Check.** Both editors show the four key times. The Graph Editor also displays the Location curves and active-key fields.

If the Graph Editor is empty, select the pose control or check its channel filters.

## 23. Restore smooth handles and compare tangent types (07:01–07:17)

1. Set the playhead to frame 1. In the Graph Editor, select the keys with A and use V → Auto Clamped in Set Keyframe Handle Type. For the smooth comparison, verify that Interpolation reads Bézier.
2. Recommended practice: compare Vector on a test key, then undo it before continuing with the smooth curve.

Original frame at 424.000 s.

Auto Clamped is highlighted and the Y Location starting key shows horizontal handles.

A handle type controls the tangent of a Bézier segment. The later live transform shows Aligned handles while the caption discusses Vector. A committed Vector result is unresolved in that shot.

**Check.** The starting Y Location key sits at its crest with horizontal Auto Clamped handles in the smooth comparison.

If the segments still look stepped, check Interpolation as well as the handle type and restore Bézier for the smooth baseline.

## 24. Frame the graph and identify the channel carrying the bounce (07:18–07:43)

1. Hover over the Graph Editor and press Home to frame the curves. Expand Ball.Root in the channel list.
2. Find X Location (Ball.Root) in red, Y Location (Ball.Root) in green, and Z Location (Ball.Root) in blue. Follow the changing green curve in the recorded rig. Recommended check on a substitute: move your control vertically and identify which Location channel changes.

Original frame at 450.000 s.

The green Y Location curve carries the bounce while the red and blue Location curves are flat.

The narration calls the vertical movement Z. The changing plotted channel is the pose bone’s Y Location. The bone’s mapping to world axes remains unverified.

**Check.** You can identify the initial fall, rebound, and second fall on the changing channel and see all four key times together.

If the green curve is absent, expand Ball.Root and check whether its Y Location curve is hidden.

## 25. Select a channel and test graph transforms (07:44–08:01)

1. Select the curve and keys you want to edit. Recommended practice: use Channel → Hide Unselected to isolate the curve, and reveal the other channels after the test. The exact isolation command used in the recording is unresolved.
2. Try G to move, R to rotate, and S to scale selected graph elements. For a value-only test, move a key vertically in the graph. Cancel or undo as needed to return to the baseline.

Original frame at 465.000 s.

An in-progress vertical move lowers the frame-15 Y Location key while its frame stays fixed.

Moving horizontally changes the key’s time. Moving vertically changes the keyed property value. The recorded transform readouts are previews.

**Check.** You can lower the rebound value on Y Location without retiming the key, then restore its original position for the next comparison.

If a neighboring curve changes, cancel the edit and select only the intended channel and key.

## 26. Reshape the rebound with a single Bézier handle (08:02–08:16)

1. On the green curve, select the frame-15 rebound key to identify its center point and two side handles.
2. Select the outgoing handle and move it to change the start of the descent. For independent handle movement in a practice copy, use V → Free. Undo the trial after comparing the shapes.

Original frame at 495.000 s.

The outgoing handle is pulled above the selected rebound, creating an overshoot immediately to its right.

The center point fixes the key’s time and value. Moving its handle can reshape the segment or make it overshoot while the center stays in place.

**Check.** You can alter the outgoing slope while keeping the frame-15 center key fixed.

If the entire key moves, cancel and select the handle point itself. Use a zoomed view to distinguish it from the center.

## 27. Compare a stepped F-Curve with the smooth bounce (08:17–08:31)

1. Recommended reconstruction of the narrated comparison: select the Y Location keys and choose Constant from the Graph Editor’s Interpolation Mode controls. Inspect the horizontal holds and jumps at frames 10, 15, and 20.
2. Undo the comparison or restore Bézier with Auto Clamped handles to recover the smooth baseline before adding Noise.

Original frame at 510.000 s.

The smooth bounce is visible again, with horizontal handles at the rebound.

The narration describes a staircase. The corresponding footage shows curved segments and a handle-type menu. The displayed return to the smooth curve is clear, and the exact restore command is unresolved.

**Check.** Constant holds values between keys during the practice comparison. The restored baseline has curved segments through the four original key times.

If the curve stays rounded during the stepped test, choose Constant under interpolation. Vector is a handle type.

## 28. Add a Noise modifier to the bounce curve (08:32–08:45)

1. Select Y Location (Ball.Root), open the Graph Editor Sidebar, and select its Modifiers tab. If the Sidebar is closed, use View → Sidebar or N in the default keymap.
2. Choose Add Modifier → Noise and inspect the curve with Scale and Strength both at 1.000.

Original frame at 525.000 s.

Noise adds oscillations to the green bounce curve, including before and after the keyed interval.

An F-Curve modifier changes the evaluated motion while keeping the four key times visible. The caption mentions End while opening the Sidebar, and the actual keypress is unresolved.

**Check.** One enabled Noise modifier appears on the green curve, and the bounce remains recognizable beneath the oscillations.

If a flat Location curve starts oscillating, remove Noise from that channel and add it to the changing bounce curve.

## 29. Tune Noise and restrict it to a short interval (08:46–08:56)

1. Compare the initial Noise with the sampled Scale of −0.600 and Strength around 2.000. Strength is being adjusted in the first shot and then reads 1.900.
2. Use the panel labels Offset and Phase to test a timing shift and a different pattern independently. The caption’s term ‘Move’ has no corresponding visible field.
3. For the recorded range comparison, set Offset to −8.100, enable Restrict Frame Range, and compare the graph when the interval ends at frame 0. Recommended for your own motion: choose a range that overlaps the frames where you want the effect and tune Scale and Strength to your asset.

Original frame at 534.500 s.

The restricted Noise appears before frame 0 and the bounce curve is smooth after it.

Scale affects the spacing of the noise features and Strength affects how far they displace the curve. Restrict Frame Range confines the effect to the chosen interval. The displayed Start is being adjusted.

**Check.** With the restriction off, the graph visibly oscillates across the bounce. With the demonstrated restriction on, the visible bounce from frame 1 onward is smooth.

If the bounce still oscillates after frame 0, check that Restrict Frame Range is enabled on its active Noise modifier and confirm End.

## 30. Bake subdivision into an editable rounded cube (08:57–09:18)

1. Start a separate exercise with a default cube. In Object Mode, press Ctrl+3 in the 3D Viewport to add level-3 Subdivision Surface.
2. In Modifier Properties, open the subdivision modifier’s menu and choose Apply before creating the Shape Keys.

Original frame at 555.000 s.

Cube.001 is round with Catmull-Clark Subdivision and Levels Viewport set to 3.

Applying subdivision makes the subdivided geometry available for editing as the base of the morph. The Apply instruction appears here and the resulting dense mesh is visible during the later shape edit.

**Check.** The cube stays rounded after the modifier is applied, and its dense mesh is available in Edit Mode.

If Apply is unavailable, return to Object Mode and check that the cube is selected.

## 31. Store Basis and create a relative Shape Key (09:19–09:36)

1. Open Object Data Properties and expand Shape Keys. Click the plus button once to store Basis and again to add the first target.
2. Keep Relative enabled. Select Key 1 and set its Value to 1.000 before editing. The narration suggests the optional name K1. The demonstrated row is named Key 1.

Original frame at 575.700 s.

Basis and the new Key 1 are visible. The new key still reads 0.000 in this shot, before its full-influence edit.

Basis stores the undeformed mesh. A newly created relative key starts with the same shape, so changing its Value becomes visible once you edit its vertices.

**Check.** The Shape Keys list contains Basis and a selected Key 1 with Value ready to set for editing.

If the list contains only Basis, click the plus button again and select the new row.

## 32. Sculpt a tall target and a separate wider target (09:37–09:56)

1. With Key 1 selected at Value 1.000, press Tab to enter Edit Mode. Select vertices near the top, enable Proportional Editing with O, and move the selection mostly upward with Smooth falloff. Adjust the influence until the silhouette is tall and tapered.
2. Return to Object Mode and vary Key 1’s Value to compare the result with Basis. To try the second deformation, set the first key to zero for comparison, add Key 2, and reshape a side region to create a wider silhouette.

Original frame at 585.000 s.

The proportional editing circle and the raised top are visible during the Key 1 edit.

Each relative key stores a shape change on the same mesh. The move readout is a live sample. Choose the displacement and radius according to the size of your practice mesh.

**Check.** With the other key at zero, moving Key 1 from 0 to 1 changes a rounded base into a tall target. Key 2 provides a separate widening change.

If the rounded base itself changes, check that a target key was active during editing. Undo the base edit before trying again.

## 33. Animate Shape Key Value and play the morph (09:56–10:16)

1. Continue with your shaped mesh. At a start frame of your choice, set Key 1 Value to 0.000, hover over the field, and press I.
2. Go to a later frame, set the same Value to 1.000, and press I over the field again. If you want a second morph, key Key 2’s Value separately at the times you choose.
3. Scrub and play the result. Compare the rounded state, the tall Key 1 state, and the combined silhouette when Key 2 also contributes.

Original frame at 615.000 s.

The separate Sphere scene plays a tall Key 1 pose at frame 47, with Key 2 at zero and key diamonds visible.

This cut uses an unsaved Blender 4.5.1 LTS Sphere scene. Its channels are collapsed, so the full per-key schedule and interpolation are unresolved. Use the visible poses as examples and choose your own key timing.

**Check.** The mesh changes silhouette when you scrub. The animation editor shows key diamonds and the Value fields change with time.

If the shape changes only while you drag the slider, hover over Value and insert the key before changing frames.

## 34. Enter the active camera view in a three-cube scene (10:17–10:40)

1. Start a separate scene with three recognizable cubes at different distances. Use the active Camera if one is available. To create one for practice, use Shift+A → Camera and make it the active scene camera.
2. With the pointer in the 3D Viewport, press Numpad 0 to enter Camera Perspective.

Original frame at 639.500 s.

Camera Perspective shows the camera boundary and three textured cubes.

The recording switches to the prepared hom_blender.blend scene. An existing Camera is visible before the camera view. The exact replacement sequence between the views is unresolved.

**Check.** The viewport reads Camera Perspective and you can see how the cubes sit relative to the camera boundary.

If the intended camera does not appear in camera view, check which camera is active for the scene.

## 35. Compose the shot with first-person navigation (10:41–10:55)

1. From Camera Perspective, use Shift plus the grave-accent key to enter first-person navigation. Steer with the mouse. Move forward or backward with W or S, left or right with A or D, and up or down with E or Q.
2. Use the mouse wheel to adjust movement speed. Frame distinct near, middle, and far cubes, then use the displayed Confirm control.

Original frame at 650.500 s.

The navigation footer and key overlay show the movement directions and speed controls.

Moving the viewpoint changes cube placement, overlap, and apparent size. The Jump and Toggle Gravity controls are consistent with Walk Navigation.

**Check.** The camera boundary contains recognizable near, middle, and far cubes in the composition you choose.

If the foreground cube fills too much of the view, slow the navigation and move backward before confirming.

## 36. Compare focal length and camera distance (10:56–11:20)

1. Select Camera and open its Object Data Properties. Under Lens, keep Type set to Perspective and vary Focal Length. Watch how much of the three-cube scene fits in the camera boundary.
2. Recommended perspective comparison: frame one cube at approximately the same size in two shots. Move the camera farther away for the longer focal length and closer for the shorter one, then compare the other cubes’ apparent sizes.

Original frame at 662.500 s.

The Perspective lens shows 108 mm during adjustment.

At a fixed camera position, focal length changes the field of view. Reframing from a different distance changes the apparent near-to-far size relationship. The 20mm and 28mm portrait labels refer to the inset photographs.

**Check.** A longer focal length narrows the view at a fixed position. The distance comparison shows a change in the cubes’ relative apparent sizes.

For the distance test, match the chosen cube’s size in the two shots so the other size differences are easier to compare.

## 37. Focus on the middle cube and compare blur (11:21–11:35)

1. In the three-cube scene, add a floor if needed for the practice comparison. Select Camera, enable Depth of Field in camera Object Data Properties, and set Focus on Object to the middle cube. The recorded middle cube is Cube.
2. Use a camera preview that shows depth of field. Lower F-Stop under Aperture and compare the near, middle, and far cubes.
3. Recommended manual-focus test: clear the focus object and adjust Focus Distance using the middle cube as your visual target.

Original frame at 689.000 s.

At 33 mm, the middle cube is the focus target and the foreground cube is visibly blurred.

The focus object sets the target distance. Lowering F-Stop makes blur easier to see away from that distance. The preview shading mode is unresolved in the footage.

**Check.** Details on the middle cube remain readable while the foreground cube is strongly blurred. The far cube can also soften.

If every cube stays sharp, check the focus target, cube spacing, and whether the current preview displays camera depth of field.

## 38. Load a camera reference and align a cube against it (11:36–11:44)

1. In camera Object Data Properties, enable Background Images, click Add Image, choose Image as the background source, and open a local reference. The demonstration uses House_concept.psd. For practice, choose an image with clear features you can align against.
2. In Camera Perspective, start with Opacity 0.500, Depth Back, and Frame Method Stretch to match the readable sample. Choose the depth order and framing that make your reference and geometry easy to compare.
3. Select a cube and use Scale, Move, and Rotate to line up its silhouette with the reference features. Confirm the transform when you are satisfied with your alignment.

Original frame at 699.500 s.

The camera background panel shows House_concept.psd at half opacity with Depth set to Back.

The background image gives you a guide inside the camera view. The closing shot captures Cube.001 in an active Trackball rotation. The final depth selection, image Scale, and committed cube transform are unresolved.

**Check.** The camera view shows recognizable image features and cube silhouettes together, so you can judge alignment against the guide.

If the reference obscures the cubes, reduce Opacity or choose Depth Back. If the image looks distorted, try another Frame Method suited to your reference.

## Finishing the lesson

Review the cube’s key columns and time display, the ball’s contact and rebound poses, the mesh at each end of its Value range, and the camera framing with the reference visible. Recommended save practice: keep separate working copies for the bounce, morph, and camera exercises so you can revisit each setup. Source attribution: B471 English original, lesson 8.

Source: B471 English original, lesson 8 (local original)

## Source check and lesson connections

At 02:26 the title bar names `Ball_rig.blend`. This standalone instructor project is absent from the distributed chapter folder. The three supplied exercises each contain the collection `Ball_Rig` and an armature object `ball_rig`. At 03:22 the blue playhead reads 15 while the caption says 50. The lower bounce apex belongs at frame 15 in the on-screen example. At 03:33–03:38, the floor pose is duplicated from frame 10 to frame 20. Observe the sharp ground contacts and smooth apex when checking handle types.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
