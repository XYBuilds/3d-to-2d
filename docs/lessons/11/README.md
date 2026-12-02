# Lesson 11 · Three ways to animate an illustration

Turn a still illustration into an animated shot using one of three workflows. Build depth from a layered painting, plan the shot in Blender before overpainting its renders, or paint directly on prepared Blender surfaces. The farm, house, village, and mountain examples show different stages of these workflows.

**Source and workflow choice.** In the B471 English original `11.mp4`, 00:08 introduces layered artwork, 01:32 shows the camera-first blockout and overpaint route, and 03:11 shows the route through Blender Texture Paint. Commit to the camera before rendering plates for an overpaint. Changing perspective later can invalidate that painting.

**Candidate and handoff.** The layered-art workflow leads to the landscape assembly in lesson 15 and camera travel in lesson 16. These lessons demonstrate a way to carry out the plan. The exact saved state of the farm project shown here has not been matched to their opening scenes. [Task lookup and cross-lesson evidence](../modeling-and-layered-shots.md)

Original frame at 170.000 s.

The cover shows the painted village assembled in After Effects, with buildings, foliage, cliff, and waterfall visible above stacked PNG sequences. The farm example shows the finished picture in a CapCut timeline, moving from a wide road view to a close view of the tractor with a bright headlight effect. The mountain example shows painted terrain and conifers in Texture Paint, followed by a material preview. Its final rendered sequence is outside the lesson footage.

## You will need

The house footage shows Blender 3.5.1, and the mountain Texture Paint footage shows Blender 4.1.0. Shader and render control names are recorded as shown in their source workspaces. Check the corresponding controls in your installed version before applying the demonstration settings.

Starting scene: For Pipeline 1, start with a blank drawing canvas or an illustration you can edit. The farm study requires artwork you can separate into a sky, clouds, hills, fields, road, vegetation, buildings, and tractor. For Pipeline 2, start with a concept image and a new Blender scene or an editable blockout. The house demonstration opens an existing House_demo_1.blend with House_concept.psd alongside it, and the village uses a separate Photoshop overpaint and editorial composition. For Pipeline 3, use your own modeled surfaces, UVs, materials, and writable image textures, or prepare these from a concept and blockout. The exact demonstration scenes and working files for these shots have not been confirmed in the course inventory. The study note requires no additional files. To practice, provide equivalent artwork and scene assets, a painting tool and video editor where needed, and any audio you want to use.



## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Farm terrain layer in Photoshop (38.5–40 s) | Layer 56 keeps Opacity at 100%. Fill changes from 100% to 50% while a selection is in progress. Final transparency is a project choice. |
| Farm sky plane in Blender (45 s) | Location X/Y/Z 0 m, 0.16647 m, 0.50878 m. Rotation X/Y/Z 90°, 0°, 0° in XYZ Euler. Scale 1.000 on all axes. Choose plane spacing for your camera and artwork. |
| House wing UV scale (120 s) | In-progress scale X 0.9407 and Y 0.9407. Final UV placement is undetermined. |
| Village overpaint brushes (130 and 140 s) | Size 271 with Opacity 95%, then size 524 with Opacity 92%. Both show Mode Normal and Flow 100%. Choose brush sizes for your plate resolution and forms. |
| House concept image path (155 and 160 s) | At 02:35, `UV Map` output `UV` feeds the image node titled `House_concept.psd` at `Vector`. Its `Color` output feeds `Base Color` and `Emission` on `Principled BSDF`. Confirm the UV placement and shader behavior on your asset. |
| Mountain Texture Paint brushes (200 and 205 s) | Brush_16 shows Radius 129 px. Brush_14 shows Radius 98 px in Brush Settings and a transient viewport reading of Radius: 68. Both show Blend Mix and Strength 1.000. The final Brush_14 radius is undetermined. |
| Mountain procedural material preview (207.28 s) | Noise Texture Fac feeds Color Ramp Fac. Noise Texture shows 3D, fBM, Normalize enabled, and Scale 5.000. The ramp shows RGB, Linear, and white Pos 0.745. The black stop position and the outgoing Color destination are unresolved. |
| Editorial examples (170 and 175 s) | The village After Effects composition shows 24.00 fps. The separate CapCut road project shows Rec. 709 SDR and 24.00fps. Choose color space, frame rate, and export settings for your own delivery. |

## 1. Sketch the shot and establish the palette (00:00–00:20)

