# Lesson 47 · Assemble a PNG sequence and export a portrait comparison reel

Turn a numbered PNG sequence into an editable video in Blender, then use CapCut to add sound and an opening title, compare two renders with an animated diagonal mask, and export a portrait Reel.

**Source and handoff.** In B471 English original `47.mp4` at 00:16–00:38, the Video Sequencer takes numbered PNGs from a prepared render. [Lesson 44](../44/README.md) demonstrates generating that deliverable. Here the Blender project is set to 1920 × 1080 at 24 fps, with frames 1–400. The CapCut clip ends at 00:00:13:09. The source of that shorter edit and the identity of the precise lesson 44 pass remain unverified.

**Verified sequence input.** The [Render numbered PNGs skill](../../../skills/render-numbered-pngs/README.md) supplies the kind of numbered frames imported at 00:16–00:38. Its [koi and moth sequences](../../../skills/render-numbered-pngs/examples/README.md) can be opened at 24 fps. Encoding and the portrait comparison below remain separate candidates.

**Candidate 2D outputs.**

- **Encode a numbered image sequence** (00:16–00:38). Select from the first PNG through the last as one strip, match the scene range to the strip, choose a destination and render the animation using FFmpeg Video. For a 400-frame strip at 24 fps, the expected duration is 16⅔ seconds. Open an independent export and check dimensions, frame count, frame rate, first and last poses and chronological order. The Blender container and codec are unreadable in this segment.
- **Export a portrait render comparison** (02:27–03:52). Align two renders of the same action, key the upper clip's Rectangle mask, then set the canvas to 9:16 and reframe both layers together. The closing export dialog shows 1080P, H.264, mp4, Rec. 709 SDR and 24fps. Reopen a finished sample to check portrait dimensions, frame rate, crop or bars, audio timing and registration on both sides of the moving edge. The final source frame shows encoding at 1.0%.

Original frame at 213.000 s.

The original frame shows the portrait village edit during the diagonal sweep. At project time 00:00:04:05, a slanted band exposes the alternate tractor render inside the finished shot, with black bars above and below the image. The edit also includes a white VILLAGE opening title and layered sound. The last frame shows CapCut encoding the portrait MP4 at 1.0%, so the completed file and its final contents remain unverified.

## You will need

The Blender splash screen identifies version 4.5.0. The tutorial shows CapCut desktop on Windows, and its version is unreadable. Check the shortcuts and audio library in your installed build.

Starting scene: Begin in a fresh Blender Video Editing project with a complete numbered image sequence already rendered to disk. The demonstration uses 0001.png through 0400.png. For the CapCut comparison, you need two renders of the same shot with matching action. The demonstration uses Village_road.mp4 as the finished render and 0001-0400.mp4 as the alternate render with viewport guides and mesh lines. To reproduce the village imagery and exact edit, obtain those media and the relevant project or rebuild the timeline from the media. To practice, use your own numbered frames, paired renders, and audio cues. The shortcut exercise can use any existing editable clip.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Blender output canvas | 1920 × 1080 at 100%. Aspect X and Y are both 1.000. Frame Rate is 24 fps. |
| Blender demonstration sequence | 0001.png through 0400.png. Scene Frame Start 1, End 400, Step 1. File Format shows FFmpeg Video. |
| CapCut video layers | Village_road.mp4 below 0001-0400.mp4. Both start at project time zero and eventually share the displayed end at 00:00:13:09. The upper clip shows Speed 1.2X. |
| Opening title | VILLAGE in white near the center. System and size 15 are visible during initial entry. The finished font and size are unreadable. |
| Rectangle mask | Rotation 30.0° and Feather 0 during the sweep. Animate Position and Size. The initial tall mask is 717 × 2488 at X −1049 and Y 488. |
| Portrait canvas and framing sample | Aspect ratio 9:16. Scale 243%, Uniform scale on, Position X 0 and Y 0, Rotate 0.00°. The demonstrated framing retains black bars above and below. |
| CapCut export | 1080P, Recommended bitrate, H.264, mp4, Rec. 709 SDR, 24fps. |

