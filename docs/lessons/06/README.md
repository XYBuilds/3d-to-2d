# Blender Rendering, Modifiers, and Face Materials

B471 English original · `6.mp4` · 631.21 s · [Extraction receipt](run.json)

Use the lesson’s cube and wolf demonstrations to compare EEVEE and Cycles, control focus and glow, configure render output and World lighting, and see how modifier order and per-face materials affect a mesh.

Original frame at 631.110 s.

The closing Shading view shows Cube.002 with an opaque peach top quad beside a nearly transparent quad that reveals the colored surfaces inside. Slot 3 is Material.003. Its Principled BSDF connects to Material Output Surface and shows a magenta Base Color, Roughness 0.000, and Alpha 0.011.

## You will need

The footage shows Blender 3.5.1, 4.2, 4.5.0 Beta, and 4.5.2 LTS. Blender 4.1 and 5.1.2 were untested. Follow the control names shown for each demonstration and check availability in your installed build, particularly for EEVEE Raytracing, viewport Compositor options, Glare, and GPU settings. CUDA requires compatible NVIDIA hardware. Available compute devices, GPU denoising, and display backends depend on the system.

**Starting scene.** The lesson opens on an already textured cube in Blender 4.5.0 Beta. It then cuts to a prepared Blender 4.2 scene with a luminous wolf subject named 7, a floor, two ground blocks, and lighting. Later segments use prepared colored-block scenes, including color_boxes.blend, and separate checker cubes in the Shading workspace. No learner files are supplied. Matching the original previews requires the demonstration projects and their referenced media, including the wolf image or material setup and the finished road HDRI. For practice, use a cube or a lit colored-block scene. Add a camera, an emissive subject, and objects at different depths for the focus exercise. Use an animated shot for motion blur, a shaded volume for the Volumes exercise, and a readable local HDRI for the World exercise. For the closing material exercise, use a separate checker cube with an editable grid of top faces.

No learner files supplied.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Opening EEVEE Sampling | Viewport Samples 16 and Render Samples 64 |
| Wolf-scene Raytracing | Method Screen-Trace, Resolution 1:2, Max Roughness 0.000, Denoising enabled |
| Wolf emission and compositor | Emission Strength 18.000 before the compositor walkthrough and 17.320 at the first visible halo checkpoint. At 01:46, `Glare` is set to `Bloom` with `Mix` 0.000 and `Size` 8. |
| Wolf camera focus | 50 mm. Object target 7 with F-Stop 2.8 initially and 0.2 later. With the target cleared, Focus Distance is shown at 10 m, 25.47 m, and 11.58 m with F-Stop 0.2. |
| Cycles GPU Compute Sampling | Viewport Noise Threshold 0.1000 and Max Samples 4. Render Noise Threshold 0.0100 and Max Samples 10. Both Denoise options are enabled in the later view. |
| Cycles CPU denoising example | Viewport and Render Max Samples start at 512 and 4096, then both display 1. Render Denoise shows OpenImageDenoise, Albedo and Normal, and Accurate. |
| Animation output example | 1920 × 1080 base at 300%, Aspect X and Y 1.000, 24 fps, Frame Start 1, End 250, Step 1, PNG RGBA, Color Depth 8, Compression 15% |
| World color example | Hex #EC8F4AFF at Strength 1.000. A separate pale World checkpoint shows Strength 3.700. |
| Cube.001 checker and modifier stack | Checker Scale 1.930 and Principled BSDF Roughness 0.049. The final live stack is Catmull-Clark Subdivision at Levels Viewport 2 and Render 2, followed by X-axis Mirror with Merge 0.001 m. |
| Cube.002 final Material.003 | Base Color Hex #E754CCFF at the preceding color checkpoint. Final Principled BSDF Roughness 0.000 and Alpha 0.011. |

## 1. Confirm EEVEE and compare viewport and render sampling (00:00–00:52)

1. In Render Properties, open Render Engine and confirm EEVEE.
2. Expand Sampling. Read Samples under Viewport and Render separately. Use 16 and 64 as the demonstration reference, then choose and test each count for your own scene.

Original frame at 45.000 s.