1. Start Pipeline 1 by brainstorming a subject and arranging the major shapes in a sketch. Choose the main colors while the composition is still easy to change.
2. Use the farm study to see how a tractor and a curving road lead into fields, hills, clouds, and sky. Recommendation. Identify the objects that may need independent depth or movement as you sketch.

Original frame at 20.000 s.

The farm color sketch shows the tractor, the road, and the landscape masses with construction lines still visible.

The sketch gives the paint pass a composition and palette. The Pipeline 1 diagram places Photoshop and Blender after this concept stage.

Expected result: The main subject, foreground, middle distance, and background are readable at sketch scale.

Recommendation. If the subject blends into the landscape, simplify the surrounding shapes or increase the value difference before painting details.

## 2. Develop the sketch into a paintable composition (00:20–00:34)

1. Paint the illustration in Photoshop or the drawing tool you use. Carry the subject placement, terrain shapes, and palette forward from the sketch.
2. The narration also allows existing artwork used with the author's permission or AI-generated artwork. Recommendation. Before committing to any artwork, check whether its foreground, middle distance, and background can be separated into usable pieces.

Original frame at 25.000 s.

The painted farm is open in Photoshop with the Layers panel visible.

This stage produces the full-color view you will use to register the individual pieces. The shot determines which painted elements need their own layers.

Expected result: The illustration reads as a complete composition, and you can identify the pieces that will move or sit at different depths.

Recommendation. If the source is a flattened image, work on a copy and identify the areas you will need to paint behind isolated objects.

## 3. Separate the artwork into aligned transparent pieces (00:35–00:41)

1. Isolate the painted elements that need independent placement. Keep transparent surroundings around each piece and retain enough painted coverage behind foreground elements for the intended movement.
2. Use the terrain strip in field_animation.psd as the example. Layer 56 stays at Opacity 100% while Fill changes from 100% to 50%. The selection is still in progress, and the final artwork transparency and export format are unspecified.
3. Recommendation. Preserve a common canvas or record each piece's placement. Reassemble the pieces over the full painting before exporting them.

Original frame at 40.000 s.

The isolated terrain strip is visible over the checkerboard, with a selection boundary along part of the terrain.

The separate pieces become the images you place in Blender. Maintaining their registration lets you reproduce the designed composition after spreading the planes in depth.

Expected result: Pieces have clear transparent surroundings, and stacking them restores the intended view with the important edges aligned.

Recommendation. Toggle the isolated pieces over the composition reference. Repair visible gaps and choose the final transparency before handing them off.

## 4. Set the artwork planes at distinct depths in Blender (00:42–00:50)

1. Transfer the aligned pieces into Blender as separate textured planes, using their transparent surroundings to preserve the cutouts. The lesson leaves the import command and interchange format unspecified.
2. Inspect the planes edge-on in Right Orthographic and space them in depth. Compare the oblique view with the intended framing as you position the artwork.
3. Read the sky transform and trees_1 move delta as examples from this composition. Choose the final spacing for your shot and judge it from the camera.

Original frame at 50.000 s.

User Orthographic exposes the separate artwork planes in front of the sky while trees_1 is being moved.

Depth offsets allow the layers to shift relative to one another as the view moves. The side view exposes spacing, while the intended shot view reveals misalignment.

Expected result: The sky and successive landscape pieces are separated in depth, and their overlaps reconstruct the intended view.

Recommendation. If a plane shifts away from its intended overlap, correct its placement in the shot view and check its depth again from the side.

## 5. Check the layered shot through its intended motion (00:51–00:56)

1. Check the farm composition face-on, then look obliquely to identify which clouds, hills, ground pieces, and nearer elements sit on separate planes.
2. Decide how much camera movement, additional 3D treatment, and compositing the shot needs. The phrase captioned as “high-map camera movement” is unclear. A specific map control, projection operation, and set of camera keys remain unspecified.
3. Recommendation. Preview your chosen movement and watch the edge of each cutout and the spaces that open between layers.

Original frame at 55.000 s.

The oblique Blender view exposes the planes that make up the assembled farm illustration.

A layered still can look complete from the starting angle and reveal gaps once the viewpoint changes. The movement test tells you which layers need more coverage before rendering.

Expected result: The composition stays readable through the planned motion, with enough artwork coverage at the extremes of the shot.

Recommendation. If the camera reveals an unpainted edge, extend that artwork, shift the plane, or adjust the camera move and preview again.

