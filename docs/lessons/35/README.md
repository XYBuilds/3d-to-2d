# Lesson 35 · Animate a drawn walk cycle across a camera shot

Draw a frame-by-frame Grease Pencil walk, clean up and fill the poses, then loop the drawings while three walkers cross a perspective shot at different depths.

**Candidate method · loop a drawing while its object travels.** B471 English original `35.mp4` starts with a drawable Grease Pencil object and a sketch layer. Draw two alternating poses, then place the passing poses between them. The first pose is described as frame zero, but the playhead shows frame **1** at 01:05. At 03:57 separate head and body linework; at 05:43 inspect the open gap at the top of the head before filling each pose. For travel, key the object's Location at frames 1 and 80 (06:23–06:42). At 06:57, `TimeOffset` shows `Keep Loop` and `Custom Range` enabled, Frame Start 1 and End 30. Check that the legs continue changing pose as the character crosses the camera view. Transfer to another character remains untested.

**Companion and handoff.** The recording's title bar names `stikman.blend` at 01:05 and 06:36. The supplied `Chapter 5 Grease Pencil/3 GP_Animation/stikman.blend` opens on a 1–80 scene range. On `GPencil`, the layers `bsketch`, `fill`, `head` and `Body` each contain drawings at frames 1, 5, 10, 15, 20, 25 and 30. The object has `TimeOffset`, `Noise` and `Tint` modifiers. This is a saved example for inspecting pose timing and travel. A writable drawing layer is the prerequisite. See [lesson 33](../33/README.md) for drawing keys and [lesson 36](../36/README.md) for the separate flower conversion.

Original frame at 540.900 s.

The closing Camera Perspective at scene frame 60 shows a large green walker on the left, cropped below the camera border, and a smaller blue-violet walker farther right inside the shot. Light and gray checks recede and soften behind them. The earlier oblique view shows all three walkers, including the red foreground walker outside the closing camera view.

## You will need

Compatibility targets: Blender 4.1 / 5.1.2. The Timeline overview shows Blender 3.5.1. The drawing and staging demonstration uses Blender 3.6.0, with a separate Onion Skin comparison in Blender 5.0.1. Execution in Blender 4.1 and 5.1.2 was untested. Check editor, brush, and modifier locations against your version.

Start with Blender's 2D Animation template or an equivalent scene with a white camera view, one editable Grease Pencil object and a writable drawing layer. Keep the Timeline and Dope Sheet visible. The opening Timeline overview uses a separate default cube scene. Use the course copy of `stikman.blend` to inspect the character drawings, object animation and staging. To follow the exercise with your own figure, create the camera, Empty and floor as you reach those steps. If joining after the drawing section, bring an editable Grease Pencil walker with one complete cycle.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Practice drawing keys | 1, 54, 100 |
| Rough character brush | Pencil, Black, Radius 20 px, Strength 0.600, Front (X-Z) |
| Onion Skinning | Mode Keyframes, Opacity 0.500, Filter by Type All, Keyframes Before 1, Keyframes After 1 |
| Settled walk drawing keys | 1, 5, 10, 15, 20, 25, 30 |
| Clean inking brush | Ink Pen, Black, Radius 60 px, Strength 1.000 |
| Fill Area trials | Opening trial: Precision 1.000, Dilate/Contract 1 px, Thickness 5 px. Later trial: Precision 0.050, Dilate/Contract 1 px, Thickness 20 px. |
| Single-walker travel preview | Object Transforms keys at 1 and 80 in the later preview. The captions specify Location and Vector handles. Exact coordinates and the applied curve are unconfirmed. |
| TimeOffset | Regular, Frame Offset 1 on the original, Scale 1.000, Keep Loop and Custom Range enabled, Frame Start 1, End 30. Copy offsets of -11 and 8 appear in later samples. |
| Gradient Tint trial | Stroke & Fill, Strength 0.50, Gradient, RGB, Linear. An assigned Empty and Radius 1 m are visible on one copy. |
| Camera depth-of-field trials | Perspective, Focal Length 50 mm, F-Stop 2.8. Manual Focus Distance samples are 10 m and 0.67 m. |
| Checker floor | Checker Texture Color → Principled BSDF Base Color. Scale trials 41.100 and 11.100. The closing view shows 11.100. |

