# Lesson 45 · Composite depth, lettering and masked layers

Use a render's Depth pass to build haze and variable defocus, filter a bright render, bring a material signal into the compositor, and route images and passes to files. Then combine a landscape, an independently adjustable tractor, and a rendered matte that preserves foreground grass at the wheels.

**Source and handoff.** B471 English original `45.mp4`. The input is an active camera render with view-layer passes. [Lesson 44](../44/README.md) covers camera output, and [lesson 46](../46/README.md) separately demonstrates focusing the camera. The village, Suzanne and closing finishing graph are distinct examples. Carry the camera, frame and subject alignment into a layered composite. A direct continuation from the preceding lesson's PNG files is unverified.

**Candidate 2D outputs.**

- **Export the beauty image and a second pass** (04:37–05:32). Trace the connected socket into each `File Output`. At 05:05 the duplicate takes `Alpha`, even though the narration describes depth. For a sample, give the two passes distinct paths, reopen the same frame number from both and verify dimensions, channel values and alignment. The older PNG setup uses RGB to store an image, including a grayscale pass. The 5.1 example at 05:15 uses Multi-Layer EXR with a named Color layer. Open its layer list and inspect the intended signal before claiming a pass was delivered. The footage shows the configuration. Completed files remain unverified.
- **Overlay RGBA lettering** (05:33–06:00). Use the source PNG's `Alpha` with `Alpha Over` and compare the lettering and underlying scenery. Open a test composite and inspect clear, solid and partly transparent areas of the artwork at native size. A transparent *input* leaves the underlying scenery visible. Inspect the saved composite separately if delivery requires a transparent background.
- **Keep foreground grass over a separately graded subject** (06:01–08:00). Check the cast shadow in `Base`, the subject in `Traktor`, and the white silhouette with grass cutouts in `Mask`. At 07:55 trace `Mask` → `Image` into `Alpha Over` → `Fac`. In a sample composite, compare wheel-edge overlap and the ground shadow against a single-layer reference from the same camera and frame. The preview verifies the wiring. The saved still's format and channels remain to be checked.

Original frame at 475.000 s.

The original frame shows the landscape composite with Mask Image wired to Alpha Over Fac. The landscape and tractor remain separate inputs, and foreground grass breaks up the lower wheel edge in the backdrop. A separate Base view earlier in the lesson gives a clearer view of the retained cast shadow.

## You will need

The footage shows Blender 3.6.4, 4.5.0, and 5.1.0. Follow the interface shown for each exercise. The older graphs terminate at Composite, while the 5.1.0 graphs shown terminate at Group Output. The File Output examples also show different controls in 3.6.4 and 5.1.0.

Starting scene: Start with a renderable scene that has an active camera and objects at several distances. The original village-road lesson uses Village_road.blend and later Village_road_compositing.blend. Matching those examples requires the prepared projects and their dependencies, including the tractor and driver, the foreground grass that crosses the wheel outlines, and terrain that receives the tractor's shadow. The effects and Shader AOV exercises use a separate lit Suzanne in styleshaders.blend with bright highlights and an editable material. The lettering exercise uses Text.png, an RGBA overlay. To practice, use comparable scenes, your own RGBA artwork, and writable local output folders. For the View Layer exercise, first render a reference with the subject, shadow, and foreground together from the camera and frame you will use throughout.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Village haze, 01:30–01:55 | RGB Curves uses Standard and B. The selected point is X 0.36889, Y 0.77500, with Fac 1.000. The unlinked Mix Fac is shown at 0.573, 0.273, and later 0.147. |
| Village Defocus and Denoise, 01:50–01:55 | Defocus uses Circular, Angle 1.9°, Max Blur 18.900, Threshold 0.000, and Z-Scale 5.000. Preview is checked. Gamma Correction and Use Z-Buffer are clear. Denoise uses Accurate with HDR checked. |
| Suzanne finishing chain, 02:50–03:35 | Glare uses Bloom, Medium, Strength 0.367, Saturation 1.000, white Tint, and Size 0.100. Anisotropic Kuwahara uses Size 13.000, Uniformity 4, Sharpness 1.000, and the control shown as `Eccentric...` at 1.000 (full label unverified). Radial Lens Distortion uses Distortion 0.000 and shows Dispersion 0.018 and 0.198 during comparison. |
| Shader AOV and displacement study, 04:00–04:25 | The Color Shader AOV is named noise. The visible Subtract Factor is 0.000, and Displace X Scale and Y Scale are both -12.000. The displacement branch is shown in progress. |
| File Output, 04:50 and 05:15 | The 3.6.4 example uses PNG, RGB, Color Depth 8, and Compression 15%. The 5.1.0 example uses Multi-Layer EXR, Float (Full), Codec None, and a Color layer named Output. Choose directories and names for your own files. |
| Tractor correction and matte, 06:55 and 07:55 | The correction trial uses Bright 4.000 and Contrast 0.000. In the final mask view, Traktor Image goes directly into Alpha Over and Mask Image drives Fac. |