EEVEE shows separate Samples fields for Viewport and Render beside the colored cube.

The Viewport and Render subsections let you set separate sample counts for interactive viewing and final output.

**Check.** Render Engine reads EEVEE. Viewport Samples reads 16 and Render Samples reads 64 in the pictured setup.

If you see a different Sampling layout, confirm the selected engine and check which Blender version you are using.

## 2. Compare EEVEE Raytracing in the wolf scene (00:53–01:13)

1. Open the prepared wolf scene or use a stand-in with lit blocks on a floor. In Render Properties, expand Raytracing and compare it disabled and enabled.
2. Recommendation for a repeat test: keep the viewpoint, lighting, and materials fixed while inspecting floor reflections and block contacts.

Original frame at 66.000 s.

Raytracing is enabled and its settings are active in the Blender 4.2 wolf scene.

The viewpoint changes between the recorded off and on frames, so a fixed-view comparison will make individual shading changes easier to judge.

**Check.** With Raytracing checked, Method, Resolution, and the other Raytracing controls become active.

If the two views are hard to compare, return to a fixed angle and repeat the toggle before editing any material.

## 3. Raise Metallic on the right block (01:14–01:20)

1. Select Cube.002 and open Material Properties. Find Material.001 and its Principled BSDF Surface settings.
2. Compare Metallic at 0.000 and 1.000 with Roughness held at 0.500.

Original frame at 77.000 s.

The right block uses Material.001 with Metallic at 1.000.

Holding Roughness steady gives you one material control to compare. The original light Base Color is identifiable by its swatch, with exact components unavailable.

**Check.** The right block’s Material.001 shows Metallic 1.000 and Roughness 0.500 at the second checkpoint.

If the left block changes, confirm that Cube.002 and the intended material slot are active.

## 4. Inspect the wolf’s emission and viewport Compositor options (01:21–01:38)

1. Select the wolf object 7 and inspect Emission in the Shader Editor. Use Strength 18.000 as the observed starting reference and choose a suitable value for a stand-in.
2. Open the rendered Viewport Shading popover and locate Compositor. Recommendation for the upcoming User Perspective test: choose Always. Camera is the option to try for a camera-only preview.

Original frame at 94.000 s.

The rendered Viewport Shading popover exposes the Compositor options, and the shader shows Emission Strength 18.000.

The shader supplies the bright subject. The viewport setting determines where you can preview the compositor effect. The recorded popover highlights Disabled and closes before the selected mode can be confirmed.

**Check.** The bright subject is visible in the rendered viewport, and you know where to enable the compositor preview before building the graph.

If the controls are missing, switch to rendered viewport shading and open its own popover.

## 5. Route the compositor image through Glare and preview Bloom (01:39–01:52)

1. Open Compositing and enable Use Nodes. Connect Render Layers Image to Glare Image, then Glare Image to Composite Image.
2. In Glare Type, choose Bloom as directed in the lesson. Return to the rendered viewport and inspect the halo around the emissive subject.
3. Adjust the material’s Emission Strength to suit the subject. The first visible halo checkpoint shows 17.320.

Original frame at 105.000 s.

The Image links pass through Glare, and Bloom is under the pointer in the open Glare Type menu.

At 01:45 the menu opens with `Streaks` selected. At 01:46 the closed node shows `Bloom`, `Medium`, `Mix` 0.000, a threshold field reading 1.000 and `Size` 8. At 01:48 the bright area spreads beyond the wolf’s silhouette. Choose the amount of glow by comparing the effect on your own subject.

**Check.** The compositor graph passes the scene image through Glare to Composite, and a soft glow extends beyond the subject in the rendered viewport.

If there is no halo, check both Image links, the active Glare Type, the viewport Compositor mode, and the brightness of the emissive material.

## 6. Add a camera and frame the glowing subject (01:53–02:12)

1. Add a camera, or use the camera in your practice scene. Enter Camera Perspective and frame the luminous subject between the two ground blocks.
2. Locate the EEVEE Depth of Field panel in Render Properties. Use Camera Data Properties for the focus setup in the next step.

Original frame at 128.000 s.

Camera Perspective frames the luminous wolf between both ground blocks.