## 1. Open a fresh Blender Video Editing project (00:00–00:11)

1. On Blender’s splash screen, choose Video Editing under New File.
2. Find the file browser on the left, the Preview above, the Sequencer below, and the output settings on the right.

Original frame at 10.000 s.

The fresh Video Editing workspace has an empty checkerboard Preview and an empty Sequencer.

The Video Editing template opens an empty timeline ready to take the numbered renders as a single strip.

Expected result: You can see the Preview and the Sequencer together, with the output settings at the right.

If Blender opens a 3D viewport and an object timeline, return to the new-file templates and choose Video Editing.

## 2. Set the video resolution and playback rate (00:11–00:16)

1. In the Format panel on the right, set Resolution X and Y, the resolution percentage, Aspect X and Y, and Frame Rate. Match the example with 1920 × 1080 at 100%, both Aspect values at 1.000, and 24 fps.
2. For your own sequence, use its intended playback rate and check that the output canvas fits the rendered images.

Original frame at 15.000 s.

The Format panel is visible at the right, with the pointer at Resolution X.

The resolution and pixel aspect set the video canvas. Frame Rate determines how quickly the numbered frames play.

Expected result: The example uses a 16:9 canvas with square pixels and plays 24 frames each second.

If the image looks stretched after import or plays at the wrong speed, recheck the Aspect fields and Frame Rate against your sequence.

## 3. Import the numbered PNGs as one strip (00:16–00:30)

1. With the pointer over the Sequencer, press Shift+A and choose Image Sequence. Browse to the folder containing your rendered frames.
2. Select 0001.png through 0400.png for the demonstrated sequence. The English narration says to click the first file and Shift-click the last. The caption reads Alt Shift. Confirm that the entire range is highlighted in your file browser.
3. Set Start Frame to 1 and Channel to 1 for the example, then click Add Image Strip.

Original frame at 24.500 s.

The image import browser shows 0001.png selected and the Add Image Strip button.

Importing the numbered files together gives you one strip to scrub and render. The import browser’s initial End Frame display and the scene’s render range are separate from the length you should confirm on the imported strip.

Expected result: One image strip begins at frame 1 on channel 1. Scrubbing the strip changes the displayed image.

If you get a still or a short strip, check the filename order and reimport with the complete sequence selected.

## 4. Render the full Blender image sequence to video (00:30–00:38)

1. Confirm that the imported strip contains 400 images. In Frame Range, set Frame Start to 1, End to 400, and Step to 1. For a different strip, match the scene range to the frames you want to render.
2. Set a destination in Output and click Accept in the file picker. The example displays FFmpeg Video. The Blender container and codec are unreadable, so choose a combination your CapCut build can import.
3. Choose Render → Render Animation or press Ctrl+F12. When your render completes, open the file and check playback before importing it into CapCut.

Original frame at 36.500 s.

The 400-frame village strip is visible with the Output path filled and Render Animation open in the Render menu.

Matching the scene’s render range to the strip controls how much of the image sequence goes into the video. The lesson shows the command and configured range. Blender render completion is unverified.

Expected result: Before rendering, the village is visible in the Preview and the scene spans frames 1–400. After your render, a playable video is available at the chosen destination.

If the rendered video ends early or continues after the last image, compare Frame Start and End with the strip’s first and last frames before rendering again.

## 5. Create an empty CapCut desktop project (00:38–00:50)

1. Launch CapCut desktop and choose Create project, the command named in the English narration.
2. Locate Import at the upper left, the Player in the middle, and the timeline below.

Original frame at 45.000 s.

The empty CapCut project shows Import, a blank Player, and an empty timeline.

The new project gives the rendered picture, audio, and overlays a timeline of their own.

Expected result: The media and timeline areas are empty and ready to receive a clip.

If footage is already present, check that you opened a fresh project before importing the village video.

## 6. Place the finished render on the main video track (00:50–01:05)

1. Drag your playable video into CapCut, or use Import. If it lands in the media bin, drag its thumbnail to the start of the main video track.
2. Scrub the timeline and confirm the picture plays in the Player. The example uses Village_road.mp4 at project time zero.