## 1. Set up the render and preview routes (00:00–00:30)

1. Open Compositing and enable Use Nodes in the interface shown.
2. Select the scene and view layer for your render in Render Layers. Send its Image through a Reroute to the Image inputs on Composite and Viewer.

Original frame at 20.000 s.

Render Layers sends the same Image to Composite and Viewer.

The two outputs let you inspect the image in Viewer and send it to the final render at the same time.

Expected result: One Image connection leaves Render Layers and branches to both output nodes.

Practice recommendation. Choose the scene and view layer that contain your camera render if your selectors differ from the demonstration.

## 2. Render the camera frame and fit the Backdrop (00:31–00:43)

1. Press F12 to render the current camera frame. Return to Compositing and enable Backdrop.
2. With the pointer over the compositor, press V to zoom the backdrop out or Alt+V to zoom it in.

Original frame at 40.000 s.

The full-color Viewer image sits behind the compositor nodes.

The backdrop lets you inspect the scene while tracing the connections.

Expected result: The village-road camera image is visible behind the graph.

Practice recommendation. If Backdrop is blank, check that Viewer receives Image and that the camera render has completed.

## 3. Enable the Depth pass on the render layer (00:44–01:02)

1. In View Layer Properties, open Passes, then Data. Enable Depth and keep Combined enabled.
2. Locate Image, Alpha, and Depth on Render Layers. Use Depth as the camera-distance signal for the next step.

Original frame at 60.000 s.

The Blender 5.1.0 inset shows Combined and Depth enabled under Passes, then Data.

The later effects need the distance signal in addition to the rendered color.

Expected result: The selected view layer supplies Image and Depth after rendering.

Practice recommendation. Rerender if the current Render Result predates enabling Depth.

## 4. Preview near and far distances in grayscale (01:03–01:25)

1. Connect Render Layers Depth to Normalize Value and Normalize Value to Viewer Image.
2. Keep Render Layers Image connected to Composite Image while inspecting the depth preview.

Original frame at 80.000 s.

Viewer receives the normalized depth while Composite still receives the color render.

The grayscale preview makes it easier to judge which parts of the render will receive different treatment from a depth-driven effect.

Expected result: The tractor and nearby ground read darker, with distant areas reading lighter.

Practice recommendation. If the preview is uniform, check the Depth connection and compare objects at distinctly different distances in a fresh render.

## 5. Tint the depth preview with RGB Curves (01:26–01:33)

1. Connect Normalize Value to RGB Curves Image and RGB Curves Image to Viewer Image. Leave the color render connected to Composite.
2. For the demonstrated tint, choose Standard and B, set the selected interior point to X 0.36889 and Y 0.77500, and use Fac 1.000 with black Black Level and white White Level.

Original frame at 90.000 s.

The B curve and selected point coordinates are visible beside the tinted depth preview.

RGB Curves creates the colored signal used in the haze blend. Individual point settings on the other channels remain unresolved.

Expected result: The preview keeps the near-to-far pattern, with violet-blue nearby tones and paler distant areas.

Practice recommendation. Choose the tint for your render and watch the Viewer preview as you adjust the point.

## 6. Blend the tinted depth into the color render (01:34–01:42)

1. Use Mix in Mix mode with Clamp clear. Connect Render Layers Image to the upper Image input and RGB Curves Image to the lower Image input.
2. Leave Fac unlinked. Compare the demonstration's 0.573 and 0.273 settings, then route Mix Image to Composite Image and Viewer Image.

Original frame at 100.000 s.

Mix combines the render and the depth tint at Fac 0.273. Defocus is present with its sockets open.

Fac controls how strongly the tinted depth contributes to the full-color composite.

Expected result: Viewer shows the scene in color, with a softer tint contribution at the lower Fac value.

Practice recommendation. Choose a Fac that leaves the foreground subject readable in your scene.