The recorded sequence shows the Add Camera operator and then a framed view. The exact alignment method and camera transforms are unspecified.

**Check.** The camera composition contains the subject, both ground blocks, and visible glow.

If you are still in User Perspective, switch to the active camera before adjusting the framing.

## 7. Enable camera Depth of Field and focus on object 7 (02:13–02:16)

1. Select Camera, open Camera Data Properties, and enable Depth of Field.
2. Set Focus on Object to 7, or pick the intended subject in your own scene. Use the displayed 50 mm lens and F-Stop 2.8 as the initial comparison values.

Original frame at 135.000 s.

Camera Data Properties show object 7 as the focus target and F-Stop 2.8.

The assigned object establishes the focus target. With that assignment in place, the Focus Distance field is dimmed.

**Check.** Depth of Field is checked, Focus on Object reads 7, and Focus Distance is dimmed at 10 m in the demonstration.

If you can edit Focus Distance, check whether the intended object has been assigned in Focus on Object.

## 8. Compare different depths with the subject still assigned (02:16–02:37)

1. Place a separate comparison cube in the upper-right background of the camera view. In the demonstration Cube.003 is moved with global Z locked. Choose a position and depth that work for your framing.
2. Move the wolf subject along global Y and compare the edges of the blocks in Camera Perspective. Treat the visible transform distances as in-progress readouts.
3. Reselect Camera. Compare the later F-Stop 0.2 with the earlier 2.8 and confirm that Focus on Object remains 7.

Original frame at 149.000 s.

The wolf is being moved along global Y in Camera Perspective with the background comparison cube visible.

The background cube gives you an edge to compare independently of the wolf’s glowing silhouette. The final transforms and the timing of the aperture edit are unspecified.

**Check.** A third cube appears above the right ground block in the camera composition. The later camera panel shows F-Stop 0.2 and Focus on Object 7.

If the glow makes the wolf difficult to judge, inspect the block edges and compare objects at clearly separated depths.

## 9. Move the camera’s manual focus through the scene (02:37–02:50)

1. Clear Focus on Object so Focus Distance can be edited. Compare 10 m, 25.47 m, and 11.58 m in that order.
2. Keep F-Stop at 0.2 while comparing the raised block’s edges. Recommendation for another scene: choose distances around its actual subject depths and vary F-Stop in a separate test.

Original frame at 165.000 s.

The elevated right block has a sharper silhouette at Focus Distance 25.47 m.

These frames isolate changes to the displayed manual focus distance while the aperture value stays fixed. The moment when the object assignment was cleared falls between the sampled camera frames.

**Check.** The raised right block is sharper at 25.47 m and softens again at 11.58 m in the recorded shot.

If Focus Distance is dimmed, clear the Focus on Object assignment and check the camera panel again.

## 10. Inspect EEVEE depth-of-field render controls (02:51–02:56)

1. In EEVEE Render Properties, expand Depth of Field and read Max Size, Sprite Threshold, Neighbor Rejection, and Jitter Camera.
2. Recommendation for a quality test: vary one render control while holding the camera framing, Focus Distance, and F-Stop fixed.

Original frame at 174.000 s.

The wolf camera view remains visible with EEVEE’s Depth of Field render controls open.

This panel exposes render-side settings after the focus comparison. The supplied frames establish the displayed values, with individual quality edits unconfirmed.

**Check.** The EEVEE panel exposes the render controls, and the camera view is available for judging changes.

If you see F-Stop and Focus Distance, switch from Camera Data Properties to Render Properties for this inspection.

## 11. Identify motion blur on moving subjects (02:57–03:04)

1. Find Motion Blur in Render Properties and compare the sharp and streaked regions in the car and character illustrations.
2. Recommendation for a repeat test: render the same frame with and without Motion Blur using visible camera or object movement. Choose Shutter for the shot.

Original frame at 180.000 s.

The car illustration compares a relatively sharp street image with a version that streaks the surroundings.

The lesson cuts to the Blender 3.5.1 block project behind the illustrations. The original animation and capture settings for those illustrations are unspecified.

**Check.** A repeat render with sufficient movement shows streaking along the apparent direction of travel.

If both test renders look alike, choose a frame with more visible motion and check that Motion Blur is enabled for the test render.

