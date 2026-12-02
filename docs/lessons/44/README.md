# Lesson 44 · Render a camera animation to numbered PNGs

Compare EEVEE and Cycles on a prepared animation, configure a quick render pass, and review a numbered image sequence before preparing the full-resolution output.

**Source and handoff.** B471 English original `44.mp4` opens a prepared village shot at 00:30. If materials are missing, see the [texture repair in lesson 43](../43/README.md). The numbered files visible at 03:25 are the kind of input [lesson 47 imports into the Video Sequencer](../47/README.md). The browser shows `Render/1/` while the configured destination at playback is `Render/2/`. Continuity of the exact files between lessons remains unverified.

**Verified transfer.** The installed [Render numbered PNGs skill](../../../skills/render-numbered-pngs/README.md) applies the camera-to-sequence method to two self-authored animations. Open the [opaque and cutout comparisons](../../../skills/render-numbered-pngs/examples/README.md) to inspect the numbered files, alpha and movement.

**Source method · Numbered PNG animation.** At 02:03–02:53, set base dimensions, scale, playback rate and inclusive frame range. At 03:15–03:55, render into a dedicated folder, open individual PNGs, then review the moving shot. The final panel shows 2560 × 1440 at 25% (640 × 360), square pixels, 24 fps, frames 1–400 in steps of 1, PNG, RGB, 8-bit and 15% compression. For an independent test, open the first, middle and last images, check actual dimensions, channels and bit depth, count the filenames and look for gaps or repeated poses. Set the player to the intended frame rate. If transparency is required, test a separate RGBA render and inspect its pixel alpha over a contrasting background. The closing RGB pass demonstrates an opaque output configuration.

Original frame at 235.100 s.

The closing Blender Render window shows the rendered tractor and driver in close-up, with bright headlight beams, at playback position 196. Output Properties still shows 2560 × 1440 at 25%, 24 fps, Frame Start 1, End 400, Step 1, and PNG with RGB. The demonstrated result is a reviewed test pass. Completion of a full-resolution export remains unverified.

## You will need

The recorded interface shows Blender 3.6.4 and 5.1.0. The EEVEE controls and their locations may vary by version.

Starting scene: Start with an assembled, animated Blender scene that has an active camera, lighting, materials, and resolved external assets. The demonstration uses the already assembled Village_road.blend, with a tractor and driver on a stylized village road. Reproducing the original visuals requires access to that project and the files it references. The instructor also uses a separate sphere scene to discuss transmission and show Cycles settings. To try those comparisons on your own scene, use a material with glass or water and a camera shot with a visible volume. Choose a writable folder for your render passes.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Cycles Viewport sampling | Shown in the sphere test: Noise Threshold 0.1000, Max Samples 4, Min Samples 0, Denoise enabled. |
| Cycles Render sampling | Shown in the sphere test: Noise Threshold 0.0100, Max Samples 10, Min Samples 0, Time Limit 0 s, Denoise enabled. The final sample cap remains unknown. |
| EEVEE sampling and Raytracing | Shown in the village scene: Viewport Samples 16, Render Samples 64, Raytracing enabled. |
| EEVEE Volumes → Resolution | 1:8 shown as active. 1:2 is the finer option proposed for comparison. |
| Output dimensions and scale | 2560 × 1440 with Aspect X and Y both 1.000. The lesson shows 100% for the base size and 25% for the test, which yields 640 × 360. |
| Frame Rate and Frame Range | 24 fps. Frame Start 1, End 400, Step 1. The instructor suggests testing the first 100 frames as an example. |
| Image sequence output | The closing setup shows PNG, RGB, Color Depth 8, and Compression 15%. An earlier PNG setup shows RGBA. |

## 1. Identify the camera shot and plan test passes (00:00–00:30)

1. Open your prepared scene and identify the camera shot you intend to render. In the demonstration, Village_road.blend is already assembled when the solid camera view appears.
2. Plan to render and review several tests before delivery. The instructor describes making three or four passes before finalizing.

Original frame at 30.000 s.

The prepared Village_road.blend camera view in solid shading.