## 7. Build a depth-driven blur with Defocus (01:43–01:54)

1. Connect Render Layers Image to Defocus Image and RGB Curves Image to Defocus Z. Keep RGB Curves Image connected to the lower Image input of Mix.
2. Connect Defocus Image to the upper Image input of Mix, replacing the direct Render Layers feed there. The next step shows the completed wiring.
3. Keep Circular and Preview enabled, with Gamma Correction and Use Z-Buffer clear. Compare the initial and later Angle, Max Blur, Threshold, and Z-Scale settings.

Original frame at 110.000 s.

Defocus shows the later blur settings, with processed depth entering Z.

The depth-derived signal controls blur through Z and still supplies the haze through Mix. F-Stop is greyed out in the demonstrated setup, and a numerical focus distance remains unresolved.

Expected result: Defocus receives the original render and the curved depth signal. The upper Mix input takes the blurred image and the lower input takes the tint.

Practice recommendation. Test Z-Scale and Max Blur on your own depth distribution and check that the main subject stays readable.

## 8. Denoise the combined haze and defocus image (01:55–02:04)

1. Check that Defocus Image reaches the upper Mix Image input and RGB Curves Image reaches the lower one. The later graph shows Fac 0.147.
2. Connect Mix Image to Denoise Image. Set Prefilter to Accurate, check HDR, and leave Normal and Albedo open. Branch Denoise Image to Composite Image and Viewer Image.

Original frame at 115.000 s.

The combined Mix feeds Denoise, which supplies both output nodes. The progress indicator shows 0%.

This places Denoise after the two effects. The later viewport close-up identifies stippling around parts of the tractor and lighting as the cleanup target. The amount of finished cleanup remains unverified.

Expected result: The two Mix inputs can be traced to their respective branches, and both output nodes receive Denoise Image.

Practice recommendation. Compare the noisy area with Denoise bypassed after the compositor finishes evaluating each version.

## 9. Choose where to preview compositing in the viewport (02:05–02:33)

1. In the rendered 3D Viewport, open the Viewport Shading popover and locate Compositor.
2. Choose Camera to preview from the active camera or Always to include free viewport navigation. Use Disabled for a comparison if you need to judge the performance cost.

Original frame at 140.000 s.

The Blender 5.1.0 popover shows Disabled, Camera, and Always. The caption points to Camera.

The lesson discusses the cost of viewport compositing and of adding Denoise. The mode retained by the instructor remains unconfirmed.

Expected result: Your chosen mode appears in the popover, and the viewport displays the effect in the relevant view.

Practice recommendation. If the viewport responds slowly, compare with Disabled and add Denoise after tuning the other effects.

## 10. Create a Bloom halo around Suzanne's bright contours (02:34–02:54)

1. Start from the prepared Suzanne camera render or a lit scene with bright contours. Add Glare and connect Render Layers Image to Glare Image.
2. Select Bloom and Medium. Set Strength 0.367, Saturation 1.000, white Tint, and Size 0.100. Connect the Glare node's Image output to Viewer Image and Composite Image.

Original frame at 170.000 s.

Glare in Bloom mode produces a halo around Suzanne and feeds both outputs.

The bright cyan contours provide a clear place to judge the halo. The caption introduces Bloom in older Eevee Render Settings as historical context. The current Glare node's Highlights section is collapsed, so its detailed settings remain unreadable.

Expected result: A soft halo extends past the brightest parts of the crown, ears, and jaw.

Practice recommendation. Use a suitably bright source and inspect the Glare Image output if the halo is difficult to see.

## 11. Soften the brow and eye transitions with Kuwahara (02:55–03:21)

1. Connect Glare Image to Kuwahara Image. Select Anisotropic and set Size 13.000, Uniformity 4, Sharpness 1.000, and the `Eccentric...` control to 1.000.
2. Feed Kuwahara Image into Lens Distortion Image. Trace that link when comparing previews, since a later frame shows Kuwahara with its Image output open.

Original frame at 195.000 s.

The connected route goes from Glare through Kuwahara into Lens Distortion.

Use the bright brow and eye sockets to judge how strongly the filter softens small transitions while retaining larger shapes.

Expected result: The brow and eye area show softened, brush-like color transitions with their larger outlines still recognizable.

Practice recommendation. Compare filtered and bypassed views at the same zoom, then choose Size for your render.

## 12. Add radial color fringing and finish the Suzanne chain (03:22–03:36)