## 1. Find the Timeline controls (00:00–00:17)

1. In the Animation workspace, find the Timeline editor selector at the left of the header and the Auto Keying and playback controls near the center.
2. Locate the current-frame field and the separate Start and End fields. Move the playhead and observe which field updates.

Original frame at 15.000 s.

The Animation workspace labels Auto Keying, playback, the current frame, and the frame range.

The Timeline navigates scene time and controls playback. The Dope Sheet will show which drawing layer owns a key. The introduction also names the Graph Editor, where the travel curve can be inspected later.

Expected result: You can change the current frame and identify the controls that set the playback range.

If you intended to scrub, click the Timeline ruler and watch the current-frame field.

## 2. Create three drawings on one Grease Pencil layer (00:18–00:36)

1. In a blank drawing scene, select GPencil and make GP_Layer active in Draw Mode. Enable Auto Keying. At frame 1, draw a large open loop and a smaller open loop inside it.
2. Move to frame 54 and draw a different pair of loops. Move to frame 100 and draw one larger loop. Scrub among the three keys to compare them.
3. To match the practice brush, use Ink Pen with the demonstrated Color Attribute settings. Choose the green swatch visually. The precise color components are unspecified.

Original frame at 33.000 s.

At frame 54, two bright green loops sit beside faint earlier strokes, with Auto Keying enabled.

Each drawing key can hold a different set of strokes on the same layer. The faint matching strokes are consistent with neighboring onion skins.

Expected result: The drawing changes at frames 1, 54, and 100, and the Dope Sheet shows a key at each time.

Recommendation. If drawing alters an earlier pose, verify the active layer and confirm that the current frame has its own editable drawing key.

## 3. Read drawing keys and controls by layer (00:36–00:54)

1. Find the Grease Pencil mode selector in the Dope Sheet header. Expand GPencil if needed, and compare the drawing diamonds on each layer with Summary.
2. Inspect the active layer's Blend, Opacity, and Use Lights settings. In Object Data Properties, locate the plus, minus, and ordering arrows in Layers.
3. Recommendation. Try adding a layer to the practice scene and check where its drawing key appears. Choose layer order according to what you want in front.

Original frame at 50.000 s.

Six drawing-layer channels are visible at frame 100. The bottom GP_Layer also carries the two earlier keys.

The layer rows reveal where drawings are stored when several keys share the same Summary column. The later sample shows the layer stack, while the exact add and reorder gestures remain unconfirmed.

Expected result: You can identify the layer that owns an earlier drawing key and find where to change layer settings or order.

If you see only Summary, expand the object channel and verify that you are viewing the drawing layers.

## 4. Prepare a clean scene for the character (00:55–01:03)

1. Start a separate blank 2D Animation scene for the character. Recommendation. If your scene lacks a drawable Grease Pencil object, use the Grease Pencil category in Add and choose the blank option available in your version.
2. Select the object, enter Draw Mode, and activate one writable layer. Set the playhead to frame 1. To match the initial character playback range, use Start 1 and End 23.

Original frame at 55.000 s.

The character demonstration opens in a blank camera view with the Add menu visible and End set to 23.

The character starts in stikman.blend, separate from the green practice layers. The exact template and object creation command used in that project are unconfirmed.

Expected result: A blank camera view and one editable drawing layer are ready at frame 1.

If a stroke fails to appear, check the selected object, active layer visibility and lock, and Draw Mode.

## 5. Draw the opening stride at frame 1 (01:04–01:37)