The camera shot gives you one view to return to when comparing engines and output settings. The preceding Explorer view shows House_on_tree with Renders highlighted. Its relationship to Village_road.blend is unclear.

Expected result: You can identify the active shot and the foreground subjects you will inspect in the tests. The example shows the tractor, seated figure, grass, trees, and road.

If your viewport shows a different angle, switch to the active camera view before comparing renders.

## 2. Locate Render Engine and switch to EEVEE for the first preview (00:31–00:49)

1. Open Render Properties and locate Render Engine.
2. On a working copy of your scene, choose EEVEE for the first rendered material preview. The lesson shows Cycles selected with the engine menu open and then shows EEVEE active at the same timeline frame.

Original frame at 42.000 s.

Render Engine is open in Blender 5.1.0 with Cycles selected.

Render Properties changes with the active engine. Keeping the camera and timeline frame fixed gives you comparable views as you switch engines.

Expected result: Render Engine reads EEVEE and the camera is still on the shot you selected. The demonstration holds timeline frame 66.

If the engine menu is out of view, return to Render Properties and scroll to the top of the panel.

## 3. Compare material behavior in EEVEE and Cycles (00:50–01:12)

1. Inspect the colored EEVEE camera preview and look closely at surfaces that matter to the shot. The instructor moves in on the tractor front and wheel, then shows a wider Cycles preview at the same timeline frame.
2. Check toon shading, Solidify-based effects, and complex normal maps if your scene uses them. The written reference identifies Solidify. The spoken caption refers to a ‘3D Modifier’, and the demonstration leaves the modifier stack and tractor material wiring unresolved.
3. For transmission, examine the separate sphere example. The instructor suggests trying Cycles for water or glass. Recommendation for your own asset: compare the same frame and lighting in both engines and let each preview settle before judging the result.

Original frame at 65.000 s.

The village shot in Cycles with GPU Compute, still sampling at timeline frame 66.

The tractor and sphere scenes test different concerns. The tractor illustrates how surface normals can read differently between engines. The spheres illustrate the transmission case the instructor discusses.

Expected result: You can choose an engine after inspecting the surfaces visible from your camera. The original sphere materials and a matched pair of sphere renders remain unavailable.

If lighting, framing, or geometry differs between your two previews, restore matching conditions before judging the material response.

## 4. Use a low Cycles sample cap for tests (01:13–01:22)

1. In the separate Cycles sphere scene, open Render Properties → Sampling. The shown Viewport setup has Noise Threshold 0.1000, Max Samples 4, Min Samples 0, and Denoise enabled.
2. Read the separate Render group. The test uses Noise Threshold 0.0100, Max Samples 10, Min Samples 0, Time Limit 0 s, and Denoise enabled. Both Noise Threshold controls are enabled.
3. The render denoising controls show OpenImageDenoise, Passes set to Albedo and Normal, Prefilter set to Accurate, Quality set to High, and Use GPU checked. Device is GPU Compute in this example.
4. For your shot, raise Render → Max Samples after testing if the render needs more samples. Choose the final cap from the remaining noise and the detail you want to retain. The last readable demonstration cap is 10. The cursor obscures the field in the later view.

Original frame at 74.000 s.

The separate sphere scene alongside the Cycles sampling and denoising settings.

The Viewport and Render caps apply to different jobs. The example keeps both low for testing and leaves the final render cap for the actual shot.

Expected result: You can read the interactive cap under Viewport and the output cap under Render. A representative render lets you judge whether your chosen output cap is sufficient.

If a render remains noisy after an adjustment, check that you edited Max Samples under Render, then repeat the representative test.

## 5. Check EEVEE Raytracing on the village shot (01:23–01:31)

1. Return to the village scene. With EEVEE active, locate Raytracing in Render Properties and enable it if needed. The checkbox is already on in the demonstrated view.
2. Inspect the tractor, grass, and road in the rendered camera view. The displayed Viewport Samples and Render Samples are 16 and 64 respectively.

Original frame at 85.000 s.

The rendered EEVEE camera view with Raytracing checked.