1. Set Lens Distortion to Radial, with Distortion 0.000 and Dispersion 0.198 for the stronger demonstration. Leave Jitter and Fit unchecked.
2. Connect Kuwahara Image to Lens Distortion Image. Route Lens Distortion Image to Viewer Image and Composite Image.

Original frame at 215.000 s.

The complete Suzanne graph feeds the luminous backdrop through Bloom, Kuwahara, and Lens Distortion.

Dispersion changes the visible color separation along bright contours. The earlier bypass view leaves the source of the Lens Distortion input outside the crop. The full graph resolves both ends of the route.

Expected result: The whole Suzanne render appears in the backdrop with visible color separation along high-contrast edges.

Practice recommendation. Compare Dispersion 0.018 and 0.198 at your intended viewing size and choose the amount of fringing for your image.

## 13. Register a Color Shader AOV and match its material name (03:37–04:03)

1. Open the subject's material in the Shader Editor and add AOV Output. The demonstration uses Material.001 on Suzanne.001.
2. In View Layer Properties, open Shader AOV and use the plus control to add a Color pass named noise. Enter noise in the AOV Output Name field.

Original frame at 240.000 s.

The Shader AOV row and the AOV Output Name field both read noise.

The two names identify the same pass so a material signal can be read separately in the compositor.

Expected result: The active view layer lists noise as Color, and its material has an AOV Output named noise with the inputs ready to wire.

Practice recommendation. If you choose a different name, copy it exactly into both fields, including case.

## 14. Write a procedural texture into the noise pass (04:04–04:15)

1. Add Noise Texture and Color Ramp. Connect Noise Texture Fac to Color Ramp Fac, then Color Ramp Color to AOV Output Color.
2. Use the visible 3D, fBM, Normalize, Scale 5.000, and Distortion 0.000 settings as a starting point. Use the pictured RGB, Linear black-to-white ramp. The narration also mentions Voronoi as an alternative signal.
3. Render again and return to the Compositor. Look for noise on Render Layers before wiring the next branch.

Original frame at 250.000 s.

Noise Texture feeds Color Ramp, and the ramp writes into the Color socket of AOV Output.

The AOV carries the remapped procedural texture independently of the beauty Image. Detail and Lacunarity are obscured, Roughness only appears to read 0.500, and the white ramp stop's numeric Pos is unavailable.

Expected result: The shader has a continuous path to AOV Output Color, and a fresh compositor result exposes noise alongside Image.

Practice recommendation. If the socket is missing, check the active view layer, exact pass name, and material assignment, then rerender.

## 15. Set up an AOV-driven Displace branch (04:16–04:28)

1. Add Mix with data type Color and blend mode Subtract. Connect its Result to Displace Vector. Feed Render Layers Image into Displace Image and connect Render Layers noise to A, the socket targeted by the cable in the demonstration.
2. Record the initial settings for comparison. Factor is 0.000, Clamp Factor is checked, Clamp Result is clear, and X Scale and Y Scale are both -12.000. The numeric color of the unlinked B swatch remains unresolved.
3. Practice recommendation. Connect Displace Image to Viewer Image or to Glare Image to test it against the direct image path. Adjust Factor and the two scales while comparing the results.

Original frame at 265.000 s.

The noise cable is aimed at A on Subtract, and Result already reaches Displace Vector. The close-up shows the Displace output open.

This creates a branch for using a material pass to drive image displacement. The visible connection to A is in progress, and the footage in this segment leaves the completed displacement result unconfirmed.

Expected result: The raw image enters Displace Image and Subtract Result enters Displace Vector. For your comparison, Viewer or the finishing chain receives Displace Image.

Practice recommendation. Trace the downstream preview link and vary Factor and the scales if the displayed result looks like the direct Glare path.

## 16. Trace the optional Voronoi material branch (04:29–04:36)

1. In the expanded Shader Editor, follow Texture Coordinate Generated through Mapping to the upper Voronoi Texture Vector. The left Color Ramp reaches B on a Color Mix with Factor 0.200, and its Result drives Mapping Scale.
2. Follow the procedural branches toward the two Voronoi Smoothness inputs. Part of the left Noise Texture cable is concealed, so use the picture as a tracing reference. Each Voronoi Color output goes through a Color Ramp, and the two remapped colors enter A and B on Overlay. Follow Result to the last Color Ramp Fac.
3. Return to the Compositor for the next exercise. The narration calls for disabling the example first. The exact action and the final destination of the last Color Ramp remain unresolved.