1. On GP_Layer, use Pencil to rough in a round head, torso, and two bent arms. Follow the visible frame-1 key. The narration calls this opening time frame 0.
2. Draw the hips and legs on the same key. Extend one leg diagonally toward screen left and bring the other down more upright on screen right. Add both feet and clarify where the thigh overlaps the pelvis.

Original frame at 95.000 s.

The completed rough opening pose has a long diagonal leg on screen left and a more upright leg on screen right.

This wide stance establishes the figure's proportions and foot level. Its silhouette will serve as a guide for the opposing stride and the closing key.

Expected result: Frame 1 has a complete figure on one drawing key, with both feet and the hip overlap readable.

Recommendation. If the legs merge at the pelvis, soften the farther contour and redraw the nearer thigh so its edge reads clearly.

## 6. Block in the opposing stride at frame 10 (01:38–01:51)

1. Move to frame 10 and establish a separate drawing key on GP_Layer. Use the first pose as a faint reference. The captured drawings leave the key initialization method unspecified.
2. Draw the shifted head, bent arm and hand, torso, and opposite upper-leg overlap. The caption refers to changing the head position, and the sampled drawing also changes the arm and hand contour.
3. Recommendation. If you start by copying the earlier drawing, check that frame 10 is independently editable before erasing or redrawing any part of it.

Original frame at 111.500 s.

Darker head, arm, torso, and upper-leg contours mark the second pose over the pale first stride.

The frame-10 screenshot shows a new pose in progress. The lower legs and feet are completed for the passing-pose comparison after the onion-skin controls are introduced.

Expected result: The Dope Sheet shows separate keys at 1 and 10, and the second pose starts to reverse the hip and limb arrangement.

If both keys show the same fresh edits, return to the Dope Sheet and verify which drawing you are editing before continuing.

## 7. Set up neighboring drawing guides (01:52–02:15)

1. In Blender 3.6.0, open Viewport Overlays and find Onion Skin under Draw Grease Pencil. The separate Blender 5.0.1 example exposes Onion Skin in the Grease Pencil viewport popover under Draw Grease Pencil.
2. In the Grease Pencil Object Data Properties, find Onion Skinning. Use Mode Keyframes, Opacity 0.500, Filter by Type All, Keyframes Before 1, and Keyframes After 1 to match the demonstration.
3. Recommendation. Enable the viewport toggle and the drawing layer's onion skinning, then visit a key with a neighboring drawing to see the translucent guide.

Original frame at 135.000 s.

In Blender 3.6.0, the unchecked viewport Onion Skin toggle and the separate Onion Skinning settings appear together.

The viewport toggle controls whether guides are shown. The Onion Skinning data settings control which neighboring drawings are eligible and how strongly they appear. Fade Inactive Layers is a separate viewport control.

Expected result: You can turn the guides on and see an eligible neighboring drawing as a translucent reference.

If the guide is missing, check the layer's onion-skin setting, the keyframe filter, and whether a neighboring drawing key exists.

## 8. Draw the first raised-knee passing pose (02:15–02:25)

1. Finish the frame-10 rough stride with both legs and feet before adding the between pose. Compare it with the frame-1 silhouette.
2. Use frame 5 as the intended timing from the caption. Draw an almost upright figure with the feet closer together and one knee lifted. Use the two strides as onion-skin references.

Original frame at 145.000 s.

The caption describes the raised-knee pose at frame 5 while the viewport still displays the wide drawing at frame 10.

The passing pose puts the body's weight over the supporting foot. The caption gives frame 5. A read of the intermediate diamond from the sampled ruler puts it at about frame 6.

Expected result: The new keyed drawing has a narrower, more upright silhouette than the two wide strides.

Recommendation. Check that the new pose has its own key between the two strides before drawing or duplicating it.

## 9. Duplicate the passing pose and exchange the legs (02:26–02:42)

1. In the Grease Pencil Dope Sheet, select the first passing drawing key. Use Shift+D and place the copy at frame 15.
2. Edit the copied legs so the opposite knee lifts. Keep the head and torso registered to the upright passing silhouette.