The lesson returns to the village project after using the spheres to show Cycles settings. Inspect the existing shaders in the context of the full shot.

Expected result: Render Engine reads EEVEE, Raytracing is checked, and the colored camera preview is visible.

If Raytracing is missing, verify the active engine and check the control layout in your Blender version.

## 6. Identify a finer EEVEE volume resolution (01:32–01:39)

1. In Render Properties, expand Volumes and open Resolution. The menu shows 1:8 as the active setting. The pointer moves from 1:4 to the proposed 1:2 option while 1:8 stays selected.
2. Recommendation: on a shot with visible fog or light beams, compare a representative frame at 1:8 and 1:2 before choosing the final setting. After making a selection, read the closed Resolution field to confirm it.

Original frame at 97.000 s.

The fog and beams are visible as the pointer hovers over 1:2. The selected row is 1:8.

The menu writes the resolution as a ratio. A finer setting is a choice to test on the volume in your camera shot.

Expected result: In the demonstration, the gray volume fills the lower view while 1:8 remains active. If you apply the finer option to your shot, the closed field should read 1:2.

If the fog or beams are hard to compare, use the same frame and crop for both render tests.

## 7. Choose a widescreen delivery size (01:40–02:03)

1. Open Output Properties → Format. Read Resolution X and Y, %, Aspect X and Y, and Frame Rate. The project shows 2560 × 1440 at 100%, with both aspect fields at 1.000 and Frame Rate at 24 fps.
2. Choose a size for your delivery. The reference slide lists 4320p (8K) at 7680 × 4320, 2160p (4K) at 3840 × 2160, 1440p (2K) at 2560 × 1440, 1080p (HD) at 1920 × 1080, 720p (HD) at 1280 × 720, 480p (SD) at 854 × 480, 360p (SD) at 640 × 360, and 240p (SD) at 426 × 240. The names in parentheses are the slide's labels.

Original frame at 110.000 s.

The aspect-ratio illustration appears alongside the project's existing Format settings.

Use the format reference to choose the base dimensions. The percentage in the next step scales those dimensions for a quicker test.

Expected result: You have an intended width and height and can recognize the demonstrated square-pixel setup in Format.

For square pixels, verify that both Aspect fields read 1.000 along with the intended dimensions in Resolution X and Y.

## 8. Keep the base dimensions and lower the test scale (02:03–02:28)

1. In Output Properties → Format, enter the Resolution X and Y values you chose. The instructor uses 2560 × 1440, shown at 100%. The earlier 1920 entry has an active text caret with Y still at 1440, so a committed 1920 × 1080 configuration remains unverified.
2. For a quicker pass, lower %. The instructor suggests 20–25% for a large scene and shows 25% with the base resolution still at 2560 × 1440.
3. Recommendation: restore 100% when you want to render at the full base dimensions.

Original frame at 145.000 s.

The test scale is 25% with the base resolution still at 2560 × 1440.

Scaling both dimensions preserves the shot proportions. At 25%, the demonstrated base dimensions yield a 640 × 360 test image.

Expected result: Resolution X and Y retain the chosen delivery dimensions while % reads 25% for the example test.

If your test comes out smaller than expected, compare the base dimensions and % before rendering again.

## 9. Set Frame Rate for playback (02:28–02:46)

1. In Format, choose the Frame Rate required by your delivery. Use 24 fps to follow the shown example. The instructor discusses 30 and 60 fps in the context of games and gameplay recordings.
2. Recommendation: review your motion at the intended delivery frame rate.

Original frame at 150.000 s.

Frame Rate reads 24 fps in Format.

Frame Rate determines how quickly the numbered animation frames play back.

Expected result: Frame Rate shows the delivery value you chose. In the demonstration it shows 24 fps.

If playback feels too fast or too slow, verify the frame rate used for the pass and for playback.

## 10. Limit the test to a useful frame range (02:46–02:53)

1. In Frame Range, choose the part of the shot you want to review. The project shows Frame Start 1, End 400, and Step 1.
2. For the first 100 frames of a shot that starts at 1, use Frame Start 1, End 100, and Step 1. The instructor suggests this shorter pass. The displayed project range remains 1–400.
3. Record the full range before changing it so you can restore it for delivery.