## 12. Inspect the EEVEE Volumes resolution control (03:05–03:12)

1. Open Render Properties → Volumes and inspect the Resolution choices.
2. Recommendation for a repeat test: use a scene with visible fog, smoke, clouds, or another shaded volume. Hold the material and lighting fixed when comparing Resolution, Steps, or Distribution.

Original frame at 189.000 s.

Volumes is open with Resolution 1:8 selected beside a light-scattering comparison.

A rendered volume gives you something to inspect when you change the quality controls. The pointer is over 1:2 in the menu, while 1:8 remains the displayed selection.

**Check.** The Resolution menu is available, and a practice scene with a shaded volume provides a visible basis for comparing light scattering.

If the scene only contains surfaces, switch to a scene with visible volume shading before judging the controls.

## 13. Toggle Film transparency in the rendered viewport (03:13–03:19)

1. In Render Properties → Film, compare Transparent enabled and disabled in the same rendered view.
2. Choose the state your output requires. With Volumes still open, read its now-visible values as a reference for the previous step.

Original frame at 195.000 s.

Film Transparent is checked and the colored blocks appear against a transparency checkerboard.

The two frames show the same scene objects against a checkerboard and then against the visible pale blue background.

**Check.** Enabling Transparent reveals the checkerboard in the recorded view. Disabling it restores the pale blue background.

If you cannot see a backdrop change, check that the preview uses rendered shading and shows the scene World when Transparent is off.

## 14. Compare Filmic and Standard on the colored blocks (03:19–03:39)

1. Open Color Management and change View Transform from Filmic to Standard to follow the lesson’s texture workflow.
2. Recommendation for a comparison: keep the other color controls fixed and judge the same blocks before and after changing View Transform.

Original frame at 217.000 s.

View Transform reads Standard while the colored-block scene is still using EEVEE.

The narration recommends Standard for the instructor’s texture workflow. Use the look of your own asset and output to choose a transform for another project.

**Check.** The View Transform field displays Standard, with Look None, Exposure 0.000, and Gamma 1.000 in the pictured setup.

If the field still says Filmic, reopen View Transform and select Standard.

## 15. Set separate Cycles viewport and render sampling budgets (03:40–04:03)

1. Change Render Engine to Cycles and open Sampling. Read the Viewport and Render settings separately as the rendered view updates.
2. Use Max Samples 4 for Viewport and 10 for Render to reproduce this demonstration. Compare the noisy initial view with the completed viewport, and inspect Denoise separately in each subsection.

Original frame at 240.000 s.

The wider Cycles viewport reports Rendering Done with separate sample budgets and both Denoise checkboxes enabled.

The shown budgets suit this demonstration. Choose and test the limits and noise thresholds for your own scene and output.

**Check.** The pictured GPU Compute setup shows viewport and render thresholds of 0.1000 and 0.0100 respectively, and both Denoise boxes are checked at the later checkpoint.

If GPU Compute is unavailable, inspect Cycles Render Devices in Preferences as shown in the next step.

## 16. Find Cycles compute devices and the display backend (04:04–04:28)

1. Open Preferences → System → Cycles Render Devices. On compatible NVIDIA hardware, choose CUDA to follow the demonstration and enable the devices you intend to use.
2. Under Display Graphics, inspect Backend. The example progresses from OpenGL to Vulkan. If you test a different backend, check the installed build for a restart prompt and verify the setting afterward.
3. Return to Render Properties and check the scene’s Cycles Device selection.

Original frame at 255.000 s.

System Preferences show CUDA and two checked compute devices, with the Display Graphics Backend still at OpenGL.

Cycles Render Devices selects hardware for rendering. Display Graphics Backend is a separate preference. The later view confirms Vulkan in the field, with restart completion and any performance change unverified.

**Check.** On supported hardware, your enabled compute devices are listed and GPU Compute is available in Render Properties. The display backend appears under Display Graphics.

If a device or backend is absent, use an option available in your installed build and driver setup.

## 17. Read the CPU example’s render denoising baseline (04:28–04:48)