Original frame at 155.000 s.

Frame 15 shows the copied upright drawing with edited leg contours over a pale wide-stride guide.

Reusing the upper body keeps its proportions consistent while the legs alternate. The caption and the selected destination agree on frame 15 in the duplication sample.

Expected result: Frame 15 has its own passing drawing and the legs exchange roles relative to the first passing pose.

Recommendation. Toggle the guides briefly if you cannot tell which contour belongs to the active drawing.

## 10. Close the short rough cycle (02:43–02:56)

1. Use the opening stride to make a matching closing drawing. For the short layout shown here, place it at frame 20 and preview frames 1–20.
2. Compare the opening and closing silhouettes. The closing key will move to frame 30 during retiming.

Original frame at 170.000 s.

The provisional five-key layout ends at frame 20. The caption describes the eventual frame-30 closure.

Matching the end drawing to the start gives you a recognizable loop boundary. The sample shows the short timing, with the canvas held on an earlier stride.

Expected result: Scrubbing between the first and last drawing reveals matching wide silhouettes.

Recommendation. Copy the opening drawing itself if the two silhouettes jump at the join.

## 11. Spread the rough keys across 30 frames (02:57–03:08)

1. With the pointer over the Grease Pencil Dope Sheet, select the five rough keys. Use A to select, S to spread their timing, and G to move the selection so the opening key is back at 1 and the last key reaches 30.
2. Set playback End to 30 for the expanded cycle. Use the visible endpoints to position the keys. The demonstration leaves the scale factor and pivot unspecified.

Original frame at 185.000 s.

The rightmost drawing key reaches frame 30 while the playback End field still reads 20.

Retiming the drawings creates room for a compressed pose in each half of the walk. The playback range must be adjusted separately.

Expected result: The rough key span and the playback range both reach frame 30.

If scaling also shifts the opening key, move the selection back and verify both endpoints on the ruler.

## 12. Add two compressed poses (03:09–03:32)

1. At frame 5 in the expanded cycle, lower the head and torso and bend the legs. Use the pale higher head and limbs to judge the drop.
2. Duplicate the frame-5 drawing key with Shift+D and aim for frame 20, the destination named in the caption. Exchange the leg roles for that half of the loop.

Original frame at 195.000 s.

At frame 5 the current drawing crouches beneath the higher onion-skin head.

The low poses add vertical weight shifts between the strides and the higher passing poses. The transform sample shows the copy passing through frame 18 on the way to its intended timing.

Expected result: There is a visibly lower pose in each half of the walk, with a separate key for each.

After duplicating, confirm where the new diamond settled before changing the legs.

## 13. Check the settled seven-key rough walk (03:33–03:50)

1. Settle the drawing keys at 1, 5, 10, 15, 20, 25, and 30, with playback Start 1 and End 30.
2. Play the range. Watch for alternating legs and a rise and fall through the wide stride, compressed, and passing silhouettes. Compare the closing stride with the opening drawing.

Original frame at 230.000 s.

Playback at frame 9 shows a compressed pose and the settled seven-key layout.

Grease Pencil holds a drawing between keys. A crouch at scene frame 9 is consistent with the frame-5 drawing holding until the next key at 10.

Expected result: The mannequin rises and falls through the loop, and the closing drawing matches the opening stride closely enough to repeat.

Recommendation. If the movement holds too long, step through the seven key positions individually and check which pose is present at each.

## 14. Add a clean layer above the rough walk (03:51–03:59)

1. Return to frame 1 and add a clean layer above GP_Layer. The sample begins with one new layer. The caption proposes separate head and body layers.
2. Recommendation. Reveal the rough layer again when you are ready to trace and lower its opacity until the clean stroke will be easy to distinguish.

Original frame at 235.000 s.

The new GP_Layer.001 sits above GP_Layer. The viewport is blank while the rough layer is hidden.

