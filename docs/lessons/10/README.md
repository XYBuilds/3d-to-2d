# Squash and Stretch on a Stepped Bouncing-Ball Course

B471 English original · `10.mp4` · 539.03 s · [Extraction receipt](run.json)

Block a ball’s travel across staggered platforms, then shape its silhouette to show incoming speed, impact, push-off, and recovery. Use the Graph Editor to refine timing and orthographic views to check each landing in height and depth.

Original frame at 530.000 s.

The wide playback view shows an orange ball in flight among offset white platforms, with trajectory guides tracing the route. The finished motion starts with a drop onto the tallest platform, continues through diagonal bounces that get shorter, and ends with a small settling move. Close playback views show a tilted stretch on approach, a broad squash where the ball meets the platform, and a rounder silhouette near a rebound apex. The late review range is 1–104. The last keyed pose and the duration of any hold remain unspecified.

## You will need

The demonstration shows Blender 3.5.0. Execution in Blender 4.1 and 5.1.2 is untested. In either version, confirm the equivalent Grease Pencil drawing and editing controls, pose-location keying, and transform reset behavior before transferring the workflow to your rig.

**Starting scene.** Open the B471 exercise `配套素材/素材/Chapter 1 Base/Home_work/1_squash_Stretch_bouncing_ball_different.blend` and save a working copy. At 00:06 the instructor refers to the earlier forward bounce while the title bar names this stepped scene. The distributed file contains the `ball_rig` armature in `Ball_Rig`, a ball, floor, camera, lights, and seven platform meshes. It has no saved action. You can begin at the route-planning section around 01:23. [How the three exercises relate](../chapter-01.md#which-scene-should-i-open)

In a different scene, provide a travel control equivalent to `Ball.Root` and deformation controls equivalent to `Ball.Top` and `Ball.Bot`. Identify each control’s local axes, shape response and neutral pose before keying. Choose the platform heights and landing order for your own shot.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Travel and deformation controls | Ball.Root carries travel. Ball.Top and Ball.Bot shape the upper and lower silhouette. |
| Opening travel block-in | Visible key columns at Blender frames 1, 10, and 20. The English instruction announces 0, 10, and 20. The revised entrance later shows keys at 1, 16, and 25. |
| Scene range during setup and review | The range begins at 1–47. End reaches 180 during setup, with later snapshots showing 104 and 162 during blocking, 90 and 100 during the positional pass, and 104 during late review. These are observed scene-range snapshots. |
| Grease Pencil drawing sample | Pencil, Black.001, Radius 20 px, Strength 0.600, Layer GP_Layer. |
| Contact curve controls | The Graph Editor callout names V, Vector, and Auto Clamped. The exact channel and handle-side selections are unresolved. |
| Deformation review landmarks | Early pass shows stretch around 15–16 and squash at 17. Later review shows stretch at 14, squash at 16, and a rounder silhouette at 23. Other visible contact references include 50, 65, and 82. |
| Late positional key columns | 90, 92, and 94 appear during the settling pass. The last key and the beginning of a constant hold are unspecified. |

## 1. Prepare the ball rig for a new action (00:00–00:26)

1. At the opening of the recording, the Animation workspace shows ball_rigAction under Object Transforms in Object Mode. Check whether your own working copy has an action.
2. If you reused an animated scene, preserve the existing action in a separate copy and clear its influence on the multilevel exercise. The supplied stepped file already opens with no saved action.
3. Return to Object Mode and scrub the old range to verify that the earlier motion no longer drives the rig.

Original frame at 25.000 s.

At Blender frame 29, Ball.Top is active in Pose Mode and the Graph Editor shows no visible curves for the current selection.

The earlier bounce used the armature object’s transforms. The new sequence uses pose controls. An empty editor after changing mode and selection is insufficient to verify that the old Action was cleared.

**Check.** The orange ball and its rig remain available on the floor, and the earlier animation no longer drives the working copy.

If the ball still moves on the old route, inspect Object Transforms with the armature selected in Object Mode.

## 2. Build staggered landing platforms from cubes (00:26–00:47)

1. If your course is empty, add a cube from Add > Mesh. Use Shift+D to duplicate it and resize copies along Z to create different heights.
2. Offset the blocks across the floor and in depth. Provide a tall starting block, a broad first lower landing, and smaller exposed tops for the later hops.
3. Recommendation for a substitute course: choose dimensions and spacing that leave room for the ball on each landing and give the arcs clearance past the block edges.

Original frame at 47.000 s.

An angled view shows the tall support, broad platforms, and smaller steps with Cube.005 selected.

The blocks establish the heights and directions the flight path needs to connect. The source does not establish the exact dimensions. The distributed exercise has seven platform meshes, Cube through Cube.006.

**Check.** The platform tops are distinct, accessible, and offset in both elevation and depth.

Inspect the block footprints from above if two platforms appear to overlap in the angled view.

## 3. Light the course so the landing faces are readable (00:47–00:56)

1. Use the prepared lighting if the block tops and sides are already easy to distinguish. If you assembled the course, position a supplementary light while inspecting the blocks from an angle.
2. Recommendation for your scene: set the light’s position and strength by how clearly the platform edges read.

Original frame at 52.000 s.

Light.001 is selected during a move with global Z locked.

The lighting pass makes the landing surfaces easier to read while staging and reviewing contact. The shown move leaves the light type, power, and final coordinates unspecified.

**Check.** Each landing face is easy to distinguish from the sides of its block.

If neighboring faces blend together, reposition the supplementary light and recheck the same view.

## 4. Seat the ball on the tallest platform (00:56–01:17)

1. Use Top Orthographic to move ball_rig over the launch platform footprint.
2. Check the placement in Front Orthographic and adjust the height until the ball’s underside visually meets the top edge. Check both views again to confirm the ball is supported in depth.

Original frame at 75.000 s.

Front Orthographic shows the orange ball seated visually on the launch block with Ball.Top active.

The overhead view locates the footprint and the front view checks the height. The rig’s final placement depends on the geometry of your course.

**Check.** The ball visually meets the upper surface and sits within the platform footprint.

If the front view looks right but the ball overhangs, correct its horizontal placement from above and check the height again.

## 5. Extend the scene range for the longer bounce (01:17–01:28)

1. Return to the Animation workspace at Blender frame 1 and inspect the launch placement with Ball.Root active.
2. Increase the scene End value to allow room for the sequence. Use 180 to match this setup view, or choose a provisional range that fits the planned route.

Original frame at 81.000 s.

At frame 1, Ball.Root is active and the scene range is Start 1, End 180.

End sets the scene’s playback limit. At this stage it gives room to block the route, and the range is revised during later passes.

**Check.** The launch remains visible at frame 1 and the timeline extends past the earlier End of 47.

If the timeline still ends at 47, edit the scene End field instead of moving the playhead.

## 6. Sketch the bounce route with Grease Pencil (01:28–02:04)

1. Use a Grease Pencil object in Draw Mode. In Front Orthographic, sketch the opening arc from the staged ball up and then down toward the broad lower platform.
2. Draw continuing arcs between the later exposed tops. Orbit to see which surfaces the strokes approach. Recommendation for your scene: check the intended landing points from above to resolve depth.

Original frame at 115.000 s.

The angled view shows successive guide arcs across the white platforms and lower ledges.

The strokes give you visual targets for the airborne poses and the landing poses. Their exact depth and some later endpoints are unresolved in the angled sample.

**Check.** The opening arc reaches the broad platform in elevation and the later arcs identify the intended transfers.

If a line looks aligned only in the front view, inspect its endpoint from above and adjust the guide to the target footprint.

## 7. Refine a guide arc between offset blocks (02:04–02:09)

1. Select the points of the Grease Pencil arc that need to move and adjust them with proportional editing and Smooth falloff.
2. Recommendation for your scene: size the influence to cover the intended section, then check that the adjusted endpoints still line up with the platform tops.

Original frame at 125.000 s.

A circular proportional-edit influence surrounds the selected Grease Pencil arc during the move.

A proportional move adjusts the arc as a group while preserving a smooth transition into the neighboring stroke points.

**Check.** The guide forms a continuous arch with its endpoints near the intended surfaces in both height and depth.

Reduce the influence if the move distorts an adjacent part of the route.

## 8. Enter Pose Mode and identify the active action (02:09–02:58)

1. Select the armature and use Ctrl+Tab or the mode selector to enter Pose Mode. Keep the opening guide in view.
2. Inspect the action and selected control group in the Graph Editor and Dope Sheet. Note the announced frames 0, 10, and 20 as the initial timing plan and verify the actual travel keys in the next step.

Original frame at 165.000 s.

In the Animation workspace, ball_rigAction.001 and Ball.Top are visible while the ball is at the start of the guide.

The editors show the channels belonging to the selected pose control. The visible Ball.Top group identifies a deformation control, and the collapsed rows leave its exact keyed properties unresolved.

**Check.** Pose Mode is active and the pose Action and selected control group are easy to identify while viewing the launch.

If only Summary is visible, select the intended pose control and check the editors’ channel filters and group expansion.

## 9. Block and verify the opening flight on Ball.Root (02:58–03:17)

1. Use Ball.Root to block the first flight. For the working rig, key a launch on the tall block, an airborne pose on the opening arc, and an arrival at the broad platform.
2. Use the visible key columns at frames 1, 10, and 20 as the timing landmarks for this pass. At frame 20, check the footprint in Top Orthographic and the underside against the platform edge in Front Orthographic.

Original frame at 195.000 s.

At Blender frame 20, the front view shows the ball’s lower silhouette reaching the broad platform edge.

The Dope Sheet resolves the difference between the announced opening frame and the visible key. The two orthographic views establish the landing in height and depth. Exact pose values and opening interpolation are unresolved.

**Check.** The three opening poses move the ball from the tall block, through the first arc, to the broad lower platform.

If the ball meets the edge in Front Orthographic but misses the landing from above, adjust Ball.Root horizontally and check the height again.

## 10. Place the next rise and diagonal travel (03:17–03:37)

1. At frame 30, move Ball.Root up and forward toward the next guide arc and key the pose. Continue toward the offset receiving block with the next root pose at frame 40 during this pass.
2. Check the ball’s clearance from an elevation or oblique view and use Top Orthographic to place it across the course. Recommendation for your scene: choose the root offsets to match the receiving block’s footprint.

Original frame at 210.000 s.

Top Orthographic shows the guide turning into a diagonal and the Dope Sheet showing a frame 40 key column.

This leg changes depth as well as height. A pose placed from a single projection can appear above the right block while missing its top face in the other view.

**Check.** The root rises after the first lower contact and passes over the next platform footprint with clearance.

If the ball approaches the wrong corner, hold its height while adjusting the horizontal placement from above.

## 11. Sharpen the contact transition and retime the rebound (03:37–03:53)

1. Scrub the approach against the receiving block and inspect the corresponding keys in the Graph Editor. Use V to access handle types. Try Vector where a sharper reversal is needed and Auto Clamped for a smooth turn.
2. Play through the change and track the key columns in the Dope Sheet. Use 25 and 35 as the displayed timing landmarks for this retimed pass.

Original frame at 225.000 s.

The ball is at the smaller block in the oblique view and the on-screen callout names Vector and Auto Clamped.

The contact should reverse the relevant motion component promptly while the airborne arc turns smoothly. The exact edited channels and handle sides are unresolved.

**Check.** The ball carries speed into contact and rebounds promptly without a visible pause at the surface.

If a handle edit creates a jump or overshoot, inspect the relevant expanded location curve and adjust that transition before repeating the change on later contacts.

## 12. Key progressively shorter bounces down the course (03:53–04:27)

1. Place successive rises and contacts with Ball.Root. Shorten the arcs in height, distance, and time as the route reaches the lower steps. Check Top Orthographic for the footprint and Front Orthographic or Right Orthographic for height.
2. At each intended pose, move Ball.Root and record Location. At the demonstrated frame 63, use the highlighted Location entry in the Insert Keyframe Menu as the reference for the operation, then verify the resulting column in your Dope Sheet.
3. Review each approach and departure in the Graph Editor. Choose the lower-jump contact timings and handles for your course where the demonstrated final settings are unresolved.

Original frame at 260.000 s.

At frame 63 with Ball.Root active, the Insert Keyframe Menu highlights Location.

A pass can show the ball at a scrubbed or newly posed frame before a matching key column is visible. Keep the playhead and key columns distinct when reading the intermediate timing.

**Check.** The later hops get shorter and each intended contact reaches a distinct landing surface.

If a posed frame has no matching key column, verify the selected control and record Location before moving on.

## 13. Fit the block tops to the keyed landings (04:27–04:46)

1. Scrub a lower contact and inspect whether the ball meets the intended top face. Select the receiving block and edit its mesh where the landing calls for a slope. The demonstrated example uses Cube.003 in Edit Mode.
2. Return to Object Mode and check the ball and the top from an oblique angle. Recommendation for your scene: choose a slope that fits the arrival and departure and recheck surface clearance.

Original frame at 280.000 s.

At frame 67, the selected Cube.003 has a sloped visible top beneath the ball.

The edit adapts the receiving surface to the keyed motion. The slope is assessed in the mesh, since the armature and block transform panels give no slope measurement.

**Check.** The receiving face meets the contact pose and gives the incoming and outgoing arcs clearance.

If the pose sits above the face or cuts into it, scrub the adjacent frames and adjust the mesh against the actual contact position.

## 14. Revise the entrance to drop onto the tallest platform (04:46–05:03)

1. Move the frame 1 Ball.Root release above the tallest platform. Set up the drop and preserve the outgoing arc into the rest of the course.
2. Use frame 16 as the first-contact timing landmark and frame 25 as the next opening key landmark in this pass. Recommendation for your scene: choose the release height by how the drop reads during playback.

Original frame at 300.000 s.

The revised frame 1 playback pose suspends the ball well above the tallest platform.

The high release gives the first impact a visible fall before the smaller bounces. The stored release offset is unspecified.

**Check.** The ball drops onto the top of the tallest block, then rebounds into the established course.

If the revised descent misses the tall block, check the frame 16 footprint and elevation before changing the rest of the route.

## 15. Add a small settling move at the end of the route (05:03–05:13)

1. After the last hop, add a small finishing displacement and leave a stable pose at the foot of the course. Use the displayed late columns at 90, 92, and 94 and the scene End of 100 as references for this pass.
2. Scrub the late poses and inspect the Action to find where motion actually stops. Recommendation for your scene: keep the finishing displacement small relative to the preceding hop.

Original frame at 307.000 s.

The Dope Sheet shows late key columns at 90, 92, and 94, with the scene End set to 100.

The small displacement lets the positional pass settle before the silhouette review. The sampled late keys do not establish the start or duration of a hold.

**Check.** The last small move resolves into a stable pose at the bottom of the course.

If the ball drifts during the intended hold, scrub the final frames and inspect the location curves for remaining motion.

## 16. Shape the first impact with an incoming stretch and squash (05:13–05:38)

1. Use Ball.Top and Ball.Bot to elongate the ball along its incoming direction. At frame 15, inspect the stretch and the clearance above the tall platform in Front Orthographic.
2. At frame 16, check where the lower silhouette reaches the platform. Reset selected positional offsets where needed with Pose > Clear Transform > Location (Alt G), then shape and key the intended control locations.
3. At frame 17 in this early pass, make the silhouette wider and flatter. Check the underside against the top edge. Recommendation for your scene: adjust the compression or its timing if a visible gap remains.

Original frame at 335.000 s.

At frame 17 the ball is wider and flatter, with a small apparent gap above the top edge in the front view.

The incoming elongation follows the travel direction and the compression makes the impact read at the surface. The later playback review shows a compressed pose at frame 16.

**Check.** A clear stretch-to-squash transition that reads against the top of the tall block.

If the squash hangs above the block, fit the lower silhouette to the surface and recheck the neighboring frames for penetration.

## 17. Restore a rounder shape near the first rebound high pose (05:38–05:49)

1. At frame 25, inspect the stretched rebound pose with Ball.Top and Ball.Bot available. Use Pose > Clear Transform to return the relevant deformation toward neutral. Choose Location if the offset is positional.
2. Key the intended recovery pose on the deformation controls and confirm Ball.Root still follows the outgoing arc.

Original frame at 345.000 s.

The frame 25 view shows the elongated rebound and the open Clear Transform submenu.

A rounder high pose gives the next stretch a clearer silhouette change. The frame 25 menu leaves the specific reset and its result unresolved.

**Check.** The ball recovers toward round near the high pose while continuing along the root trajectory.

If resetting the controls displaces the whole ball, check which controls were selected and which channels carry travel.

## 18. Aim the stretch along the diagonal flight (05:49–06:04)

1. Use Top Orthographic to read the route’s direction at frame 40. Adjust the upper and lower deformation controls so the long axis follows the flight in plan.
2. Use Front Orthographic to compare the tilted frame 46 pose with the near-round frame 47 sample. Recommendation for your scene: judge the elongated pose from both views and choose the offsets using your rig’s local axes and deformation response.

Original frame at 360.000 s.

At frame 46, the tilted ball is airborne beside a smaller block, with Ball.Top active in Front Orthographic.

The route changes in depth along this leg. Reviewing both projections helps align the stretch with the three-dimensional direction of travel.

**Check.** The elongated silhouette follows the guide in plan and elevation, and neighboring poses recover toward round.

If the stretch looks aligned only from the front, adjust the horizontal component while checking the overhead guide.

## 19. Review the first contact and repeat its deformation pattern (06:04–06:16)

1. Scrub in Blender frame order and compare the tall tilted approach at 14, the broad squash at 16, and the rounder profile near the rebound apex at 23.
2. Apply that pattern to later landings. Recommendation for your scene: shape a brief stretch along the departure to make the ball push away from the face, then tune the strength and timing in playback.

Original frame at 365.000 s.

In the later review, frame 16 shows a broad squash meeting the top of the narrow platform.

This pass shows a clearer surface fit than the earlier frame 17 sample. The rounded apex establishes a neutral reference for the next approach.

**Check.** The ball flattens on touch, leaves with a readable push, and recovers a rounder profile near the apex.

If the ball stays compressed through the rise, check the neutral recovery pose and the keys leading into it.

## 20. Refine the approach and landing around frames 48–50 (06:21–06:36)

1. Compare frame 48’s rounder airborne pose, frame 49’s longer tilted approach, and the frame 50 landing. Inspect the underside against the block top in both front and oblique views.
2. Use the frame 50 global Z move as a reference for testing a lower Ball.Top position. Recommendation for your scene: set the amount by the silhouette and the contact instead of copying the live delta.
3. Replay the transition. Inspect the affected keys before removing or restoring any edit. The narration leaves the exact key changes and additional fall detail unspecified.

Original frame at 385.000 s.

At frame 50, Ball.Top is being moved along global Z while the ball appears wider at the block top.

The two frame 50 samples capture different contact shapes during revision. Compare how each reads over neighboring frames before committing the shape.

**Check.** The ball lengthens into the approach, meets the block with a readable silhouette, and changes shape smoothly through the adjacent frames.

If a pose change pops during playback, scrub frames 48–50 and identify which control changes abruptly before revising its keys.

## 21. Review a long diagonal stretch and record the next pose (06:44–07:01)

1. Inspect the strong frame 55 stretch in the oblique view. Compare the ball’s long axis with the guide and check how the two deformation controls shape it.
2. At the next pose, select the intended control and use Location in the Insert Keyframe Menu when recording translation. Verify the key in the Dope Sheet after confirming it in your scene.

Original frame at 405.000 s.

Frame 55 shows a strong diagonal stretch in User Orthographic with Ball.Bot active.

Direction comes from the shape and the route together. The open keying menu at frame 56 identifies the available option and leaves the insertion outcome unresolved.

**Check.** The elongated silhouette follows the apparent direction of travel and the intended control has a Location key at the intended frame.

If a key appears on the wrong control or frame, verify the active control and playhead before inserting again.

## 22. Compress the ball against the lower ledge (07:09–07:11)

1. Inspect frame 65 from Right Orthographic with Ball.Top active. Move the upper deformation control until the silhouette compresses against the ledge top.
2. Recommendation for your scene: set the actual offsets by the visible contact and scrub the neighboring frames to test clearance.

Original frame at 430.000 s.

At frame 65 in Right Orthographic, the ball is broadly compressed against the small ledge during a Ball.Top move.

The live translation values describe the edit in progress. The rig’s final keyed control values remain unspecified.

**Check.** The ball reads as squashed on the ledge and clears its edge on arrival and release.

If only one side visibly meets the ledge, check a second view and adjust the pose to the slope and depth of the face.

## 23. Check shape recovery near the finish (07:34–07:36)

1. Inspect the close view at frame 90 for a recovered, nearly round silhouette near the low platform.
2. Scrub the final section in your working Action and check how the recovered shape settles into the finish. Identify the actual last key and any hold from the curves.

Original frame at 455.000 s.

Right Orthographic shows the near-round ball by the low platform at frame 90.

The close view shows the shape late in the route. The Dope Sheet displays Summary only, so this capture leaves the last key and hold timing unresolved.

**Check.** The ball returns toward round on the low section and settles with a stable silhouette.

If late motion looks stationary but the silhouette changes, inspect the deformation channels alongside the root keys.

## 24. Revisit Location keying and compare the frame-50 contact (07:59–08:12)

1. At frame 55, inspect Location in the Insert Keyframe Menu with Ball.Top active. Verify the intended control’s key in the Dope Sheet if you apply the option.
2. Return to frame 50 and compare the later widened silhouette with the earlier taller version. Inspect how the lower edge meets the raised block and scrub the nearby frames.

Original frame at 490.000 s.

The later oblique view of frame 50 shows a widened, tilted ball meeting the raised platform.

Revisiting the landing after playback checks whether the deformation works in motion. The late scene range of 1–104 gives room to review the end of the sequence, with the last key still unspecified.

**Check.** The ball widens at the contact and the landing surface remains clearly readable in the oblique view.

If the oblique view hides the underside, orbit to a clearer angle and confirm the same pose in an orthographic view.

## 25. Check the lower contact in the context of the full course (08:14–08:26)

1. Inspect the wide frame 82 view to locate the lower landing and check its squash relative to the taller entrance and the rest of the route.
2. Orbit toward an overhead view to inspect the offset block footprints. Scrub the crossing in your scene to check that the ball passes over the intended top face in depth.

Original frame at 495.000 s.

At frame 82, the wide view locates the squashed ball on a low ledge within the stepped course.

The wide view reveals the scale of the lower impact relative to the whole route. The overhead angle makes it easier to judge which footprint the ball crosses.

**Check.** The low landing reads clearly in the course overview and the ball’s path aligns with the receiving surface in plan.

If the ball appears to land correctly in the wide view but misses the ledge overhead, revisit its horizontal Ball.Root position.

## 26. Review the whole bounce in wide viewport playback (08:44–08:59)

1. Play the full sequence in a wide oblique view that keeps the orange ball, tall entrance blocks, intermediate ledges, and lower platforms visible. Check how the arcs shorten and how the landing silhouettes read at playback speed.
2. Use an elevated view to check travel in depth. Scrub any unclear landing from the side and confirm the finish directly in the Action before saving your working copy.

Original frame at 525.000 s.

The elevated overview shows the orange ball low on the course, with the offset platform tops and several guide arcs visible.

The wide views let you judge the route and rhythm as a whole. The closing image shows a midcourse pose at an unspecified Blender frame, so use the working timeline to locate the actual end pose.

**Check.** The route reads as a continuous drop and series of shortening bounces, with clear contacts, shape recovery, and a stable finish.

If a bounce is hard to read during playback, isolate it in the timeline and compare the incoming stretch, contact squash, recovery, and platform alignment.

## Finishing the lesson

Save a working copy with the travel Action, deformation controls, course meshes, and trajectory guide available for editing. Replay the full sequence from a wide oblique angle, then scrub the contacts from above and in elevation. Check the final keys directly in the Action to establish when the ball comes to rest. Source: B471 English original, lesson 10.

Source: B471 English original, lesson 10 (local original)

## Source check and lesson connections

At 00:06 the narrator refers back to a forward bounce while the open file already bears the stepped exercise filename. At 00:59 the supplied platforms and ball explain why the learner can start from the exercise directly. The title bar at 06:40 still names the stepped file. The rig is stretched diagonally toward the next contact, and a flattened pose appears at 07:55. At 08:45 the shot has widened to show the full route. Use the supplied stepped scene to create your own action. Its playback range of 1–120 at 24 fps is a property of the supplied file, and the demonstrated key times are examples.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