## 6. Assemble rendered footage in the editor (00:57–01:07)

1. Render the prepared Blender shot as separate elements if you need to assemble them in the editor, or as one combined shot if the picture is already assembled. The lesson discusses After Effects and CapCut for this handoff.
2. For separate elements, place them in a common composition. Recommendation. Keep their frame timing and framing aligned and verify how the layers overlap. For a combined shot, bring the footage into the finishing timeline.

Original frame at 65.000 s.

A separate forest example shows a bird above stacked After Effects layers and timing markers.

The forest project illustrates editorial assembly. The preview metadata belongs to that example. The farm's render pass list and export format remain unspecified.

Expected result: The editor previews the shot as intended, whether the picture is built from separate elements or arrives combined.

Recommendation. If layers slip during playback, compare their first frames and frame rates before changing the edit.

## 7. Finish the farm picture and time the audio (01:08–01:21)

1. Start with the assembled farm footage. Make the color correction or add the effects the shot calls for. Color-adjustment values are unspecified.
2. Use sound effects, music, or voice-over where the edit calls for them. The narration names Adobe Premiere and CapCut for adding music and voice-over. In the CapCut example, compare the wide opening and the tractor close-up as you review picture and sound timing.
3. Recommendation. Set audio levels and fades by listening against your picture. The displayed clip settings are demonstration readings.

Original frame at 80.000 s.

CapCut shows the tractor close-up with a bright headlight effect and a rural-village bird clip on a lower audio track.

A combined render such as Village_road.mp4 can carry the finished picture into an editor. The timeline provides control over when optional effects and sounds occur.

Expected result: The footage plays with the intended picture treatment and chosen sounds at the correct moments, ready for the delivery settings you select.

Recommendation. Scrub to the event the sound should accompany, then play through the cut to check its timing and level in context.

## 8. Plan an early Blender pass for an overpainted shot (01:22–01:36)

1. Start Pipeline 2 from a sketch with the composition and palette established. Move into Blender to block out the geometry and plan the final camera motion before painting.
2. Plan the handoff from the first Blender render layers to a layered Photoshop overpaint. Keep the camera and geometry available so the paint can return to the corresponding surfaces in the second Blender pass.

Original frame at 90.000 s.

Pipeline 2 puts blockout, camera animation, and render layers before the Photoshop stage.

The early render plates give the painter the shot's proportions and perspective. Keeping that relationship intact gives you a basis for registering the painted result on the 3D scene.

Expected result: The concept is ready to block out, and you know which camera view will supply the painting reference.

Recommendation. Decide which surfaces should be seen during the motion before committing to the render plates.

## 9. Block out the main forms against the house concept (01:37–01:56)

1. Open your concept in Blender as a modeling reference and use it to block out the large masses from step 8. The recorded workspace already has House_concept.psd beside an existing gray house blockout.
2. Refine the silhouette and the joins around the eave, dormer, spire, and attached wing. Inspect the roof in a close orthographic view as you adjust the geometry.
3. Use the visible moves as examples of local adjustments. The eave move's X field is obscured, and the exact mesh element moved at the wing join is unclear. Recommendation. Size and place these elements by comparing your model to your reference.

Original frame at 100.000 s.

The gray house blockout and House_concept.psd are visible together before the closer roof edits.

An editable blockout establishes the silhouette, overlaps, and roof planes the camera will see. The material and Eevee settings visible during modeling are specific to the demonstration scene.

Expected result: The main volumes and roofline read clearly, and the eave and wing join can be inspected without losing the overall silhouette.

Recommendation. If a roof adjustment improves the close view but changes the silhouette, compare it to the concept from the wider shot before continuing.

## 10. Check the wing UVs and establish the final shot camera (01:57–02:05)

1. Inspect the full blockout in Camera Perspective. Compare the selected wing wall faces with the matching region of the concept in the UV editor. Scale and reposition the UV selection as needed for your asset.
2. Plan the camera framing and movement for the final shot before rendering the paint plates. The sampled footage shows camera framing and an in-progress UV edit. The lens, path, keyframes, and timing remain unspecified.
3. Recommendation. Preview the start, middle, and end of the planned move and check which surfaces need paint coverage.

Original frame at 120.000 s.

Camera Perspective shows the house and attached wing, with the selected wall faces corresponding to the selection over the concept image.

The camera provides the perspective for the paint plates. The UV comparison shows how selected geometry samples a particular location on the artwork.