Keeping rough drawings on their own layer lets you trace and check the clean pass without changing the rough timing.

Expected result: A clean layer is active at the first frame, with a recoverable rough guide beneath it.

If the canvas is blank when you expect a guide, check the visibility of the rough layer.

## 15. Reuse a clean head outline across the keys (04:00–04:23)

1. On the clean layer, shown as line in this pass, trace a dark, nearly circular head at frame 1. Keep bsketch visible as a dim guide.
2. Reuse the contour at each pose key. In Edit Mode, select the clean head and use G to align it with the rough head on that pose. Preserve its shape while the body rises and falls.
3. Recommendation. Match the closing head position to the opening drawing. Use each rough pose to choose the offset.

Original frame at 250.000 s.

At frame 25, the clean head is being moved with G while the rough layer is locked.

The head outline can stay consistent while its position changes from pose to pose. The displayed transform offset is a snapshot of one move.

Expected result: The clean contour follows the current rough head at each key and returns to its opening position at the closure.

If G moves the wrong strokes, verify the active drawing key and lock bsketch while positioning the clean contour.

## 16. Ink the body pose by pose (04:24–05:06)

1. At the opening key, use Ink Pen with Black. Trace the shoulder, bent arm, and hand first, then carry the outline around the torso, hips, legs, and feet.
2. Continue through the wide, low, and passing poses. The early pass uses line. For the later visible layer setup, keep body ink on Body, the reusable head on head, and the rough guide on bsketch.
3. Scrub the head and body together before filling. Check the foreground arm where it crosses the torso and the legs where one passes in front of the other.

Original frame at 305.000 s.

The playback view shows a clean wide-stride contour with a faint rough guide still visible.

Separate head and body layers make it easy to reuse the head, and each layer needs the correct drawing exposure. A sampled frame-25 view shows a possible mismatch during cleanup.

Expected result: Each keyed pose has aligned dark head and body contours, with the limbs readable at their overlaps.

Recommendation. If the head floats above an earlier body drawing, inspect both drawing-layer rows and add or correct the body key at that pose.

## 17. Create the gray fill layer and material (05:07–05:29)

1. Hide the rough sketch for an unobstructed view. Add a layer named fill and a second material alongside Black.
2. In the new material's Surface settings, disable Stroke, enable Fill, and choose a dark neutral gray for the fill Base Color. Use the completed fill as a visual reference for the shade.

Original frame at 325.000 s.

Material is selected with Stroke unchecked and Fill checked. The open HSV picker shows the initial black setup state.

The later fill reads as dark gray. The setup picker shows Value 0.000, and the final gray's numeric components are unspecified.

Expected result: You have an editable fill layer and a fill-only material, while Black remains available for ink.

If the fill material adds its own visible outline, recheck the Stroke and Fill controls in Surface.

## 18. Fill closed regions and identify gaps (05:30–05:43)

1. In Draw Mode, activate fill, choose Material, and select Fill Area in the left toolbar. Click inside the inked regions at frame 1.
2. Identify the regions that take the gray fill and inspect the white areas where Blender reports a closure problem.

Original frame at 340.000 s.

The arms and lower body take the gray fill. The head and torso are white, with an unclosed-area message visible.

Fill Area uses the ink boundaries around the clicked region. A small opening can keep an otherwise complete-looking shape from filling.

Expected result: Closed regions accept the fill and you can identify which ink boundaries need repair.

If Blender displays Unable to fill unclosed areas, zoom in on the rejected outline and follow it to the opening.

## 19. Repair ink gaps and match fills to the drawing keys (05:44–06:13)

1. Zoom into the opening at the top of the head and inspect it in Edit Mode. Close the outline on the appropriate ink layer, then return to fill and retry Fill Area.
2. Work through the remaining keys and fill each current head, torso, hand, leg, and foot region as needed. Place fill below Body and head so the outlines remain readable.
3. Recommendation. Test Precision and Thickness against your artwork. Hide onion skins temporarily if the neighboring contours obscure the opening. To close a gap, bring the appropriate stroke ends together or bridge them before retrying.