Original frame at 270.000 s.

The expanded material shows two procedural branches, their Overlay mix, and the last Color Ramp.

The branch illustrates a more elaborate material signal than the single Noise Texture and Color Ramp. The visible segment ends at the last ramp's outgoing cable.

Expected result: You can trace the two remapped Voronoi colors through Overlay into the final Color Ramp.

Practice recommendation. For a working AOV with known connections, use the simpler Noise Texture and Color Ramp route from the earlier step.

## 17. Configure a PNG File Output in the village compositor (04:37–04:52)

1. Return to the village-road Compositor and locate the Render Layers outputs and the existing depth-driven Mix. Add File Output and open Properties in the Node sidebar.
2. Choose a writable Base Path. To follow the pictured settings, use PNG, RGB, Color Depth 8, Compression 15%, and Follow Scene. Leave Use Node Format and Save as Render checked, with one Image input and File Subpath set to Image.

Original frame at 290.000 s.

The Blender 3.6.4 sidebar shows the PNG File Output configuration and its open Image input.

The node has its own file configuration alongside the existing compositor preview. The full demonstration path is abbreviated on screen.

Expected result: File Output exposes Image and a destination field while the existing graph continues to feed Composite and Viewer.

Practice recommendation. Select the File Output node before opening the Node sidebar if its destination settings are absent.

## 18. Send the raw Image and a second pass to separate nodes (04:53–05:06)

1. Connect Render Layers Image directly to the first File Output Image input. Duplicate File Output for the additional signal.
2. For the pictured wiring, connect the middle Render Layers socket, Alpha, to the duplicate. For the narrated Depth exercise, choose the Depth socket and a format suitable for the values you intend to store.

Original frame at 305.000 s.

The first File Output receives Image. The second receives Alpha, and Depth still enters Normalize.

The narration discusses Depth. In the visible duplicate, the cable originates at Alpha. Follow the socket label when choosing what to write.

Expected result: Each File Output node has a source you can trace to the intended Render Layers socket.

Practice recommendation. For a viewable grayscale depth study, use Normalize Value as the source. For raw distance data, keep the Depth signal and choose a suitable floating-point format.

## 19. Set a subfolder and add another File Output input (05:07–05:12)

1. Give File Output.001 the subfolder you want under Base Path. The demonstration appends depth beneath Render/2/.
2. In Properties in the Node sidebar, click Add Input. Name the additional input, edit its File Subpath, and wire the pass you intend to export. The example shows the name still being edited.

Original frame at 311.000 s.

File Output.001 points to the depth subfolder and shows a new input with its name being edited.

Base Path sets the destination folder. The input's File Subpath establishes its file naming beneath that folder, and the incoming wire establishes the signal.

Expected result: The node has two entries with traceable names, and each entry you intend to write receives its chosen signal.

Practice recommendation. Trace the upstream socket after naming the folder. The pictured depth folder still belongs to the node whose original input receives Alpha.

## 20. Configure a Multi-Layer EXR in Blender 5.1 (05:13–05:20)

1. In File Output Properties, select Multi-Layer EXR. Under Layers, use the Color socket named Output for the processed image. Add other layers only as needed and connect the intended signal to each.
2. Route Sensor Noise Image to File Output Output alongside its existing Group Output and Viewer connections. Match the pictured Node Format with Save as Render checked, Float (Full), Codec None, and Interleave clear.
3. Open the destination picker to choose your directory and filename. The visible filename progresses from file_name to file_name_1.

Original frame at 315.000 s.

The processed image feeds Group Output, Viewer, and the Color layer on File Output.

In this example, one linked Color layer illustrates the Multi-Layer EXR setup. The file browser shows destination selection in progress, and a rendered EXR remains unverified.

Expected result: The processed image enters Output and the node shows the intended directory, filename, format, and layer entry.

Practice recommendation. Check Socket Type and the upstream signal for every layer, then inspect the file from a one-frame test.

## 21. Give a second image sequence its own destination (05:20–05:32)

1. Duplicate File Output when a second sequence needs a separate folder. On the duplicate, choose its directory and filename prefix.
2. Connect the intended sequence to the duplicate's Output input. Practice recommendation. Test the destination with one rendered frame before exporting the full sequence.

Original frame at 330.000 s.