1. In the Blender 3.5.1 Cycles CPU example, open Sampling and read the Viewport and Render fields in the main Properties panel.
2. Expand Render Denoise and inspect Denoiser, Passes, and Prefilter. Recommendation for another asset: inspect both flat areas for grain and small details for excessive smoothing.

Original frame at 273.000 s.

The CPU example shows OpenImageDenoise with Albedo and Normal and Accurate in the expanded Render Denoise settings.

The overlaid reference has its own sample value. Use the main scene’s settings as the baseline for the following low-sample experiment.

**Check.** The main scene shows Viewport Max Samples 512 and Render Max Samples 4096, with only Render Denoise enabled.

If you read 1024 for Viewport Max Samples, check whether you are looking at the annotated inset instead of the main Properties panel.

## 18. Compare render denoising at a low sample limit (04:49–05:06)

1. Set both Viewport Max Samples and Render Max Samples to 1 for the block-scene experiment. Keep Render Denoise enabled for the denoised run.
2. Use the courtyard split-screen to identify grain on the paving. Recommendation for your own test: render the same frame twice with only Render Denoise changed and compare grain and retained detail.

Original frame at 302.000 s.

A courtyard denoising comparison is overlaid on the Blender Render window, with the block scene’s sample settings visible beside it.

The one-sample limits belong to the CPU block scene. The courtyard overlay leaves its own sampling and denoiser settings unspecified.

**Check.** Both Max Samples fields in the practice setup display 1. In the inset, the right-hand paving shows more visible grain than the left.

If two practice renders cannot be compared directly, render the same frame with the same sample limit, camera, and lighting in both runs.

## 19. Check the final Cycles GPU denoiser settings (05:07–05:15)

1. On returning to the Blender 4.5.0 Beta block scene, read the Viewport and Render sample limits again and expand Render Denoise.
2. Use the displayed render denoiser settings as the reference for this GPU Compute scene. The lesson leaves baking for the hand-painting and texture-baking segment.

Original frame at 315.000 s.

The completed Cycles viewport appears beside the expanded GPU render denoiser settings.

The cut returns to the earlier GPU example, with its own sample limits and both Denoise options enabled.

**Check.** The wide rendered view shows the tiered blocks and bright sphere. Max Samples reads 4 for Viewport and 10 for Render.

If you see one sample or Device CPU, check which demonstration scene you are reading.

## 20. Set output dimensions, pixel aspect, and resolution scale (05:17–05:54)

1. Open Output Properties → Format. Use Resolution X and Y for the base pixel dimensions and Aspect X and Y for the pixel aspect.
2. Use the percentage control to scale the output. The narration gives 30% and 50% as draft examples and 300% as a final-render example. Choose a scale suited to the output you need.

Original frame at 354.000 s.

The base resolution reads 1920 × 1080 and the committed percentage is 300%.

This checkpoint corresponds to 5760 × 3240 for the full frame, calculated by scaling each base dimension by three. Earlier cuts show different base sizes and a draft value still in text entry.

**Check.** The base dimensions, pixel aspect, and committed percentage match your intended image size.

If the effective dimensions are unexpected, check the percentage as well as Resolution X and Y.

## 21. Set Frame Rate and the animation range (05:54–06:04)

1. In Format, check Frame Rate and use 24 fps to match the example.
2. Under Frame Range, set Frame Start and End for the animation span. Use Step 1 for consecutive frames.

Original frame at 362.000 s.

Frame Range shows Frame Start 1, End 250, and Step 1.

Choose the frame endpoints and playback rate for your own animation. The demonstration uses the displayed span as a reference for setting up image-sequence output.

**Check.** The panel shows the intended frame rate, endpoints, and render increment.

If a test sequence skips frames, check Step before changing the endpoints.

## 22. Choose a destination for the animation frames (06:05–06:17)

1. Open the folder picker in Output, choose a writable destination, and click Accept.
2. Follow the lesson’s suggestion to use separate test and final folders. Confirm the active path before each sequence if Overwrite is enabled.

Original frame at 375.000 s.

Blender File View is open at the temporary destination while the lesson discusses keeping test and final frames separate.

The footage shows the folder picker open. The destination for your sequence is a learner choice.

**Check.** The Output field points to the intended test or final destination before rendering.