Expected result: The wing reads clearly in the shot, the selected wall faces can be aligned to their artwork, and the camera is ready to supply the plate perspective.

Recommendation. If selected faces sample the wrong part of the illustration, adjust their UV placement against the concept and confirm the result in Camera Perspective.

## 11. Overpaint aligned Blender render layers in Photoshop (02:06–02:25)

1. Render aligned layers from the prepared Blender camera and use them as the base of a layered Photoshop document. The narration describes this handoff, and the footage illustrates the paint stage with the separate village project House_on_tree.psd. Choose the render plate resolution, separation, and export format for your shot.
2. Preserve perspective and the placement of the major objects. In the village example, develop broad foliage and cliff shapes before adding foliage highlights, rock planes, timber detail, and waterfall foam and streaks.
3. Keep the painted parts editable as separate layers so they can be mapped back to surfaces or assembled later. Recommendation. Toggle the paint against the plates to check the registration as you work.

Original frame at 145.000 s.

The village overpaint shows developed cliff, foliage, timber, and waterfall detail alongside the Photoshop Layers panel.

The aligned plates supply consistent perspective and silhouettes while you paint. Keeping the layers editable preserves the placement information needed for the return to Blender.

Expected result: The buildings, terrain, and water retain their intended positions when you compare the overpaint with the plates. Individual paint elements remain accessible in the layered document.

Recommendation. If a painted edge drifts from its intended surface, compare it to the original plate before adjusting the underlying drawing or exports.

## 12. Map the paint back onto the Blender surfaces (02:26–02:37)

1. Return to the original geometry, UVs, and shot camera with the aligned paint images. In Edit Mode, compare the selected wing faces in Camera Perspective with the UV selection on the artwork.
2. Trace the image actually feeding the shader before moving UVs. At 150 s the roof Image Texture feeds Base Color and Emission. At 155 s the visible House_concept.psd Image Texture feeds those inputs through its own UV Map node.
3. Recommendation. Test a small UV adjustment on your asset. Check the planned camera view and the surfaces revealed as it moves. Choose the projection operation and coverage for your shot, since the original projection command and UV generation method are unspecified.

Original frame at 155.000 s.

The textured house and selected wing roof faces are visible beside the corresponding artwork and the House_concept.psd shader connections.

The UVs determine which part of the image each face samples. Comparing the selected faces, UVs, and active image path helps identify whether a misplaced feature comes from the UV placement or the image feeding the material.

Expected result: The selected faces sample the intended painted regions, and you can identify any stretched, exposed, or misregistered areas for cleanup.

Recommendation. If repositioning the UVs has an unexpected result, verify the named UV map and the Image Texture connected to the shader before moving them further.

## 13. Inspect projection cleanup and prepare the final Blender output (02:38–02:45)

1. Check the wall, facade, dormer, and roof transitions from a closer camera view. Select an affected face and compare its UVs, artwork, and active material.
2. Use additional overpainting, a shader adjustment, or Texture Paint where the projection needs repair, as described in the narration. The sampled house view records material and mesh inspection. Recommendation. Try a small repair on the affected image and review it over the full shot.
3. Finish the second Blender pass by refining the animation and completing the chosen compositing and effects. Render separate elements for editorial assembly or a combined sequence for finishing. Choose the required passes and output settings for the shot.

Original frame at 160.000 s.

The close Camera Perspective view shows a selected wing wall region beside the Material.002 node path.

Checking the active material and its matching UV region helps you target a repair. The Pipeline 2 diagram places the final Blender render after projection, compositing, and animation.

Expected result: The painted surfaces hold up through the camera move, and the Blender render produces the footage needed for the editorial handoff.

Recommendation. Where the camera reveals stretched or uncovered paint, compare the matching UV region and extend or repaint coverage before the final render.

## 14. Finish layered renders or an assembled shot in the editor (02:46–03:05)

1. For layered output, stack the rendered sequences in one composition. Use the village Comp 1 as the example. Recommendation. Align the sequences by the intended source frames and confirm their overlaps at several points in the shot.
2. For combined output, bring the sequence or movie into a finishing timeline. The separate Village_road.mp4 example shows this route in CapCut. Add color work, effects, sound, music, or voice-over as the edit calls for them.
3. Preview the assembled timeline and choose the final export settings for your delivery. The specific After Effects effects, final CapCut effect choices, and final export settings are unspecified.

Original frame at 175.000 s.