Original frame at 170.000 s.

The original range of frames 1–400 is visible while the instructor suggests testing the first 100 frames.

A shorter range lets you review motion and lighting before investing time in the entire shot.

Expected result: The Frame Range fields cover the section you intend to inspect. Start 1 through End 100 with Step 1 schedules 100 frames.

If the test skips frames, check Step and confirm that both endpoints cover the action you meant to review.

## 11. Give each render pass its own folder (02:53–03:04)

1. In Output, click the folder icon to open Blender File View. Choose a writable project folder for your renders and use a subfolder for the current pass.
2. Use names you can recognize during review. The instructor gives 01-test and 02-test as examples. The browser shows existing folders named 2 and 1.
3. Choose the pass folder, click Accept, and read the last folder name in the Output field to verify the destination.

Original frame at 180.000 s.

Blender File View shows the project's Render directory and its existing pass folders.

A dedicated folder keeps each test together and makes it easier to identify the sequence during playback.

Expected result: The Output field points to the pass folder you intend to inspect after rendering.

If you could overwrite a previous pass, check that the final folder in Output is the new pass folder before rendering.

## 12. Try FFmpeg Video when you want a direct movie (03:05–03:15)

1. For a short pass you want to save as one movie, choose FFmpeg Video in File Format. The narration uses about 50 frames as an example of a short shot. Choose the container, video codec, and audio settings for your own output.
2. If you use this option, let the render finish and verify that the movie plays. To continue with the sequence workflow, switch to PNG in the next step.

Original frame at 195.000 s.

The File Format menu is open with PNG highlighted while FFmpeg Video is still active.

FFmpeg Video encodes the pass as a single movie. The instructor cautions that an interrupted movie may be unavailable for review.

Expected result: File Format reads FFmpeg Video and the Encoding controls are available. If you render this option, the resulting movie should open and play.

If you need individually readable frames during a test, use the PNG sequence workflow in the next step.

## 13. Render a PNG sequence and inspect the numbered files (03:15–03:39)

1. Choose PNG under Image in File Format. Use RGB for the setup shown at playback, or choose RGBA if your own sequence needs an alpha channel.
2. Render your chosen range. Recommendation: use Render → Render Animation to start the configured pass, then open the destination folder and check the numbered PNGs.
3. If a problem interrupts the pass, keep the readable frames and locate the first missing or affected frame before choosing a rerender range.

Original frame at 205.000 s.

Explorer shows numbered PNG thumbnails in the project's Render/1/ folder.

A sequence saves frames individually for inspection and rerendering. The file browser example shows Render/1/. The earlier Blender Output field showed Render/2/.

Expected result: Your chosen pass folder contains individually readable, numbered PNGs. Check the range by filename. The demonstrated folder view shows examples including 0001.png, 0002.png, and 0203.png.

If the numbers are missing or out of the expected range, verify the Output folder and Frame Range before restarting the pass.

## 14. Review the rendered animation and repeat the test (03:40–03:55)

1. With the sequence available, use Render → View Animation to review the pass. The caption names View Animation. The demonstration shows a separate Blender Render window.
2. Watch the wide road view progress to the close-up of the tractor and its headlights. Check that the playback comes from the pass you meant to review, especially if you have several output folders.
3. Fix any problems and repeat the test. For delivery, confirm the full frame range and output destination, restore the intended scale, and render the approved setup.

Original frame at 230.000 s.

The rendered tractor and headlight beams at playback position 186 during the review.

Playback lets you evaluate the shot across time. The final visible state is still a 25% PNG test, and completion of a full-resolution export remains unverified.

Expected result: The rendered preview advances through the saved shot and lets you identify what needs changing before another pass.

If playback shows an older render, verify the current Output path and check that the expected frame numbers exist in that folder.

## Finishing the lesson

Save a working copy of your configured scene. After approving the test in playback, confirm the intended output destination, restore the full frame range and delivery scale, and render the approved setup. Source: B471 English original, lesson 44.

Source: B471 English original, lesson 44 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