If the Output field still shows your previous path, reopen the picker and accept the intended destination.

## 23. Configure PNG output with an alpha channel (06:18–06:30)

1. In Output Properties, set File Format to PNG and choose RGBA under Color to retain an alpha channel.
2. Recommendation for a transparent background: enable Film → Transparent and verify the saved PNG alpha with a test render.

Original frame at 390.000 s.

The example shows PNG, RGBA, Color Depth 8, and Compression 15%.

RGBA is the spelling on the Blender control. Film Transparent determines whether the World background is transparent in this test.

**Check.** The Output controls read PNG and RGBA, and a transparent-background test image contains the intended alpha.

If the saved image has an opaque background, check both the Color setting and Film Transparent before rendering again.

## 24. Inspect View Layer passes for compositing (06:31–06:46)

1. Open View Layer Properties → Passes and compare the Data and Light sections. Use the head-image illustration to identify separate kinds of render information.
2. Recommendation for your own scene: enable the passes needed for the intended composite and render one test frame to inspect what they contain.

Original frame at 401.000 s.

The 3.5.1 file shows several Data passes enabled alongside a head-image pass comparison.

The recorded layer briefly shows several Data passes checked, then returns to Combined with those extra passes cleared. The original inset’s render settings are unconfirmed.

**Check.** You can identify the enabled passes and inspect their output in a practice render.

If a pass is missing, confirm it was enabled on the View Layer you rendered and render another test frame.

## 25. Compare a flat World Color and Strength (06:47–07:06)

1. Open World Properties → Surface and inspect Background, Color, and Strength. Use the Color swatch to try a tint in rendered shading.
2. Use the orange checkpoint to match the pictured tint. Recommendation for your own scene: change Color and Strength separately to see what each adjustment contributes.

Original frame at 420.000 s.

The World color picker shows the orange tint and the rendered viewport displays its effect.

The example moves from a blue Color picker in Blender 3.5.1 to an orange World and then a bright pale World in Blender 4.5.0 Beta. The order of the edits that produced the pale checkpoint is unspecified.

**Check.** The rendered view shows the chosen World tint and brightness wherever the scene World is visible.

If the background is a checkerboard, check Film Transparent before judging the visible World backdrop.

## 26. Feed a panoramic HDRI into the World Background (07:06–07:19)

1. Use the input beside Background Color to choose Environment Texture for a panorama. Open a readable local HDRI and choose Equirectangular projection.
2. If you work in the World Shader Editor, connect Environment Texture Color to Background Color for the equivalent practice setup. Choose the map and its orientation for your scene.

Original frame at 435.000 s.

An HDR image is assigned under Background Color while the viewport is magenta and Updating Lights.

The intermediate image field identifies one HDRI. The completed road preview appears in the next segment with the World settings outside the frame, so the final map’s identity and the cause of the magenta preview are unconfirmed.

**Check.** When your HDRI is loaded and the World is visible, the panorama appears around the scene and affects its lighting.

If the view stays magenta, check that the image file is accessible and that Blender can open it.

## 27. Distinguish object transforms, display, and ray visibility (07:20–07:38)

1. Select an object and open Object Properties → Transform to read Location, Rotation, and Scale.
2. Under Visibility, inspect Selectable and Show In → Viewports and Renders. Find Wireframe under Viewport Display and Shadow under Ray Visibility where the engine exposes those controls.
3. Recommendation for a practice comparison: test one control at a time. Use a lit mesh with a receiving surface to judge shadow casting.

Original frame at 450.000 s.

The road environment is visible behind the blocks, with Sphere active and Object Properties open.

The footage cuts between an active cube in Blender 3.5.1 and an active sphere in the later road view. The visible values belong to their respective objects, and the recorded frames leave completed visibility toggles unconfirmed.

**Check.** You can locate the controls for selecting the object, drawing it in the viewport, including it in renders, and allowing it to cast shadows.

If a viewport display change leaves the render looking the same, check the specific render or ray control for the effect you want to test.

## 28. Identify the checker material and find Subdivision Surface (07:39–08:04)