Original frame at 345.000 s.

The zoomed head outline exposes a small gap between two stroke ends.

A fill layer can hold an earlier drawing while the head and body advance. Matching the fill keys to the ink keeps gray shapes from persisting under a new pose.

Expected result: Every keyed pose has a matching gray fill that stays inside its current ink contours.

If gray extends outside an otherwise closed outline, check whether fill has a key at the current pose before changing the tool settings.

## 20. Check the filled character at camera scale (06:14–06:23)

1. Enter Object Mode and review a filled pose in the camera view. Use the camera border to judge the character's height and foot placement.
2. Recommendation. If you are composing a fresh shot, leave room on both sides for a left-to-right crossing and use this view to choose the entry and exit positions.

Original frame at 375.000 s.

At frame 3 the finished gray pose fits inside the white widescreen camera area.

Checking at shot scale makes it easier to judge the silhouette and the distance the whole object needs to travel.

Expected result: The head and both feet fit inside the camera border at a reference position, with room for a crossing.

If the pose only reads when zoomed in, adjust the composition while viewing the camera border.

## 21. Key the left-side starting Location (06:24–06:29)

1. Set the playhead to frame 1 and select the whole GPencil object in Object Mode. Move it to the left edge of the shot, using the camera border as the placement reference.
2. Insert a Location key at frame 1. Return to frame 1 after scrubbing and confirm the starting position.

Original frame at 385.000 s.

The character sits mostly outside the left camera edge. Object Transforms shows a key at frame 1.

The object transform carries the entire character through the shot while the drawing layers supply the poses. The collapsed transform row leaves the exact coordinates and keyed components unspecified.

Expected result: Frame 1 restores the left-side entrance position and shows an object transform key.

If the move changes only one drawing, return to Object Mode and key the whole object's Location.

## 22. Key and preview the rightward crossing (06:30–06:45)

1. At frame 80, move the object to the right edge of the shot and insert the second Location key. Set playback End to 80 for this preview. Choose the travel distance from the width of your camera framing.
2. Select the travel keys in the Dope Sheet, press V, and choose Vector as directed by the captions. Preview the crossing and compare positions at equal frame intervals.
3. Check the walking poses separately from the object movement. If the final drawing holds after frame 30, carry that observation into the Time Offset step.

Original frame at 400.000 s.

The later travel preview shows Object Transforms keys at 1 and 80, with the range set to 1–80.

An earlier placement has a transform key at 69. The later preview settles on 80. The captions specify Vector handles for uniform travel. The visible positions establish movement across the shot, and the applied curve remains unverified.

Expected result: The walker crosses the frame when you scrub, and equal time intervals produce similar screen-space steps at this staging angle.

Recommendation. If the motion eases at either end, inspect the Location curve in the Graph Editor and check whether the travel segment is straight.

## 23. Loop the drawings independently of object travel (06:45–07:04)

1. Compare the last drawing key with the endpoint of the object's crossing. The caption describes the figure sliding after its 30-frame drawing sequence ends.
2. Add the Grease Pencil Time Offset modifier. In the displayed TimeOffset panel, choose Regular, set Frame Offset to 1 and Scale to 1.000, enable Keep Loop and Custom Range, and set Frame Start 1 and End 30. Leave Layer blank for the whole character.
3. Play beyond scene frame 30 and watch the arms and legs while the object continues across the shot. Recommendation. If using another drawing, set Custom Range to its own complete cycle.

Original frame at 420.000 s.

The TimeOffset panel loops drawing frames 1–30 while the scene and transform animation extend farther.

Time Offset repeats the drawing poses over a longer object animation. Scene playback range, travel keys, and drawing-loop range can have different endpoints.