The upper File Output receives Sensor Noise Image. File Output.001 below it has its Output socket open.

The browser shows numbered destination folders and the compositor shows the duplicate in place. Its accepted folder and completed sequence are unconfirmed.

Expected result: Each sequence you intend to write has a connected File Output and a distinct, writable destination.

Practice recommendation. Check the duplicate's open Output socket and folder if a test frame appears only in the first destination.

## 22. Composite transparent PNG lettering over the landscape (05:33–06:00)

1. Load the overlay in a compositor Image node. The original uses Text.png. Connect Base Image to the upper Image input on Alpha Over and the PNG Image to the lower Image input.
2. Connect the PNG Alpha to Fac. Send Alpha Over Image to the Image inputs on Composite and Viewer. After studying the lettering result, restore the direct Base route for the View Layer exercise.

Original frame at 355.000 s.

The PNG supplies Image and Alpha to Alpha Over while its output is being brought to the existing output route.

The PNG supplies the lettering and the factor for the overlay. The title preview places Traktorist at upper left and a second line at lower right. Use your own artwork and placement in an independent scene.

Expected result: The lettering is visible in both positions, and transparent portions of the PNG reveal the landscape.

Practice recommendation. Inspect semitransparent edges at full size and verify the PNG's alpha interpretation if you see unexpected borders.

## 23. Create a tractor-focused View Layer (06:01–06:27)

1. Keep Base for the landscape. Open Add View Layer and choose New. Use Traktor for the tractor-focused layer.
2. Use the new layer's collection checkboxes to isolate the tractor and driver while retaining the contributors needed for their appearance. Render the enabled layers from the same camera and frame.

Original frame at 385.000 s.

The tractor-focused preview shows the subject, headlight effects, checkerboard above, and a cyan contribution below.

Separate View Layers let the compositor receive independently rendered images. The pictured collection membership is an intermediate state, so use your own scene to verify final isolation.

Expected result: Base supplies the landscape and Traktor supplies the subject, with transparency around it where intended.

Practice recommendation. Inspect the rendered Image and Alpha separately if an environment or ground contribution remains in Traktor.

## 24. Overlay Traktor and adjust its brightness independently (06:28–06:58)

1. Duplicate Render Layers in the compositor and choose Traktor on the duplicate. Feed Base Image into the upper Image input on Alpha Over, Traktor Image into the lower one, and Traktor Alpha into Fac.
2. Insert Brightness/Contrast on the Traktor Image branch before Alpha Over. For the trial shown, use Bright 4.000, Contrast 0.000, and check the node's premultiply conversion checkbox.
3. While keeping the overlay connected, compare the ground with the tractor collection included in Base and then excluded. Use this comparison to locate the cast shadow that Base needs to retain.

Original frame at 415.000 s.

Brightness/Contrast acts on the tractor Image branch and its Alpha still feeds Fac directly.

The separate subject route lets you adjust its brightness. The narration explains that excluding the tractor from Base also removes its cast shadow. The frames during that explanation leave the exact before-and-after shadow appearance unresolved.

Expected result: The correction affects the tractor separately, and the Base comparison reveals where its shadow belongs.

Practice recommendation. Trace Brightness/Contrast back to Traktor if changing Bright affects the landscape. Judge the shadow using a Base-only preview.

## 25. Keep a cast-shadow contribution in Base (06:59–07:13)

1. Follow the narrated workflow by duplicating the tractor collection and keeping the geometry needed to cast its shadow.
2. Configure the duplicate in Base so its surfaces are hidden from the camera and still cast onto the ground. Keep the visible subject in Traktor. Test the result in your renderer with Base alone.

Original frame at 430.000 s.

Selected tractor geometry and the open Link/Transfer Data menu show the setup in progress.

The footage confirms that a duplicate collection exists. The exact executed command, transparent material or ray-visibility settings, and full list of removed objects remain unresolved. Choose a renderer-specific setup and verify the resulting shadow.

Expected result: Base has a ground shadow with the tractor body absent. Traktor supplies the visible subject.

Practice recommendation. If the body and shadow disappear together, revisit camera and shadow visibility on the duplicate and verify that Base still includes the ground receiver.

## 26. Identify where the foreground grass should cover the tires (07:14–07:24)

1. Compare the lower wheel contours in the layered composite with your original camera render of the tractor and grass together.
2. Identify the grass that should cover the tires. Use that overlap as the target for the matte, with the cast shadow handled by Base.