Original frame at 55.000 s.

Village_road.mp4 appears in the media bin and on the main track, with the village visible in the Player.

This clip becomes the finished picture beneath the title and the later comparison layer. The demonstrated CapCut clip shows 00:00:13:09, shorter than the full 400-frame Blender sequence at 24 fps. The source range used for the MP4 is unverified.

Expected result: The main clip starts at 00:00:00:00 and shows the village as you scrub. Use the actual length of your file when lining up the other layers.

If the video is visible only in the media bin, drag its thumbnail onto the main track and align its left edge with the timeline origin.

## 7. Layer sound effects beneath the video (01:05–01:28)

1. Open Audio. Browse Music or use Search songs or artists for music. To find the demonstrated radio cue, open the sound-effects category and search for radio.
2. Preview a result and use its plus button to add it. Put the cues on separate tracks under the picture. The example shows Machine room 02(1001620) and Radio noise.
3. Select each audio clip and use Basic to inspect Volume, Fade in, and Fade out. The recommended approach is to trim continuous cues to the picture ending and set their levels and fades while listening to the whole mix.

Original frame at 86.000 s.

Machine room 02(1001620) and Radio noise sit beneath the picture, with the Basic controls for Radio noise open.

Separate audio tracks let you trim and balance each cue independently. The demonstrated control values are a snapshot before the later aligned edit.

Expected result: Separate waveforms are visible under the video. The initial example has two cues extending past the picture, so check the ends and listen for any unintended tail.

If a background cue continues past the picture, trim its right edge and replay the last few seconds with the other cues enabled.

## 8. Add the white VILLAGE opening title (01:28–01:43)

1. Open Text → Add text and add Default text at the start of the timeline. Use VILLAGE for the finished title. The initial entry reads Village.
2. Use the text controls to make the title white, bold-looking, and compact. Position it near the center of the opening shot and trim the title to the opening few seconds. Choose the final font and size by comparing the Player with the example.
3. Check the sound layers while playing the opening. By this point the example also includes The voice of a bird sampled in a rural village. Use a comparable cue if the library item is unavailable. The Effects gallery can be inspected, but the applied preset, if any, is unresolved.

Original frame at 96.500 s.

The white uppercase VILLAGE title appears over the wide shot, with the title above the video and the audio below.

The title remains editable on its own track. The initial text settings give a starting point, and the styled frame gives a visual target for the final title.

Expected result: VILLAGE appears near the center during the opening and clears while the picture and sound continue.

If the title stays up too long or is hard to read over the moving shot, shorten its timeline segment and adjust its size or position in the Player.

## 9. Split a clip with the cutter or at the playhead (01:43–02:12)

1. Use an editable clip in the village edit or a separate practice timeline. Press B, check for the blade-shaped cursor, and left-click the intended clip where you want the cut.
2. For a split at the timeline cursor, place the playhead on the desired frame and press Ctrl+B. Check the affected clips when several tracks overlap.
3. Select either resulting segment independently. A split can isolate a section or create an insertion point for another clip.

Original frame at 125.000 s.

The Ctrl+B caption appears over a village timeline that already contains clip boundaries.

The lesson switches to a populated project for the cutter demonstration and then returns to the village timeline for the playhead shortcut. The frames show segment boundaries, while the exact scope of the Ctrl+B split remains unclear.

Expected result: A new boundary appears on the intended clip, and either side can be selected separately.

If the boundary lands on the wrong frame or track, undo the split and recheck the cutter location or playhead and clip selection before trying again.

## 10. Return to Move mode and find the shortcuts list (02:12–02:27)

1. Press A to return to Move, as described in the narration, then select or drag a clip.
2. Look in the upper-right toolbar for the shortcut list. Check the tooltip on the keyboard-shaped icon to the left of Pro in your build before using it.

Original frame at 145.000 s.

CapCut’s upper-right toolbar is visible while the caption discusses the shortcuts list.