1. In the Blender 4.5.2 LTS Shading scene, select Cube.001 and open Add Modifier. Browse Edit and then Generate, where Subdivision Surface and Mirror are visible.
2. Recommendation for standalone practice: make a checker material on a default cube. Connect Checker Texture Color to Principled BSDF Base Color and Principled BSDF BSDF to Material Output Surface. Set the pictured Scale and Roughness and choose magenta and blue swatches visually.

Original frame at 480.000 s.

Add Modifier → Generate lists Subdivision Surface and Mirror on the checker cube.

The demonstration cube begins this segment with the graph already wired. The visible sockets and result support identifying the partly covered node as Checker Texture. Its original numeric color values are unavailable.

**Check.** The angular cube shows broad blue and magenta checks, and Subdivision Surface is available in Generate.

If a practice cube has a flat color, check the Color → Base Color and BSDF → Surface links and use a viewport mode that shows materials.

## 29. Round Cube.001 with a live Subdivision modifier (08:05–08:54)

1. For practice, add Subdivision Surface from Generate and leave it in the stack. Compare the faceted rounded silhouette with the original angular cube.
2. In the Subdivision card, use Catmull-Clark and compare Levels Viewport 0 with 3 while Render stays at 2. Keep Optimal Display enabled. The lesson also identifies Ctrl+1, Ctrl+2, and Ctrl+3 as shortcuts for the corresponding viewport levels.

Original frame at 532.000 s.

The cube is nearly spherical at Levels Viewport 3 while Render stays at 2.

The early rounded views show the visual effect. The later modifier card provides the confirmed mode and levels. Levels Viewport lets you compare the angular source shape with smoother evaluated geometry.

**Check.** At Levels Viewport 0 the checker object is angular. At 3 it is rounded, with Render still reading 2.

If the shape stays angular, inspect the modifier’s viewport toggle and Levels Viewport field.

## 30. Add X-axis Mirror beneath Subdivision (08:55–09:20)

1. Find Mirror in Add Modifier search and add it below Subdivision. Set Levels Viewport to 2 and leave Render at 2 to match the visible stack.
2. In Mirror, enable only X in Axis. Leave Bisect and Clipping off and Mirror Object empty. Keep Merge on at 0.001 m.
3. Inspect the centered geometry before moving it. With Mirror Object empty, the mirror plane uses the object origin and axes.

Original frame at 548.000 s.

Cube.001 has Subdivision above X-axis Mirror, with Merge enabled.

Subdivision evaluates the shape before Mirror. At the centered checkpoint, the evaluated reflection can overlap the source, so the silhouette can still read as a single form.

**Check.** The stack shows Subdivision followed by Mirror, and the centered cube appears as one rounded checker form before the Edit Mode move.

If the wrong axis is enabled or the stack order differs, correct those settings before offsetting the source mesh.

## 31. Translate the source mesh to reveal the mirrored pair (09:21–09:36)

1. Enter Edit Mode on Cube.001, select all source geometry with A, and use G with an X constraint in Global orientation.
2. Move toward negative X until there is a visible gap between the evaluated forms. Choose the displacement from the gap in your scene. The displayed −0.3554 m is an in-progress readout.

Original frame at 570.000 s.

The editable cage surrounds the left form, and Mirror generates the separated right form.

The Edit Mode move offsets the mesh relative to the origin used by Mirror. The final offset is unspecified.

**Check.** Two separated rounded checker forms are visible. Only the source on the left has the orange edit cage, and both modifier cards remain in the stack.

If the forms stay superimposed, confirm that the mesh is selected in Edit Mode and that you are moving it along global X.

## 32. Read Suzanne’s Subdivision, Solidify, and Wireframe stack (09:37–09:47)

1. Use the separate Blender 4.2 Suzanne example to read the modifier order from top to bottom.
2. For practice, use Catmull-Clark Subdivision at Levels Viewport 1 and Render 2, then Solidify in Simple mode with Thickness 0.01 m, Offset −1.0000, and Fill enabled. Add Wireframe last with Replace Original and Even enabled.
3. Choose Wireframe Thickness on your mesh so the openings remain visible. The original Thickness and Offset readouts are partly obscured.

Original frame at 585.000 s.

