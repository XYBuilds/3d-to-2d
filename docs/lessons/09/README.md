# Bouncing Ball Animation Principles

B471 English original · `9.mp4` · 317.86 s · [Extraction receipt](run.json)

Use a bouncing ball to study timing, spacing, interpolation, squash and stretch, and arcs. Work from a two-ball comparison to three practice bounces, then apply the same way of tracking motion to a tail, a limb, and a character's hand.

Original frame at 245.000 s.

The frame shows the orange ball compressed against the top of the shorter block on the right, with neighboring landing heights and faint bounce guides visible. The practice sequence builds toward three readable motions: a bounce over a fixed point, a bounce that travels forward, and a bounce that lands on surfaces at different heights.

## You will need

The footage shows Blender 3.5.1. Blender 4.1 and 5.1.2 were untested. The editor and menu names below follow the footage where legible. Use the equivalent controls available in your version and on your own rig.

**Starting scene.** The first comparison uses an already animated `timing_spacing.blend` with two orange balls, pose guides and a shared ground line. To reproduce that comparison, use two balls with independently editable vertical motion. The exact instructor scene was absent from the local materials.

For the three practice bounces, open the matching file under the B471 course folder’s `配套素材/素材/Chapter 1 Base/Home_work/`. Use `1_squash_Stretch_bouncing_ball_straight.blend` for a fixed contact point, `1_squash_Stretch_bouncing_ball_go.blend` for forward travel or `1_squash_Stretch_bouncing_ball_different.blend` for steps of different heights. Each supplied scene contains the rig and no saved action. Create the keyframes yourself. The tail and hand studies can be drawn as successive poses. [Exercise-to-scene evidence](../chapter-01.md#which-scene-should-i-open)

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Two-ball comparison, observed Blender frames | The displayed scene range is 1–20. Both balls meet the ground line at 10 and reach the same visible upper height at 20. Their heights differ at 1, 2, 4, and 15. |
| Two-ball handle menu, observed state | Set Keyframe Handle Type shows Vector highlighted at Blender frame 20. The applied handle types and interpolation settings for the two balls are unresolved. |
| Forward bounce, observed playback ranges | The earlier view shows Start 1 and End 47. The later view shows 1–40. These are two observed scene states. |
| In-place bounce, selected Z Location key | Key Frame 20.000, Value 0.148 m, Interpolation Bezier. Left Handle Vector at frame 13.667 and value 3.05 m. Right Handle Vector at frame 21.667 and value 0.889 m. These values describe the selected key. |
| Stepped bounce, observed editing state | The displayed range is 1–162. Ball.Root is selected in Pose Mode and Top Orthographic at Blender frames 20 and 30. At frame 30, Location is highlighted in the Insert Keyframe Menu. The resulting key and the pose bone's exact coordinates are unresolved. |
| Values to choose and test in practice | Choose contact frames, rebound heights, forward travel, and deformation amounts for your ball and layout. Judge squash and stretch in playback. The demonstrated deformation values and the rig control that produces the shapes are unresolved. |

## 1. Identify the animation principles study (00:00–00:32)

1. Use the opening title to orient yourself. Begin the practical comparison with the two-ball diagram that follows.

Original frame at 15.000 s.

The Animation Principles title appears over the opening character montage.

The lesson introduces animation principles through examples that move from ball poses to character motion.

**Check.** You can identify the lesson and move to the two-ball comparison.

If you are following along in Blender, use the prepared two-ball scene or set up the practice equivalent described above.

## 2. Read spacing between successive poses (00:33–00:49)

1. Follow each guide from top to bottom. Use the red arcs to compare the gaps between successive black tick marks.
2. Compare the closely spaced marks near the top of the left guide with its wider gaps lower down and the more uniform gaps on the right.

Original frame at 45.000 s.

The Timing and Spacing diagram compares a changing gap pattern on the left with more uniform gaps on the right.

Timing describes when poses occur. Spacing describes how far a point moves between successive poses. Over equal frame intervals, a wider gap represents greater travel and therefore faster movement.

**Check.** You can point to a short gap and a longer one and explain which represents farther travel over one interval.

Compare neighboring ticks within each guide. The diagram provides a relative comparison, and its frame numbers and distance units are unspecified.

## 3. Compare two falls at the same Blender frames (00:50–01:11)

1. In timing_spacing.blend, use the Timeline to compare both balls at Blender frames 1 and 2. Look at how far the right ball drops between those samples, then compare the left ball's early movement.
2. Inspect frame 10 as the shared contact pose and keep it as a reference for the later rise.
3. Practice recommendation. Give your own pair the same starting, contact, and return poses and key them at matching frames. Compare their heights at the same intermediate frames.

Original frame at 70.000 s.

At Blender frame 2, the right ball is lower than the left in the orthographic camera view.

Both balls can meet the floor at the same frame while covering different distances on the way there. In this demonstration the right ball is already lower at the displayed frame 1. Matching the start poses in your practice scene makes the spacing comparison easier to isolate.

**Check.** You can identify different heights at frames 1 and 2 and the shared ground-line contact at frame 10.

Compare both silhouettes with the same ground line and playhead position. The visible Z field measures ball_rig.001 only.

## 4. Apply the spacing comparison to hand-drawn animation (01:12–01:24)

1. Watch the artist handle the animation sheets. Imagine tracking the same feature on consecutive drawings and compare how far it moves each time.

Original frame at 80.000 s.

An artist handles drawn animation sheets while the caption discusses the number and placement of frames.

The number of drawings determines how many poses are available to describe the action. Their placement determines how much motion each interval conveys.

**Check.** You can explain how placing two drawings closer together or farther apart changes how the motion reads.

Practice recommendation. Track one consistent feature across the drawings so a change in silhouette does not distract from the spacing of that point.

## 5. Follow the in-between poses of a traveling bounce (01:25–01:48)

1. Follow the faint outlines from the high starting area on the left through the rebounds toward the right.
2. The edit first shows the late pose at Blender frame 31 and then returns to the early poses at frames 3 and 4. Compare where the ball sits along the guide in each view.
3. Practice recommendation. Select the animated object or control in your scene, find its key markers, and scrub between two keys to inspect the evaluated poses.

Original frame at 95.000 s.

At Blender frame 4, the ball is elongated diagonally near the start of the forward bounce, with the animation channels and pose guide visible.

Blender evaluates positions between the poses you key. The bounce guides make the sequence easier to read. The footage leaves the source of those outlines unresolved.

**Check.** You can trace the traveling bounce from the high start on the left to the late pose on the right and identify poses that lie between keys.

Check the active frame and selected object before reading transform fields. The early selected rig and the late Sphere view refer to different objects.

## 6. Change interpolation while holding key timing fixed (01:49–02:18)

1. Return to the two-ball comparison. Follow the edit from the different heights at Blender frame 4 to the aligned upper pose at frame 20, then to the different heights during the rise at frame 15.
2. Read Set Keyframe Handle Type at frame 20. Vector is highlighted in the menu. Use that image to locate the handle choices, and treat the applied settings as unresolved.
3. Practice recommendation. On your own pair, key matching starts, contacts, and returns. Try Linear interpolation on one vertical F-Curve and Bezier on the other. Scrub the same intermediate frames and compare both height and distance traveled since the previous frame.

Original frame at 120.000 s.

The two balls align at the upper pose on Blender frame 20. Vector is highlighted in Set Keyframe Handle Type.

Interpolation determines the shape of the motion between keyed poses. Handle types govern the shape of Bezier F-Curve handles. A menu highlight identifies the item under consideration. Confirmation and its effect on the selected keys are unresolved here.

**Check.** You can identify a matching pose and a differing intermediate pose, then reproduce a spacing difference while leaving the practice keys at the same times.

If you cannot see a difference, verify that both curves have matching key times and values, then inspect their shapes between the keys. Check the evaluated heights in the viewport.

## 7. Recognize squash and stretch from the silhouette (02:19–02:28)

1. Compare the low right-hand pose under the Squash & Stretch title at Blender frame 23 with the high starting pose at frame 1.
2. Recall the earlier diagonally elongated fall, then use the guide to locate the bottom of the bounce where you would inspect compression.

Original frame at 140.000 s.

Squash & Stretch over the single-ball demonstration, with the ball low on the right at Blender frame 23.

Stretch elongates a silhouette and squash compresses it. The earlier descent is a clearer stretch reference than the rounded poses in this part of the demonstration. The selected rig's object Scale values do not identify the control that deforms the ball.

**Check.** You can distinguish the round starting pose from the earlier elongated descent and know where to look for a compression pose.

Inspect the silhouette against the surface before treating a low pose as a squash. Exact contact and compression at frame 23 are unresolved.

## 8. Relate deformation to the object's material (02:29–02:38)

1. Read the notes beside the blocks, inclined surface, and bounce guides. Relate the scene to the discussion of speed, weight, elasticity, and stiffness.
2. Follow the cut to the rounded cartoon pose as the same discussion continues.

Original frame at 155.000 s.

The orange ball rests on a low platform in the block-and-ramp scene beside handwritten material-response notes.

A stiffer object changes shape less under comparable motion. Speed and material response help you decide how far to push the shape in later exercises.

**Check.** You can explain how two balls following the same route could suggest different materials through their silhouettes.

The last handwritten term appears to refer to malleability, and its exact spelling is unclear. Use the legible notes and the narration to guide the comparison.

## 9. Choose how much to exaggerate the stretch (02:38–02:57)

1. Use the narration to compare a faster movement with a slower one, and a softer object with a stiffer one. Notice how the cartoon pushes the silhouette to communicate motion.
2. Practice recommendation. Choose a range of deformation for your own ball, then watch the fast and slow parts of the action at playback speed.

Original frame at 170.000 s.

An exaggerated cartoon pose illustrates how stretch changes the way motion reads.

The narration connects stronger stretch with faster motion and greater shape change with softer objects. The visual style determines how pronounced those differences should be.

**Check.** A fast pose reads clearly, and the amount of deformation still suggests the material and style you chose.

Practice recommendation. If the silhouette feels too soft for the object, reduce the deformation and compare the same motion again.

## 10. Preserve apparent volume during the bounce (02:58–03:27)

1. Compare the narrow airborne silhouettes with the broad, flattened contacts and the lower successive rebounds in the illustrated sequence.
2. Practice recommendation. On a 3D ball, narrow both dimensions perpendicular to the stretch axis as you elongate it. Widen those dimensions as the ball compresses. Compare each result with the undeformed ball.

Original frame at 200.000 s.

The illustrated fall and diminishing rebounds show elongated airborne poses and broad, flattened contact poses.

The lesson asks you to maintain the object's apparent volume while changing its proportions. The illustration gives a shape comparison, and scale ratios are left to the practice asset.

**Check.** The fall, impact, and rebound have distinct silhouettes while the ball retains a consistent sense of volume.

If a stretched pose looks larger, narrow its cross section. If a compressed pose looks smaller, widen the cross section and compare it again with the round reference.

## 11. Place a pronounced stretch before impact (03:28–03:39)

1. Compare the rounded red references with the elongated and flattened outlines in the size comparison.
2. Following the narration, place a pronounced stretch on the last part of the fall and a broad squash at impact. Practice recommendation. Compare both with the undeformed ball and adjust the proportions on your asset.

Original frame at 210.000 s.

The comparison labels the two elongated outlines “too big” and the flattened outline “too small.”

The near-contact stretch emphasizes the fall, and the squash conveys contact. The comparison shows how easily those poses can make the ball appear to change size.

**Check.** The last airborne pose reads as a fast fall, the impact pose compresses at the surface, and both still feel like the same ball.

Scrub through the contact. If the compressed silhouette floats or penetrates the floor, adjust the ball's position along with its shape.

## 12. Compare descending and rising stretches on the forward bounce (03:39–03:52)

1. The footage samples Blender frames 17, 12, and 6 in that order. When scrubbing, read them in motion order: frame 6 on the descent, frame 12 rising from the rebound, then frame 17 on the descending side of that rebound.
2. Compare the ball's tilt and shape against the drawn guide. Use the selected armature fields to identify the rig state and the viewport to judge the deformed silhouette.

Original frame at 230.000 s.

At Blender frame 6, the forward ball stretches down toward the right along its descent.

Tilting the stretch with the travel direction helps distinguish the fall from the rise. The ball is closer to round later in the rebound. The rig's visible object Rotation and Scale stay at their neutral values in these samples, so the responsible controls remain unresolved.

**Check.** You can identify a downward-right stretch, an upward-right stretch, and the rounder later pose.

Practice recommendation. If the tilt feels reversed, compare the ball center in neighboring poses along the guide and orient the stretch with the local direction of travel.

## 13. Practice in-place and forward bounces on flat ground (03:52–03:59)

1. Practice the in-place exercise first. Keep the horizontal contact position fixed. Key the initial height, first contact, smaller rebound apexes, later contacts, and settle. Compare the vertical F-Curve with the visible fall and rebounds.
2. In the demonstration, read the selected Z Location key separately from the playhead. At Blender frame 11 the viewport shows an airborne pose, while the open fields describe the selected key at frame 20.
3. Practice recommendation. Open the forward exercise, or duplicate your flat-ground action into a separate working copy. Advance the center through successive contacts, then review the late pose against the preceding path.

Original frame at 235.000 s.

The in-place ball is airborne at Blender frame 11 while the Graph Editor displays the selected frame-20 Z Location key and its handles.

An in-place bounce changes height above a fixed horizontal point. A forward bounce moves that point through the sequence. The selected key's values record one example from the source, and the timing and height of a practice ball can be chosen for its stage.

**Check.** The in-place ball returns to one horizontal contact position. The forward ball contacts progressively farther along the route. Both have a readable fall, rebound, and settle.

If displayed fields appear inconsistent with the visible pose, check whether you are looking at a selected key, the armature object's transform, or the evaluated ball. In the source's in-place views the object Location fields remain the same while the ball moves.

## 14. Place contacts on surfaces at different heights (03:59–04:13)

1. Compare the angled views of the stepped course. Use the compressed silhouette on the right-hand block as the contact reference.
2. Use the Top Orthographic view at Blender frame 20 to inspect the route across the platform footprints and locate Ball.Root and the existing keys.
3. Practice recommendation. Pick the intended block tops, choose contact times, and place the ball against each actual top surface. Use an angled view for height and Top Orthographic for horizontal placement.

Original frame at 250.000 s.

At Blender frame 20, Top Orthographic shows the stepped layout with Ball.Root selected in Pose Mode.

Each new landing height changes the vertical motion needed to reach it. A top view helps place the route over the platform footprint, while an angled view lets you inspect whether the silhouette meets the surface.

**Check.** The route crosses the intended platforms, and a compressed contact pose sits against the top of its intended block.

Check a contact from two views. The visible armature object Location fields do not supply the selected pose bone's exact coordinates, and the collapsed graph channels leave the axes unresolved.

## 15. Key a route position and judge the amount of deformation (04:14–04:27)

1. Compare the frame-30 Ball.Root view with the existing frame-20 state. Locate the Move label and the highlighted Location entry in the Insert Keyframe Menu.
2. Practice recommendation. If your rig has Ball.Root, select it in Pose Mode and place it for the next route pose. Otherwise, use the control that positions your ball. At the intended frame, insert a position key using Location or the equivalent control in your version. Confirm that the resulting key is visible and scrub through it.
3. Practice recommendation. Preview the contact and rebound at speed. Use a subtler deformation if that suits the style and material you are aiming for.

Original frame at 265.000 s.

At Blender frame 30, the Insert Keyframe Menu is open with Location highlighted for Ball.Root.

A position key records placement at a chosen time. A convincing contact also depends on the ball's shape, timing, and spacing around that pose. The demonstration sample shows the menu before a resulting frame-30 key is visible.

**Check.** In your practice scene, a position key appears at the intended frame, the ball visits the planned platform, and the deformation reads at playback speed.

If the position is lost when you scrub, verify the selected control, active frame, and keyed location channels. If height is unclear from above, inspect the contact in an angled view.

## 16. Trace the center arc through each rebound (04:27–04:42)

1. Find the far-right ball pose when the footage returns to the forward Blender scene. Then follow the illustrated center path off the ledge, down to the first contact, up through the large rebound, and into the smaller rebounds.
2. Practice recommendation. Mark contacts and apexes before refining the spacing of intermediate poses. Trace a consistent point such as the ball center.

Original frame at 275.000 s.

A pink trajectory drops from a ledge and connects contact marks with progressively smaller rebound arcs.

An arc describes the path through space. Timing and spacing describe when the ball moves along it and how far it moves each frame. Tracing the center makes the path easier to read while the silhouette changes.

**Check.** You can trace the center through successive contacts and identify an apex in each rebound.

If the traced path wobbles as the silhouette deforms, check that you tracked the center consistently instead of switching to the outer edge.

## 17. Trace separate arcs for joints and extremities (04:42–04:57)

1. Compare the short and long dashed sweeps alongside the character drawings. Notice where paths cross.
2. Practice recommendation. Choose a point near a limb joint and a point farther away, such as the wrist or hand. Mark each point across successive poses and trace the two paths separately.

Original frame at 295.000 s.

Dashed trajectories of different shapes and lengths surround the heads and limbs of two character drawings.

The same movement can produce distinct arcs for different points on the body. A point farther from a rotating joint can travel through a wider sweep.

**Check.** Each chosen point has a readable path, and you can compare the shapes and sweep of both paths.

If several paths cross, label your selected points and follow them one at a time. The still does not resolve the order of the drawings or every tracked point.

## 18. Give the ball center and tail separate paths (04:57–05:08)

1. Locate the black center dot on the pink rebound guide. Compare the tail curling back toward the previous contact with the later position along the route shown earlier in the lesson.
2. Practice recommendation. Draw or animate several poses. Track the ball center and one consistent point on the tail, such as the tip, and trace both paths. Choose the tail's bend and trailing motion for your own sequence.

Original frame at 300.000 s.

The ball center is on the rising side of the large rebound, while the tapered tail curls back toward the previous contact.

The ball center and the tail point belong to the same action but move through different positions. Tracing both reveals how the tail follows the bounce.

**Check.** The center follows the bounce guide, and the selected tail point produces a readable curve of its own.

Use the same tail point in every pose. The diagram leaves the tail-control setup and exact pose timing unspecified.

## 19. Check the hand's trajectory through a character action (05:08–05:17)

1. Use the grid to compare the red marker at the raised hand with the black marker near the head across the two poses.
2. Look at the closing water scene and compare the two long curved overlays. Apply the same point-tracking method to a hand gesture of your own.

Original frame at 315.000 s.

The grid pose shows a red marker by the raised hand and a black marker over the head region.

Tracking the hand independently helps you see the shape of its gesture while the rest of the body moves. Two pose samples show a change in position. Additional poses reveal the path between them.

**Check.** You can distinguish the hand's displacement from the motion near the head and use successive poses to sketch a coherent gesture arc.

Practice recommendation. Add intermediate poses before deciding where an arc bends or changes direction. The exact anatomical point beneath the black marker and the points followed by the closing overlays are unresolved.

## Finishing the lesson

In your practice scene, scrub through each descent, contact, apex, and settle, then watch the action at playback speed. Revisit the spacing where the speed reads poorly, adjust deformation where the ball appears to change size, and trace the center or the relevant body point where a motion path feels abrupt. Save an editable working copy of each bounce exercise so you can revisit its poses and curves. Source attribution is B471 English original, lesson 9, Animation Principles.

Source: B471 English original, lesson 9 (local original)

## Source check and lesson connections

Read the title bar at 03:53 (straight), 03:57 (forward) and 03:59 (different surfaces) to match the examples to their three supplied starting scenes. All three contain an editable rig and no saved action. The separate `timing_spacing.blend` scene visible at 02:00 and the tail and hand exercises mentioned at 05:00–05:14 have no corresponding standalone files in this chapter’s distribution.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