Returning to Move lets you handle the segments created in the cutting exercise. The narration describes the list location, and the toolbar icon is a visual lead to verify in your installation.

Expected result: You can select and drag a clip. The shortcut-list control opens the keyboard reference once you identify it.

If a click still behaves like a cut, confirm the active timeline tool. If the shortcut list does not open, verify the toolbar tooltip in your build.

## 11. Stack the paired renders and mask the upper clip (02:27–02:40)

1. Return to the village edit. Keep Village_road.mp4 on the main track and import 0001-0400.mp4 onto the video track directly above it. Align both clips at project time zero.
2. Scrub the overlap and compare the tractor’s movement in both renders. The example shows Speed 1.2X on the upper clip by the time the mask controls are open. Adjust the timing to match the action in your own pair of renders.
3. Select the upper clip and choose Video → Mask → Rectangle.

Original frame at 160.000 s.

Video → Mask shows Rectangle selected on the upper clip, with the alternate render revealed inside the mask.

The upper clip supplies the alternate view inside the rectangle. The lower finished clip remains visible around it.

Expected result: A centered rectangle reveals the alternate render, and the picture outside the rectangle shows the finished render.

If the renders appear in the wrong parts of the picture, check the track order and confirm that Rectangle is applied to the upper clip.

## 12. Make the mask tall and angle it along the left edge (02:40–02:52)

1. Keep the playhead at project 00:00:00:00. In Mask, set Size to 717 × 2488, Rotation to 30.0°, and Feather to 0 for the demonstrated geometry.
2. Set Position to X −1049 and Y 488. For your own shot, use the Player to place the diagonal near the left edge while keeping most of the finished render visible.

Original frame at 170.000 s.

The tall, rotated Rectangle mask sits at the left edge, with its Position, Rotation, Size, and Feather fields visible.

The extra mask height keeps the short ends of the rectangle out of the visible crop, and the rotation gives the comparison a diagonal edge.

Expected result: A small portion of the alternate render is visible at the left, separated from the finished render by a sharp diagonal edge.

If a short edge of the rectangle crosses the image, extend its height and adjust Position until the diagonal edge is the one you see.

## 13. Keyframe the starting mask and narrow the reveal (02:52–03:06)

1. At project 00:00:00:00, click the diamonds beside Position and Size to record the starting mask. Check both diamonds and the marker on the upper clip.
2. Move the playhead forward. Use the displayed sample at 00:00:02:01 as a reference for a narrow left-edge state. It shows X −1234, Y 720, Size 1 × 2488, Rotation 30.0°, and Feather 0.
3. For your edit, choose where the narrow state should occur and verify that both properties have a keyframe there. Scrub back to check that the opening mask keeps its original placement.

Original frame at 175.000 s.

The Size keyframe diamond is filled at project zero, and a marker appears at the beginning of the upper clip.

Position moves the reveal through the image and Size controls how much of the alternate render is visible. The later 00:00:02:01 frame supplies values, while the exact keyframe time for that state is unresolved.

Expected result: The mask changes from the opening left-edge placement to a very narrow reveal and preserves its starting geometry when you scrub back.

If editing the later state also changes the opening, return to project zero and check that both Position and Size have recorded diamonds before setting the later state again.

## 14. Sweep the diagonal band across the shot and out to the lower right (03:06–03:20)

1. Advance the playhead and keyframe Position and Size to widen the reveal into a visible diagonal band. Keep Rotation at 30.0° and Feather at 0 for a sharp edge. The displayed 00:00:10:14 sample is a visual reference for a wide band.
2. Move the band toward the lower-right edge and narrow it to expose the finished render at the end. Use the observed end-state values as a reference and place the exit keyframe where the upper clip is still editable.
3. Scrub from the beginning through the sweep to the end. Trim the upper layer to match the base clip if you want them to end together. The example reaches a shared end at 00:00:13:09.

Original frame at 195.000 s.

At project 00:00:10:14, a broad diagonal band reveals the alternate render through the finished shot.

