# Lesson 46 · Compare motion blur, focus and color on a camera shot

Compare two motion-blur renders of the same animation frame, focus a camera first by distance and then with an Empty, and preview how the view transform and tone controls affect the shot.

**Source and handoff.** B471 English original `46.mp4`. Start with motion across the active camera and subjects at different distances. The `Village_road.blend` examples revisit the village subject shown in [lesson 44](../44/README.md). Camera focus here is a separate route to selective blur from the [depth-pass composite in lesson 45](../45/README.md). The final viewport grade and its use in [lesson 47's edit](../47/README.md) remain unverified.

**Candidate method · Same-frame motion-blur stills.** At 00:16–00:43 the instructor renders scene frame 48 with `Shutter` at 1.00 and 0.34. To compare the effect on a new moving object, save both stills at the same dimensions, with the same camera, frame, lighting and color settings. Reopen them and compare one high-contrast moving edge at identical magnification. The recording uses different crops and gives no file format or measured blur width. Camera focus and color comparisons follow at 00:44–01:42. Their accepted final settings depend on the shot.

Original frame at 34.000 s.

The original frame shows the wide Render Result for frame 48 after the second Shutter setting, with the seated figure, tractor and headlight beams, curving road, and distant landscape. The later focus exercise shows the foreground becoming more legible as the focal plane moves. The color exercise ends on a dark Standard camera viewport with overlays hidden. The footage ends at that preview, leaving the approved grade, saved state, and any combined final render unconfirmed.

## You will need

The footage shows the motion-blur and Color Management comparisons in Blender 3.6.4. The main camera-focus demonstration is in Blender 5.1.0. Motion Blur controls can vary with Blender version and render engine. The visible legacy controls are consistent with Eevee, although the engine selector is outside the captured area.

Starting scene: You will need an existing animated Blender scene with an active camera, visible motion around a frame you can render, and subjects at different distances from the camera. Choose a composition with both bright and dark detail for the color comparisons. The demonstration opens an already assembled countryside shot in Village_road.blend with a seated figure, a tractor and driver, a road, and a distant landscape. Reproducing that specific shot requires the original project and any external assets it references. Use your own scene for practice and add the focus Empty during the exercise.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Motion Blur comparison | Timeline frame 48. Position Center on Frame, Shutter 1.00 then 0.34, Background Separation 100.00, and Max Blur 512 px. The Steps value is obscured. |
| Manual Depth of Field samples | Timeline frame 66. Focus on Object empty. Focus Distance 1.57 m and 26.09 m at F-Stop 2.8, then 29.57 m at F-Stop 0.1. |
| Focus target sample | Empty.002 with Display As set to Plain Axes and Size 1 m. The populated Focus on Object field and the Empty's final position are unconfirmed. |
| Color Management baseline | Timeline frame 48. Display Device sRGB, View Transform Standard, Look None, Exposure 0.000, Gamma 1.000, Sequencer sRGB, and Use Curves enabled. |
| Exposure and Gamma samples | Exposure −0.930 with Gamma 1.791, then Exposure 0.558 with Gamma 1.721, then Exposure −4.093 with Gamma 1.721. The exact curve point coordinates are obscured. |

## 1. Identify the edges that reveal motion blur (00:00–00:15)

1. Compare the two foreground tree trunks marked by arrows with the clearer figure in the middle of the forest example.
2. Recommendation. Choose a similarly readable edge on a moving object in your own shot, such as a head, shoulder, or prop silhouette.

Original frame at 14.000 s.

Arrows mark the softened foreground tree trunks on either side of the central figure.

A recognizable edge gives you a consistent place to judge directional smear in the two renders.

Expected result: You can identify the softened tree edges and name an edge to inspect in your Blender scene.

Recommendation. If the edge blends into the background before you start, choose a silhouette with more contrast.

## 2. Set the baseline Shutter at a fixed animation frame (00:16–00:21)

1. Open the active camera view and choose a timeline frame with visible action. The demonstration uses frame 48 of Village_road.blend.
2. In Render Properties, open Motion Blur and enable it if needed. The demonstration panel already shows it enabled. Its baseline is Position Center on Frame, Shutter 1.00, Background Separation 100.00, and Max Blur 512 px.
3. Render the chosen frame for the baseline comparison.

Original frame at 20.000 s.

The camera view of frame 48 beside the baseline Motion Blur settings in Blender 3.6.4.

Both renders use the same frame so the animation poses and camera composition can be compared directly. The watermark obscures the demonstrated Steps value. The command used to launch the render is unconfirmed.

Expected result: The active camera frames the intended subjects and the baseline render is ready to inspect.

Recommendation. If your render engine exposes different options, record the available values and keep them fixed between the two Shutter tests.

## 3. Inspect a repeatable crop of the baseline render (00:22–00:27)

1. Inspect the seated figure's outline, beard, and newspaper in the baseline Render Result. Locate the tractor and driver as additional landmarks.
2. Recommendation. Keep the baseline image available and record the crop and magnification so you can return to the same edges in the second render.

Original frame at 26.000 s.

The baseline Render Result at frame 48 shows the seated figure, newspaper, and tractor in a close view.

The close view gives you identifiable edges to revisit. The dotted headlight beams are already part of the scene, so use the figure or prop outline as your comparison edge.

Expected result: You can locate a specific edge and see where it softens in the first render.

Recommendation. If the headlight effects dominate the view, move the comparison crop to the shoulder, beard, or newspaper edge.

## 4. Lower Shutter and render the same frame again (00:28–00:43)

1. Return to Motion Blur and lower Shutter from 1.00 to 0.34. Keep the other render settings fixed and render frame 48 again.
2. Inspect the wide result, then zoom back to the seated figure. Recommendation. Match the first render's crop and magnification when you compare the beard, shoulder, and newspaper.
3. Return to the camera view for the Depth of Field exercise.

Original frame at 30.000 s.

Shutter reads 0.34 with the timeline still at frame 48.

Shutter measures the exposure interval in frames. At the same image-space speed, a shorter interval generally produces less motion smear. The caption at 00:36 describes the opposite relationship. The two supplied close-ups use different crops and magnifications, so they cannot settle how much the blur changed. [Blender 3.6 Eevee Motion Blur manual](https://docs.blender.org/manual/de/3.6/render/eevee/render_settings/motion_blur.html)

Expected result: The two Render Results show the same animation frame, and you can inspect the same moving edge at the same scale to choose a Shutter for your shot.

Recommendation. If the comparison is ambiguous, fix the crop, magnification, and render resolution before judging the edge. Time both renders locally if speed affects your choice.

## 5. Enable Depth of Field for a manual-focus preview (00:44–00:52)

1. Select the active Camera and open Camera Data Properties. Enable Depth of Field and leave Focus on Object empty.
2. Use Focus Distance to place the focal plane. In the Blender 5.1.0 example at frame 66, it starts at 1.57 m with F-Stop 2.8. Compare the resulting softness with the sharper camera view earlier in the sequence.

Original frame at 52.000 s.

Camera.001 shows Depth of Field enabled, no focus object, and a short Focus Distance of 1.57 m.

With Focus on Object empty, Focus Distance sets the depth of the focal plane. The near distance in the example leaves the tractor, seated figure, and landscape visibly soft. The camera settings for the preceding sharper viewport are unconfirmed.

Expected result: Depth of Field is enabled and changing Focus Distance can shift the zone of sharpness in your camera preview.

Recommendation. If the subjects are all soft, increase Focus Distance toward the intended subject before changing F-Stop. If the preview shows no change, use a rendered camera preview or compare test renders.

## 6. Move the focal plane and adjust F-Stop (00:53–01:05)

1. Increase Focus Distance with the camera view visible. The demonstration passes 26.09 m at F-Stop 2.8 and later shows 29.57 m at F-Stop 0.1.
2. Compare the tractor and seated figure with the rooflines, hills, and clouds. Recommendation. Choose Focus Distance for your subject and scene scale, then adjust F-Stop on its own to judge how much separation you want.

Original frame at 62.000 s.

At Focus Distance 29.57 m and F-Stop 0.1, the figures and tractor read more clearly than the distant clouds.

Focus Distance determines what depth is sharp. Lower F-Stop values strengthen blur away from that depth. [Blender camera manual](https://docs.blender.org/manual/en/3.6/render/cameras.html)

Expected result: The intended subject gains edge detail as the focal plane reaches it, and you can adjust the softness of nearer and farther objects with F-Stop.

Recommendation. If lowering F-Stop makes the subject difficult to read, refine Focus Distance at a higher F-Stop and lower it only as far as the shot needs.

## 7. Use a Plain Axes Empty as the camera focus target (01:06–01:12)

1. Recommendation. To build the equivalent setup in your scene, add an Empty with Display As set to Plain Axes and place it at the depth you want sharp. In the footage, Empty.002 already exists when the eyedropper reaches it.
2. Select the camera. In Depth of Field, activate the eyedropper beside Focus on Object and pick the Empty. Confirm that the field shows the target's name, then select the Empty in the camera view.

Original frame at 68.000 s.

The Focus on Object eyedropper hovers over Empty.002 while the field still shows the Object placeholder.

A linked Empty lets you adjust the focus plane by moving a target in the scene. The hover, subsequent Empty moves, and focus changes suggest that the instructor linked Empty.002. The selection click, populated field, and creation command are unconfirmed. [Blender camera manual](https://docs.blender.org/manual/en/3.6/render/cameras.html)

Expected result: Focus on Object shows the name of the Empty you added. You can select the Empty and move it independently of the camera.

Recommendation. If the field still reads Object or lists a different object, select your Empty again with the eyedropper and confirm its name before moving it.

## 8. Move the Empty through the depth of the shot (01:13–01:19)

1. Keep the camera preview visible while moving the selected Empty. Compare the heavily softened view at 01:14 with the later global Y move, where distant forms become clearer.
2. Recommendation. Move the target toward or away from the camera along a direction that changes its depth in your scene. Watch the tractor tires, road, and cloud edges, or equivalent landmarks, and stop where your intended subject reads clearly.

Original frame at 78.000 s.

The preview becomes clearer while Empty.002 is moving along global Y.

The demonstration's translations show how much the Empty moves in that scene. The later number is a live displacement. The absolute and final committed coordinates are unconfirmed.

Expected result: Moving the Empty changes which depth appears sharp, and the chosen target placement keeps the intended subject legible.

Recommendation. If focus stays fixed, check Focus on Object and move the Empty in a direction that changes its distance along the camera's view.

## 9. Record Standard as the color comparison baseline (01:20–01:29)

1. In the camera view, open Color Management and note the current View Transform. Preview Standard. The footage returns to the Blender 3.6.4 shot at frame 48 with Standard already visible.
2. Record the baseline before adjusting tone. The example shows Display Device sRGB, Look None, Exposure 0.000, Gamma 1.000, Sequencer sRGB, and Use Curves enabled.
3. Recommendation. If your version offers Filmic or AgX, preview it from the same camera view before returning to Standard. Compare the sky, hills, headlight highlights, and road.

Original frame at 88.000 s.

Color Management shows Standard and the baseline Exposure and Gamma beside the frame 48 camera view.

A recorded view transform and tone baseline lets you return to the same display state after each comparison. The open menu visibly includes Filmic. The narration appears to refer to AgX as well, while the preceding active transform remains unconfirmed.

Expected result: View Transform reads Standard, and you can restore the sampled Exposure and Gamma values for the next comparison.

Recommendation. If the scene opens with a different look, record that state before applying the comparison settings so you can restore it later.

## 10. Compare Exposure, Gamma, and the combined curve (01:30–01:42)

1. With Standard active, preview the demonstrated Exposure and Gamma pairs in sequence. Start with −0.930 and 1.791, then compare 0.558 and 1.721 with the darker −4.093 and 1.721 sample.
2. Inspect the combined C curve under Use Curves as its shape changes. Use the visible change in tone for comparison. The exact curve coordinates and the order of individual edits between samples are partly obscured.
3. Recommendation. On your own shot, adjust Exposure, Gamma, and the curve individually near the end of the workflow. Hide viewport overlays when they obscure the image, then review the sky, grass, and road in a test render before choosing the balance.

Original frame at 102.720 s.

The closing camera viewport has overlays hidden and shows the dark Standard comparison at Exposure −4.093 and Gamma 1.721.

The bright and dark samples show how far the displayed tone can shift. The closing view records the dark comparison state. The approved grade and final render remain unconfirmed.

Expected result: You can see how tonal adjustments change highlights and shadow detail, identify a setting that suits your own scene, and restore the recorded baseline if needed.

Recommendation. If important detail becomes hard to read, restore the baseline and change one control at a time to identify which adjustment caused the shift.

## Finishing the lesson

Keep the two same-frame renders for the Shutter comparison. Set the camera focus for your chosen subject, then judge the color adjustments on the same composition. Recommendation. Save a working copy once you have chosen values for your scene and keep the baseline settings available for comparison. Source: B471 English original, lesson 46. No public source URL was supplied.

Source: B471 English original, lesson 46 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