Expected result: The walker continues changing poses beyond scene frame 30 while its Location animation carries it across the shot.

If the feet freeze, check Keep Loop, Custom Range, and whether the Layer field limits the modifier to only part of the character.

## 24. Duplicate the walker and stagger the crossings (07:05–07:18)

1. In Object Mode, use Shift+D to make two walker copies. Give them different start and end placements through their object animation and compare them in camera view.
2. Adjust TimeOffset Frame Offset to stagger the poses. Try the observed original value of 1 and the GPencil.001 trial of -11. GPencil.002 still shows 1 in the first three-walker view.
3. Recommendation. Check that each copy's travel animation can be edited independently before retiming its endpoints. Choose placements that let the figures share the shot.

Original frame at 435.000 s.

Three walkers share the viewport at scene frame 55. The selected copy retains the drawing-loop range of 1–30.

Different Start and End placements stagger the crossings, while different Frame Offset values stagger the drawing poses. The sampled travel endpoints change during setup.

Expected result: The walkers can occupy distinct positions and display different phases of the same walk at one scene frame.

If moving a copy at a single frame only changes its placement temporarily, edit its keyed travel endpoints and scrub again.

## 25. Test Noise against the ink and fill edges (07:19–07:29)

1. Place Noise below TimeOffset. Use the GPencil.001 sample as a trial and scrub several poses while adjusting Position.
2. Inspect the hands, feet, and overlapping outlines for pale gaps where the dark fill meets the ink. Choose an amount that keeps both readable on your drawings.

Original frame at 440.000 s.

GPencil.001 exposes its Noise settings and shows thin pale gaps beside parts of the left figure's ink.

Noise alters stroke geometry. An amount that reads well on a broad contour can be too strong where thin outlines meet filled shapes.

Expected result: The silhouette stays readable through the cycle while showing the amount of line variation you chose.

Recommendation. Reduce Position if the ink and fill separate visibly while scrubbing.

## 26. Try a blue-violet Tint on one walker (07:30–07:39)

1. Add Tint below Noise on GPencil and use the Color swatch to try a blue-violet. Compare that figure with the gray walkers in the same view.
2. Recommendation. Choose the trial color by checking whether the ink and interior shapes remain readable on your own drawing.

Original frame at 455.000 s.

The central walker is blue-violet while the other two are gray. The Tint Color picker is open.

The first color trial makes it easy to judge the effect on one figure before using a gradient. The visible Value is 1.000. The other exact picker values and the selected Tint Type are obscured.

Expected result: The tinted walker is clearly distinguishable while its pose remains legible.

If the interior lines disappear, reduce the tint effect or select a swatch with more contrast against the existing artwork.

## 27. Drive a tint gradient with an Empty (07:40–07:58)

1. Set Tint Type to Gradient, Mode to Stroke & Fill, and Strength to 0.50. Set the ramp to RGB and Linear with a white end and a blue end. The central walker trial shows the blue stop at Pos 0.429.
2. Add an Empty and assign it in the Tint modifier's Object field. Move it near the crossing and scrub as the walker approaches and leaves. A separate copy already showed Empty.005 assigned with a Radius of 1 m during the loop diagnosis.
3. Recommendation. Test Radius, the ramp position, and the influence restrictions on your scene. The demonstrated fill layer restriction and Custom Curve are optional trial settings. The curve shape is unclear.

Original frame at 475.000 s.

An Empty is being moved next to the crossing, and the center walker reads as muted blue-violet.

The Empty provides a spatial reference for the gradient. Its position, Radius, and the ramp affect where a traveling walker changes appearance.

Expected result: The same walker changes tint visibly as it crosses the area around the Empty.

If moving the Empty has no effect, confirm its assignment in Tint's Object field and check the Radius and layer influence.

## 28. Give the three walkers distinguishable colors (07:59–08:12)