Suzanne appears as an open lattice with Subdivision, Solidify, and Wireframe in that order.

This cutaway shows another live modifier stack on a separate mesh. The order displayed in the stack is confirmed. The order of the original clicks and edits is unspecified.

**Check.** The lattice follows the head, eyes, and ears with visible openings.

If the openings disappear, inspect the stack order and reduce the Wireframe Thickness on your test mesh.

## 33. Assign separate materials to two adjacent top faces (09:48–10:07)

1. Use the separate angular Cube.002 with an editable top grid. In face-select Edit Mode, open Material Properties and keep the checker Material.001 in the first slot.
2. For practice, select one top quad, choose peach Material.002 in the second slot, and click Assign. Select the neighboring quad, choose red Material.003 in the third slot, and click Assign. Keep the checker on the remaining faces.

Original frame at 607.000 s.

Material.003 is active in the third slot and the selected top quad is beside the visible peach quad.

The slot and face checkpoints support the two assignments. The footage leaves the exact slot-creation and Assign clicks unspecified. Choose colors by the visible swatches for peach and red.

**Check.** Cube.002 has three material slots in the recorded order and two adjacent top quads available for separate edits.

If switching slots leaves the face unchanged, select the intended face, choose the desired slot, and click Assign.

## 34. Inspect Slot 3 and change its Base Color to magenta (10:08–10:26)

1. Return to Object Mode in Shading. Confirm Slot 3 and Material.003 are active and compare the peach and red top quads.
2. In the Shader Editor, trace Principled BSDF BSDF to Material Output Surface. Open Base Color and enter Hex #E754CCFF to match the demonstrated magenta.
3. Check the shader’s separate Alpha input before the transparency edit. At this checkpoint it reads 1.000, and Roughness reads 0.500.

Original frame at 624.000 s.

The Base Color picker shows #E754CCFF on the top quad that was red.

The face assignment lets you edit Material.003 while retaining the neighboring peach material. The Base Color picker and the shader have separately visible Alpha values.

**Check.** The red top quad becomes bright magenta and remains opaque beside the peach quad.

If the peach quad changes, confirm that Slot 3 and Material.003 are active before editing Base Color.

## 35. Make the magenta top quad nearly transparent (10:27–10:31)

1. On Material.003, set Principled BSDF Roughness to 0.000 and its Alpha input to 0.011. Retain the magenta Base Color and the BSDF → Surface link.
2. Orbit to see through the edited quad beside the peach quad. Recommendation for another asset: vary Roughness and Alpha independently, then preview transparency in the target Blender version and renderer.

Original frame at 630.000 s.

Colored surfaces are visible beneath the nearly transparent top quad beside the peach quad.

The available frames establish the final settings and the visible transparency. The order of the Roughness and Alpha edits between checkpoints is unspecified.

**Check.** The neighboring peach quad stays opaque while the edited quad reveals colored interior surfaces. Material.003 reads Roughness 0.000 and Alpha 0.011.

If the quad remains opaque, confirm the active face uses Material.003, check the Principled BSDF Alpha input, and verify the preview in the intended renderer.

## Finishing the lesson

The lesson moves from scene-wide render settings to the evaluated shape of a mesh and then to the surface of one face. Recommendation for practice: save separate checkpoints for the render settings, the editable Subdivision and Mirror stack, and the face-material exercise. Use a short test render to confirm output, focus, and transparency in your Blender version. Source attribution is B471 English original, lesson 6. No source URL was supplied.

Source: B471 English original, lesson 6 (local original)

## Source check and lesson connections

At 01:44 the Blender 4.2 Compositor header reads `Use Nodes`. The visible chain is `Render Layers` output `Image` → `Glare` input `Image`, then `Glare` output `Image` → `Composite` input `Image`. At 01:45 the menu opens over `Streaks`. At 01:46 `Bloom` is active, with quality `Medium`, `Mix` 0.000 and `Size` 8. The threshold field is clipped on screen and reads 1.000. At 01:48 the glow appears in the viewport. For output, 05:49 shows 1920 × 1080 at 300% and 24 fps, and 06:26 shows PNG with RGBA. The scale is a demonstration value. The resolution, file path and transparency needs belong to the output being made.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