The alternate combined-footage handoff uses one farm video clip over audio tracks in CapCut.

The village composite shows a stack of sequences, while the farm edit shows one combined picture clip. The position of the compositing work determines which kind of footage the editor receives.

Expected result: The finished picture plays through with aligned layers or an intact combined shot, and any chosen audio or effects land at the intended times.

Recommendation. If the picture stack drifts, check frame rate and source start indices. If the picture stays aligned but the sound lands late, adjust the audio on the timeline.

## 15. Prepare a camera-framed scene for direct Texture Paint (03:06–03:17)

1. Start Pipeline 3 as a fresh branch from a concept, composition, and color plan. Block out the scene and plan the shot camera. Complete the modeling and UVs for the surfaces you intend to paint.
2. Establish the lighting and prepare the materials in the Shader Editor. Recommendation. Give each material you will paint an appropriate writable image and verify that a test mark appears in the intended place.
3. Choose the unwrap, texture dimensions, brush images, and material setup for your asset. The diagram shows how those stages fit together.

Original frame at 190.000 s.

Pipeline 3 shows blockout, camera animation, Modeling, UV, and lighting leading into Blender Texture Paint and Shader Editor work.

The model and UVs provide the paintable surfaces. The planned camera and light let you judge painted marks in the context of the intended shot.

Expected result: The scene has paintable geometry with usable UVs, a target image for the material being painted, and a camera view for checking the result.

Recommendation. If a test stroke is missing or lands in another area, verify the active image and UVs before painting the rest of the surface.

## 16. Paint broad terrain color and broken accents in Blender (03:18–03:25)

1. Enter Texture Paint and judge the landscape in Camera Perspective. The Blender 4.1.0 example in demo_brushes.blend shows Plane, the ground material selector, and Draw. Use a broad brush to develop connected ground color shapes.
2. Use a differently shaped brush for broken accents on the forms you want to emphasize. The later view shows lighter marks across trees, rocks, and parts of the foreground. Which intervening selections and strokes produced the accents remains unclear.
3. Recommendation. Substitute brush images you have available and test Radius and Strength at your texture scale. Save the edited paint images and the editable scene before moving to the render preview.

Original frame at 205.000 s.

The mountain Texture Paint view shows broad pink ground, blue-violet conifers, and pale accents against the backdrop.

Broad marks organize the ground into larger color shapes. Broken strokes give selected foreground forms and trees local texture without filling the whole view with detail.

Expected result: The ground reads as connected shapes and the lighter accents remain distinct against the mountains in the intended camera framing.

Recommendation. If accents become continuous stripes, test a smaller or differently shaped brush on the active texture while looking through the camera.

## 17. Inspect the visible material path before rendering the painted shot (03:26–03:27)

1. Inspect the material beside the camera view in Object Mode. In the recorded Material.011 graph, trace Noise Texture Fac to Color Ramp Fac and compare those controls with the black-and-white foreground preview.
2. The outgoing Color destination and the black element's Pos are unreadable. Only the Principled Volume header is visible. Recommendation. Follow the complete path to the rendered shader on your asset and test whether the pattern behaves as intended before committing it.
3. To complete Pipeline 3 on your own shot, refine animation and compositing, render, and carry the footage into the finishing workflow. The lesson endpoint shows a material preview while the viewport is updating its lights.

Original frame at 207.280 s.

Material.011 shows part of a Noise Texture and Color Ramp graph beside the painted mountains and grayscale foreground preview.

The visible link shows where the ramp gets its factor. The destination of the ramp determines which part of the material the resulting pattern controls. The preview render settings describe this workspace and are choices to test on another scene.

Expected result: You can trace the observed section of the graph and identify the missing links to inspect on your own material before rendering the painted sequence.

Recommendation. If changing the ramp has no visible effect, check the active material, follow the ramp's Color connection, and wait for the viewport to finish updating before evaluating the change.

## Finishing the lesson

Choose the handoff that suits the shot. Use separated artwork when the illustration already exists and the shot needs layered depth. Set the camera during blockout when the paint depends on a specific 3D view. Prepare UVs and paint images when you want to paint directly on the model. Save the editable Blender scene, the layered artwork and edited paint images used by the shot, and the finishing timeline with its media. Review the full camera move and editorial playback before exporting. Source attribution is B471 English original, lesson 11, 00:00–03:27.378. A public source URL was unavailable.

Source: B471 English original, lesson 11 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