1. Set up red, green, and blue-violet variations. For the blue stop, use the readable HSV values from GPencil.002 as a reference. Choose the red and green shades visually.
2. Scrub where all three are visible. The later GPencil.002 sample uses Frame Offset 8. Test each walker's Object assignment and Radius as you position the gradient controls.

Original frame at 490.000 s.

The red, green, and blue-violet walkers appear together while an Empty is being moved.

Color identifies the walkers when their paths overlap. The sampled group preview leaves the final per-walker Empty assignments and exact red and green values unresolved.

Expected result: You can distinguish the three figures in one shot and compare each one's color along its path.

Recommendation. If a figure remains gray during its pass, check the ramp stop, Empty assignment, and whether the path comes within the tint's effective range.

## 29. Test depth of field on the foreground pass (08:13–08:28)

1. Select Camera and open its data properties. In the demonstrated Perspective setup, use Focal Length 50 mm and enable Depth of Field.
2. With Focus on Object blank, compare the sample Focus Distance settings of 10 m and 0.67 m at F-Stop 2.8. Choose a focus distance by comparing the nearby red pass with the smaller walkers farther back.

Original frame at 505.000 s.

The close red walker is cropped and soft, while the farther blue-violet walker has more distinct edges.

The sample uses manual focus distance. The two distances are trials in the demonstration scene, so use the apparent sharpness of your own foreground and background passes as the deciding criterion.

Expected result: The near red figure can cross softly in the foreground while a farther walker remains comparatively readable.

Recommendation. If the wrong depth looks sharp, adjust Focus Distance while watching the camera view at a frame with both a near and a far walker visible.

## 30. Build a procedural checker floor for the depth preview (08:29–08:37)

1. Use or create a floor plane and give it a shader material with Use Nodes enabled. The demonstrated plane uses Material.001.
2. Connect Checker Texture output Color to Principled BSDF input Base Color. Use a light Color1 and a gray Color2. The visible Checker Texture has no cable on Vector and no outgoing cable from Fac.
3. Compare Scale 41.100 and 11.100 in camera view. Recommendation. If starting a new material, verify the shader's surface connection in the full graph and choose the scale that reads best on your floor.

Original frame at 515.000 s.

Checker Texture Color feeds Principled BSDF Base Color at Scale 11.100, with the floor pattern visible beneath the walkers.

The receding checks make the depth differences and blur visible. The samples show the Base Color connection, while the downstream material output, exact colors, and floor dimensions remain unspecified.

Expected result: Light and gray checks appear under the walkers, and the density changes as you adjust Scale.

If the floor stays flat gray, verify the material assignment and the Color-to-Base Color connection in the shader graph.

## 31. Inspect the walkers in depth and save the camera setup (08:38–09:01)

1. Scrub the camera view to compare apparent size, edge clipping, and foot placement. Orbit toward a side view to see the upright drawing planes at different depths, then around to an oblique view to inspect the floor footprint and the three passes.
2. Return to Camera Perspective and review the framing with the checker floor visible. Compare the nearby red pass with the green and blue-violet passes farther back. Save a working copy after checking the composition and playback.

Original frame at 535.000 s.

The oblique overview shows the red walker nearest the foreground, the green and blue-violet walkers farther back, and the camera frustum beside the checker floor.

The side and oblique views reveal how the figures are separated in the scene. The camera view reveals how that placement affects cropping and apparent scale. Exact world coordinates and viewport angles are unspecified.

Expected result: In the saved view, the walkers occupy distinct depths, and the larger green figure and smaller blue-violet figure read against the receding checks.

Recommendation. If a walker is unintentionally clipped in your shot, check the camera border at the relevant frame, then adjust the keyed placement or framing and review the pass again.

## Finishing the lesson

Save a working copy after checking the drawing, fill, and travel together. Scrub beyond scene frame 30 to check the repeating poses, then review the foreground, middle, and background passes through the camera. Source: B471 English original, lesson 35. No source URL was supplied.

Source: B471 English original, lesson 35 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