The lesson confirms both keyframe diamonds at project 00:00:02:14. The wide-band and end frames show mask states you can reproduce visually. Their exact keyframe placements and the gesture used to shorten the upper clip remain uncertain.

Expected result: The alternate view becomes visible through the diagonal band during the sweep. By the end, the finished render fills the visible picture area.

If the band stalls or remains visible at the end, scrub the upper clip and check that Position and Size each change between the left, wide-band, and exit states.

## 15. Change the CapCut project to a 9:16 canvas (03:20–03:29)

1. Click an empty part of the timeline to clear the clip selection. In the project Details panel, click Modify.
2. In Project settings → Details, open Aspect ratio, choose 9:16, and click Save.

Original frame at 205.000 s.

In Project settings, the Aspect ratio menu is open with 9:16 highlighted and Save available.

The change gives the existing layered edit a portrait canvas. Reframe the two videos together after saving the ratio.

Expected result: The Player shows a portrait canvas, and the project Details panel reports 9:16.

If the right panel still shows clip or Mask settings, clear the timeline selection and look for the project Details panel again.

## 16. Reframe both renders together for the portrait crop (03:29–03:35)

1. Select both video layers and use Properties → Transform to apply matching framing. The example shows Scale 243%, Uniform scale on, Position X 0 and Y 0, and Rotate 0.00°.
2. Scrub through the opening, the mask sweep, and the ending. Keep the tractor and road in view and check that the two renders stay registered as the diagonal band passes. Choose the shared scale and position for your footage. The example retains black bars above and below the picture.

Original frame at 215.000 s.

The portrait end preview shows the tractor and road between black bars, with 9:16 confirmed in Details.

Applying the same transform to both video layers keeps matching features aligned across the diagonal edge. Adjusting the shared framing changes how much of the landscape image fits in the portrait canvas.

Expected result: The tractor and road remain visible in the portrait frame, and matching features line up through the sweep.

If details jump across the diagonal, compare both clips’ Scale, Position, and Rotate. If you want the image to fill the canvas vertically, increase the shared scale and recheck the crop throughout the edit.

## 17. Try an optional sticker on its own track (03:35–03:44)

1. Open Stickers and place a graphic above the video layers if you want a callout. The example uses a red arrow pointing at an oval.
2. Position the graphic in the Player and trim its segment around the intended moment. Preview it with the mask sweep before deciding whether to keep it in your export.

Original frame at 220.000 s.

A red arrow and oval sit above the tractor, with an orange sticker segment on a separate track.

The sticker can be timed and positioned independently of the two video layers. Its library name and exact segment bounds are unreadable.

Expected result: The sticker appears over the intended subject only during its segment.

If it covers the tractor or appears at the wrong time, adjust the sticker’s Transform or move and trim its timeline segment.

## 18. Name the portrait MP4 and start the export (03:44–03:52)

1. Click Export in the upper-right corner. Enter a name and use Select Folder to choose a writable destination for your export.
2. Review the settings and start encoding. To match the example, use 1080P, Recommended bitrate, H.264, mp4, Rec. 709 SDR, and 24fps.
3. Wait for your export to finish, then open the MP4 from the chosen folder. Play through the opening title, mask sweep, sound, and any sticker you chose to keep.

Original frame at 232.820 s.

CapCut’s Exporting dialog shows the portrait preview, the MP4 settings, and progress at 1.0%.

CapCut encodes the timeline as one file. The demonstration reaches encoding at 1.0%. The completed export, saved destination, and sticker inclusion remain unverified.

Expected result: Encoding progress appears. When your export finishes, the MP4 opens from your chosen folder and plays through the intended portrait edit.

If you cannot find the export or the picture has the wrong shape, check the selected folder, confirm encoding completed, and verify the 9:16 project before exporting again.

## Finishing the lesson

Keep the CapCut project so the finished render, masked alternate render, title, and audio remain editable. Once your export finishes, open the MP4 from the chosen folder and play through the title, diagonal sweep, and ending with sound. Source attribution is B471 English original, lesson 47, 3 minutes 52.92 seconds.

Source: B471 English original, lesson 47 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