Original frame at 440.000 s.

At scene frame 29 the Base thumbnail omits the tractor, the backdrop includes it, and traktor_shadow is enabled.

A tractor cutout can cover grass that belongs in front of it. The lower wheel area is partly cropped in this still, so use the original render as the reference for exactly which areas the matte should remove.

Expected result: You can identify the lower tire edges and grass patches that the matte should preserve in front of the tractor.

Practice recommendation. Compare images at the same camera, frame, and render size before judging the tire edges.

## 27. Render a white tractor matte with grass-shaped cutouts (07:25–07:44)

1. Follow the narration by making another copy of the subject for the matte and removing parts you do not need. Use a dedicated View Layer named Mask and make the tractor and driver white against black.
2. Retain or reproduce the camera-visible grass occlusion along the wheels. In the example, Mask enables traktor_mask and grand_mask and excludes the regular traktor, traktor_shadow, light, and grand collections.
3. Inspect the silhouette at the same camera and frame as Base and Traktor. Zoom in to check the openings and the irregular cutouts along the lower tires.

Original frame at 460.000 s.

The enlarged Mask silhouette shows black interruptions along the white lower wheel outlines.

The white silhouette identifies where the subject should remain visible, and the black grass-shaped cutouts let the base show through. The exact deleted objects and the material, World, or visibility settings used in the demonstration remain unresolved.

Expected result: Mask has a white tractor and driver on black, with black openings where the foreground grass crosses the wheel contours.

Practice recommendation. Compare the matte against the original render and check the alignment and grass geometry if the tire contours are solid.

## 28. Use Mask Image to restore foreground overlap in Alpha Over (07:45–08:00)

1. Set a third Render Layers node to Mask. Keep Base Image on the upper Alpha Over Image input and Traktor Image on the lower Image input.
2. Replace the Traktor Alpha connection to Fac with Mask Image. Feed Alpha Over Image to Composite Image and Viewer Image.
3. Compare the final wheel edges with the original camera render. Verify the shadow in Base separately. Practice recommendation. If you retain a correction on Traktor, test it while inspecting the grass boundary.

Original frame at 470.000 s.

Just before the replacement, Mask Image is open and Traktor Alpha still feeds Fac. The completed connection is visible at 07:55.

Mask Image limits where the tractor is composited, letting Base grass show where the matte is black. The completed view shows Traktor Image connected directly to Alpha Over, with the brightness correction belonging to the earlier trial.

Expected result: Mask Image drives Fac. The grass breaks up the lower tire contours, and Base and Traktor remain independently accessible.

Practice recommendation. If grass still disappears under the tires, trace Fac back to Mask Image and compare the dark cutouts in the matte with the original render.

## 29. Trace the closing 5.1.0 finishing graph (08:00.510)

1. In the foreground Blender 5.1.0 window, trace the single Base Render Layers Image through Glare and the first Diamond Sharpen Filter. The first Filter feeds both Anisotropic Kuwahara nodes.
2. Send the Size 5.000 Kuwahara branch through the second Diamond Sharpen Filter into A on Mix. The Size 12.000 branch goes directly to B. Compare their combination at Factor 0.500.
3. Follow Mix Result through Lens Distortion and Sensor Noise. Sensor Noise Image branches to Group Output Image and Viewer Image. Practice recommendation. Test the Filter factors, Kuwahara sizes, and noise amounts on your own render at its intended resolution.

Original frame at 480.510 s.

The foreground Blender 5.1.0 window shows the single-source finishing graph and a tighter tractor preview.

This is the separate finishing setup in Village_road.blend. The older layered project remains visible behind it, and its completed three-source Alpha Over wiring is visible at 07:55.

Expected result: Both Kuwahara branches meet at Mix, and the processed image reaches Group Output and Viewer after Lens Distortion and Sensor Noise.

Practice recommendation. If you cannot reproduce the preview, trace the Size 5.000 branch through the extra Filter and check which Mix input receives each branch.

## Finishing the lesson

Save a working copy with the graph and any assets you used. Practice recommendation. In the village graph, trace Depth through Normalize and RGB Curves to the haze and defocus branches. In the layered scene, inspect Base for the shadow, Traktor for the isolated subject, and Mask for the grass cutouts before checking the combined output. For a File Output exercise, render a single frame and inspect the actual file and its channels before rendering a sequence. Source attribution is B471 English original, lesson 45.

Source: B471 English original, lesson 45 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
