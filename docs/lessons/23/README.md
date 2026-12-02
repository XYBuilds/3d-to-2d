# Lesson 23 · Model and hand-paint a mountain landscape in Blender

**Original and starting point.** B471 English `23.mp4` introduces a Blender-only workflow. Build the geometry, give each paint target a UV layout and a writable image, block in the large color shapes, then refine them. Only the opening 00:00–00:38 yielded English narration evidence. The times below refer to the visible demonstration in the 37:03 original. The working title bar reads `demo_brushes.blend`. A distributed copy of this scene and the exact brush used for each stroke remain unverified.

## Where to seek in the original

| Time in 23.mp4 | Operation and visible checkpoint |
| --- | --- |
| 00:40–02:30 | Block out tree silhouettes on the ground plane. At 01:00 the nearest trees bracket the view. At 02:30 an angled view reveals the zigzag strip across the ground and the trees at distinct depths. |
| 03:42–07:15 | Shape and arrange the background. At 03:42 large triangular peaks rise behind the trees. At 05:00 a pink ridge overlaps the blue peaks. At 07:15 an outline runs across the sky behind them. |
| 08:20–13:10 | Build the long cloud shapes above the peaks. At 09:30 their rounded forms and tapered ends are visible. Compare the framed composition with the off-axis view at 12:00, where the ground, trees and backdrop occupy separate positions. |
| 14:20–20:10 | Prepare paint targets and UVs. At 16:40 the UV grid is selected. `Texture Coordinate` / `UV` feeds `Mapping` / `Vector`, whose output goes to the image named `ground`. Its `Color` feeds `Principled BSDF` / `Base Color`. `BSDF` feeds `Material Output` / `Surface`. |
| 21:20–24:00 | Switch from the unpainted forms to texture painting. At 21:30 the Append browser has `Brush_15` and `Brush_16` highlighted inside `brushes.blend`. At 22:58 the sky is blue, the broad cloud is pale and the foreground is still dark. The selected image is `clouds` and its `Color` drives `Base Color`. At 24:00 textured blue marks break up the background. |
| 25:10–27:30 | Paint the purple mountain and build contrast around its peak, then fill the lower shapes. At 25:10 the image node reads `mountain`. At 26:20 the prominent peak has pale highlights and darker broken marks at its foot. The ground is pink and purple at 27:30. |
| 28:40–31:20 | Add patches of light paint to the dark triangular trees. Pick out the winding foreground strip and add small bright accents. Compare the tree edge at 28:40 with the whole composition at 31:20. |
| 32:10–34:27 | Inspect the atmospheric shading over the painted landscape. At 33:20 `Color Ramp` / `Color` feeds `Principled Volume` / `Density`. The ramp's selected stop reads 0.971. At 34:27 the off-axis view reveals the spacing of the colored scene elements. |
| 35:00–36:50 | Place foreground plant details on planes. At 35:30 the image `plant_3` provides `Color` to `Base Color` and `Alpha` to `Alpha` on `Principled BSDF`. Pale foliage appears against the dark winding strip at 36:20. |
| 37:00–37:02 | Inspect the finished full-frame illustration. The pale cloud crosses the highest purple peak, dark trees frame the layered pink ground, and a small figure provides scale near the center. |

**Candidate method.** Build silhouette and depth in geometry, then paint each visible landscape surface on its own image. Compare the gray foreground at 22:58, the painted ground at 27:30 and the final image at 37:02. The `Projection` / `Clear` bake and external overpaint in earlier lessons are separate ways to produce or repair textures. Compare [direct texture painting](../21/README.md) and the [companion brush library](../materials-projection-and-paint.md#companion-materials).

Build a layered mountain valley, give its meshes UV-driven paint images, and use textured brushes, procedural fog, and transparent foliage cards to finish the camera composition.

Original frame at 2220.000 s.

The closing shot looks into a painted valley with a winding blue strip through pink terrain, speckled indigo conifers, pale foliage clumps, low mist, layered purple peaks with pale caps, and broad pale cloud bands against a textured blue sky. The presentation also shows a small central character and airborne marks. Their construction and animation are unspecified in the reviewed footage.

## You will need

The source shows Blender 4.1.0. This plan was authored from the reviewed B471 English introduction and source frames, without an execution test. When using a different Blender version, check the brush-asset workflow, smoothing command, and material transparency controls against the 4.1 UI.

Starting scene: You will need an editable Blender scene with a rectangular ground mesh and a camera aimed low across it. The demonstration opens in the private demo_brushes.blend with Plane already in Edit Mode and a Knife cut underway. The file already contains a Camera, Sun, Grease Pencil objects, and other meshes. The original project's distribution, its exact dimensions and camera transforms, and a distributed copy of the specific brushes.blend opened in the recording remain unverified. The Chapter 3 companion directory contains a differently named brush file. To practice from scratch, make a rectangular ground plane and a few flat tiered conifer silhouettes, then build the remaining layers in the order below. For a close match to the paint marks, obtain brushes.blend with its brush images or supply equivalent irregular stamps. For the last pass, prepare a UV-mapped plant card and an alpha-enabled paint material if you do not already have one. The distribution of the plant_1 asset used in the demonstration remains unverified. The study note itself requires no additional files.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Typical paint-image shader | Texture Coordinate UV → Mapping Vector input. Mapping Vector output → Image Texture Vector. Image Texture Color → Principled BSDF Base Color. Principled BSDF BSDF → Material Output Surface. Mapping uses Point, Location 0 m, Rotation 0°, and Scale 1.000 on each axis in the fully visible graphs. |
| Demonstrated paint-image dimensions | mountain 1024 × 1024 px. trees_1, ground, road, sky, clouds, rocks, and mountains_2 at 2048 × 2048 px. plant_3 and plant_4 at 4096 × 4096 px. The Clouds_2 and trees_2 creation dimensions are unspecified. |
| Cloud smoothing | Multires Level Viewport 1, Sculpt 1, Render 1, with Optimal Display enabled in the rounded cloud samples. Shade Smooth by Angle uses 30° with Keep Sharp Edges enabled. |
| Textured sky paint | Brush_16, Draw, Blend Mix, Radius 136 px, Strength 0.526. The visible image filename ends in flower_7.jpg. |
| Procedural valley fog | Noise Texture Fac → Color Ramp Fac. Color Ramp Color → Principled Volume Density. Principled Volume Volume → Material Output Volume. Noise Scale 5.000. The black stop is shown at Pos 0.564 during refinement and the white stop at Pos 0.971 later. |
| Transparent foliage cards | Image Texture Color feeds Base Color and Color under Emission. Image Texture Alpha feeds Principled BSDF Alpha. The 4.1 plant material shows Blend Mode Alpha Hashed and Shadow Mode Opaque. |

## 1. Cut the first zigzag across the ground (00:00–00:16)

1. In Top Orthographic view, enter Edit Mode on the rectangular Plane. Use Knife from one long edge to the other, alternating right, left, and right through three interior bends.
2. Confirm the cut after reaching the opposite edge. Use the screenshot proportions to choose your own cut positions.

Original frame at 15.000 s.

Knife has reached the far boundary and previews a new segment toward the green cursor.

This path establishes one boundary of the winding ground strip. The first frame already shows the operation in progress.

Expected result: An editable angular edge path reaches the two long edges of the plane.

Recommendation. If the last point lands inside the face, snap it to the boundary before confirming.

## 2. Establish the two-sided strip and the first trees (00:16–00:40)

1. Use the oblique edit view to match the second zigzag boundary. Recommendation. On a fresh mesh, cut a second angular path and separate the filled region as its own editable strip. Choose the width by eye.
2. Check the strip from the low camera and arrange simple flat conifers on both sides of the open center. Prepare a paint image per object or intended paint group before painting.

Original frame at 38.000 s.

Plane.002 outlines the strip between two pale trees on the left and three on the right.

The snapshots establish the two boundaries and the later active strip. The exact modeling commands between them are unresolved.

Expected result: The strip has readable width and sharp corners, with the conifers leaving space through the center.

Recommendation. Check the strip from above if its two edges overlap in the camera projection.

## 3. Build the rear tree line from conifer groups (00:40–01:06)

1. Resize the taller group along global Z. Duplicate and rotate more groups to vary their projected height and spacing.
2. Compare the live transforms with the source values. Adjust the placements in Camera Perspective so the rear trees span the clearing behind the sparse near trees.

Original frame at 60.000 s.

Plane.006 outlines several rear silhouettes as one group.

Grouping the flat silhouettes lets one transform change several trees. The tree duplication linkage is unclear.

Expected result: An uneven rear row spans the clearing while the nearer silhouettes and ground strip remain readable.

Recommendation. If the row looks uniform, vary group height and rotation and offset groups in depth.

## 4. Check display settings and place the strip horizontally (01:06–01:41)

1. Compare the Workbench and EEVEE Render Engine states. Check the Solid viewport shading button independently of the render engine.
2. Select Plane.002 and move it across the base with global Z locked. Match the fit between the two zigzag boundaries and the rectangular ground. Use the olive, green, pink, and blue viewport appearances as composition guides.

Original frame at 99.000 s.

The selected strip moves horizontally over the olive ground in the oblique view.

The movement values are readouts from the demonstration scene. The source of the viewport palette and its numeric colors are unresolved.

Expected result: Both strip edges fit the ground and remain legible between trees of different depths.

Recommendation. Use an elevated view to catch unintended height or overlap before returning to the camera.

## 5. Frame the valley with two oversized foreground trees (01:41–02:17)

1. Use the Plane.004 silhouettes to shape the near-left and near-right framing. Enlarge or reposition them until their bases fall below the bottom of the camera frame.
2. Keep three smaller foreground trees within the frame and preserve an opening over the strip.

Original frame at 135.000 s.

Two tall blue conifers bracket the camera view, with the zigzag selected between them.

The frames show changing silhouette sizes. The exact edit method and factors are unspecified.

Expected result: Two large edge silhouettes establish the foreground, with the smaller conifers and center still readable.

Recommendation. If a large tree obscures a bend, move its mesh toward the edge while judging the camera view.

## 6. Turn a second zigzag mesh into a backdrop blank (02:17–02:40)

1. Inspect Material.001 on Plane.002. Recommendation. Duplicate the strip as separate editable geometry for the backdrop and leave the first strip on the ground.
2. Move the backdrop blank horizontally, then rotate it around global X while comparing its bends in Camera Perspective. Use the live angle as a reference for that moment.

Original frame at 158.000 s.

The angular Plane.007 band projects as open peaks during the rotation.

The shapes and shared material suggest reuse of the strip. The exact creation command, applied transform components, and final rotation are unresolved.

Expected result: The original strip remains on the ground and a separate angular mesh projects as an upright peak blank.

Recommendation. Check the Outliner and select the copy before rotating so the ground strip stays in place.

## 7. Build the main and outer mountain faces (02:40–03:21)

1. Edit Plane.007 into a tall broad summit and a smaller open peak on the left. Develop the right-hand triangle into a distinct peak reaching toward the rear of the clearing.
2. Cover the left opening and add a far-left rise and a smaller low triangle. Recommendation. Use adjoining or overlapping mesh faces on a fresh build and judge closure in the camera view.

Original frame at 195.000 s.

Selected low geometry on the left moves downward after the former gap is covered.

The sequence shows face and edge states and an Add Duplicate operator label. The exact construction and closure commands are unresolved.

Expected result: A dominant summit and distinct outer peaks rise above the trees, with the small left geometry below its neighboring summits.

Recommendation. Check the gap from Camera Perspective and check face placement from the side if a dark sliver remains.

## 8. Shape the broad shoulder and jagged skyline (03:21–04:16)

1. Extend the low shoulder on the left and adjust the backdrop in the horizontal plane. The Delete menu shows Dissolve Faces highlighted during this pass. The executed choice is unclear.
2. In Vertex Select, shape a short tooth before the highest summit, a second sharp point beside it, and a deep valley before the outlying right peak.

Original frame at 255.000 s.

The main summit cluster shows distinct neighboring points and a deep dip to the right.

The ridge develops through several local mesh edits. Use the silhouette to guide a rebuilt mesh where the affected vertex sets are unclear.

Expected result: A low shoulder leads into a serrated skyline with clearly different heights and notches.

Recommendation. Pull back to the whole camera frame after each silhouette change to catch tangencies between peaks.

## 9. Redistribute the middle-distance conifers (04:16–04:46)

1. Resize the green Plane.003 group in Object Mode. Origin to Geometry appears in Quick Favorites. Recommendation. Use it if a rebuilt group's origin makes resizing awkward.
2. Shift the pink Plane.006 group around the middle and right. Place another pink group toward the left, represented by Plane.008, using a horizontal move and checking tree bases.

Original frame at 285.000 s.

Plane.008 is positioned toward the left while another pink group remains around the middle and right.

The repeated group silhouette suggests a duplicate. The linked state and original duplication command are unclear.

Expected result: Green and pink groups occupy several depths and the opening between the foreground trees stays clear.

Recommendation. Verify tree bases in an oblique view if overlapping silhouettes make depth difficult to judge.

## 10. Place two foothills and refine the ground zigzag (04:46–05:16)

1. Place a broad low wedge on the left and a smaller wedge on the right, both in front of the main range. The demonstrated pair moves together as Plane.009.
2. Select Plane.002, enter Edit Mode, and inspect the far vertices from User Orthographic. Test a proportional move to adjust the width and flow of the bends.

Original frame at 315.000 s.

From above, both editable zigzag edges and the highlighted far section are visible.

The foothills form a layer between the main range and the clearing. The elevated view exposes strip width that is hard to judge in the camera.

Expected result: Two low wedges overlap the lower range, and the strip widens toward the foreground while preserving its angular course.

Recommendation. Adjust Proportional Editing influence if a far-end move drags the next bend too far.

## 11. Tighten the mountain profile inside the camera frame (05:16–05:41)

1. Return to Camera Perspective and adjust the notch between the two highest points of Plane.007 in Vertex Select.
2. Bring the tall secondary point close to the main summit and lower the outlying peaks. Review the whole skyline in Object Mode.

Original frame at 340.000 s.

The revised skyline has two closely spaced high points and smaller outer peaks.

This pass refines the mountain silhouette before the sky plane and cloud work.

Expected result: Both high summits fit the frame above the foothills and the lower slopes leave the clearing legible.

Recommendation. Review within the camera border after moving the notch or the tallest vertex.

## 12. Set a sky plane behind the landscape (05:41–06:04)

1. Add or reuse a rectangular plane for the sky. Rotate it upright about global X and place it behind the mountains.
2. Resize it while checking camera coverage. Use the demonstrated scale factor only as a reference for the original plane.

Original frame at 360.000 s.

The upright peach Plane.010 is being uniformly resized behind the mountains.

The new plane provides a separate editable sky layer. Its add command, starting dimensions, and final coordinates are unspecified.

Expected result: The peaks and foothills silhouette against the sky plane and the backdrop covers the intended crop.

Recommendation. Check all four camera corners and enlarge or shift the backdrop if an edge enters the shot.

## 13. Cut and refine the main cloud outline (06:04–07:26)

1. Keep Plane.010 available as the backdrop. Use the separate working plane represented by Plane.011 in Edit Mode. With Knife, trace a broad raised body on the left, a narrower rightward sweep, and the returning lower edge. Close and confirm the outline.
2. Check that the cloud region can be selected. Refine the upper and lower boundaries with Smooth proportional moves, inspecting the left lobe, middle rise, and taper in Camera Perspective.

Original frame at 443.000 s.

A Smooth proportional move changes the left cloud contour while the long sweep remains visible.

The source shows the cut, selected region, and several different influence sizes. Use those sizes as context for the demonstrated mesh.

Expected result: One selectable cloud region has a full left side and a narrow sweep that passes behind the peak in the camera projection.

Recommendation. Reduce the influence size near the tail if a local edit pulls the entire profile.

## 14. Give the cloud depth and round its surface (07:26–08:01)

1. Isolate the cloud region as its own editable mesh and use Extrude Region and Move along its normal. Look from an oblique angle to check the new sidewalls.
2. Bring the cloud to the rounded state with a one-level Multires modifier and Shade Smooth by Angle. Inspect in Sculpt Mode with Draw, then inspect the editable cage edge-on.
3. Recommendation. Check the density of the base cage before adding Multires. Prepare a subdividable cage on a substitute mesh if the extruded region cannot reproduce the rounded edges.

Original frame at 457.000 s.

The rounded main cloud is visible with Shade Smooth by Angle and the one-level Multires modifier.

The exact isolation command, topology operations that produced the denser cage, and order of the smoothing setup are unresolved.

Expected result: The cloud has perceptible depth, softened rims, and an editable cage with multiple rows of vertices through the depth.

Recommendation. If the rim pinches, inspect the cage around the narrow tail and establish even supporting faces before adjusting the sculpt surface.

## 15. Shape the cloud in depth and place a smaller copy (08:01–08:33)

1. Use Smooth Proportional Editing in an oblique view to adjust the broad cloud in depth. Inspect the curved profile from above.
2. Return to the camera. Duplicate Plane.012 with Linked unchecked, scale down the copy, and place it lower on the right. Check its cage in Edit Mode against the higher sweep.

Original frame at 510.000 s.

The smaller cloud is shown under the upper sweep during a separate placement adjustment.

The upper sweep appears to be part of the main cloud where it reemerges from behind the peak. The lower ribbon is the smaller copy. Final absolute transforms are unspecified.

Expected result: The high sweep remains legible around the summit and the smaller cloud reads as a separate shape below it.

Recommendation. Inspect from above if the intended lower cloud disappears into the backdrop or ridge.

## 16. Shorten and sculpt the smaller cloud (08:33–09:10)

1. In Edit Mode, identify the right extension and shorten it. Compare the new end perimeter in User Perspective. Dissolve Vertices appears highlighted in the source menu, with the actual cleanup command and cap state unresolved.
2. In Sculpt Mode, use Grab to form a rounded body and a gradual narrowing tip. Choose the pull direction and distance for your cage.

Original frame at 545.000 s.

Grab is active on the small cloud, which now has a longer and more gradual taper.

Shortening removes the excess tail before broad sculpting reshapes the remaining profile.

Expected result: The small cloud has a broad rounded body and continuous taper without a long stray extension.

Recommendation. Orbit around the edited end and check for an unintended opening before sculpting.

## 17. Smooth the upper cloud and identify the mountain paint target (09:10–09:49)

1. Inspect the smaller cloud behind the main ridge in Camera Perspective. On Plane.012, use Smooth near the narrow upper span and check the taper on both visible sides of the peak.
2. Select Plane.007 afterward. Briefly inspect it in Texture Paint and locate Texture Slots before returning to geometry work.

Original frame at 570.000 s.

Smooth is active beside the thinnest visible part of the upper cloud.

The sculpt samples constrain the tool and area. The brief pale mountain preview establishes its Texture Paint state, with the cause of the appearance unresolved.

Expected result: The upper band reads continuously around its occlusion, and Plane.007 is identifiable as the mountain mesh.

Recommendation. If smoothing rounds away the taper, shorten the pass and recheck at normal camera framing.

## 18. Cut angular boundaries beneath the summits (09:49–10:41)

1. Use Knife in Edge Select on Plane.007. Click from the main ridge's left outline through alternating high and low points and finish on the opposite outline.
2. Start new cuts across the neighboring peaks, pan as needed, and confirm with Enter. Inspect the resulting edges across the peak faces before the wide Object Mode review.

Original frame at 615.000 s.

Existing summit paths are visible while Knife traces a shorter zigzag across the right-hand peak.

The cuts articulate bands below the summit outlines. The later paint pass supplies the visible pale cap treatment.

Expected result: Main and neighboring peaks show angular edit edges meeting their silhouettes on both sides.

Recommendation. Zoom into each end of a cut to verify both boundary contacts before confirming.

## 19. Duplicate, reshape, and place the low foreground terrain (10:41–11:49)

1. Orbit to view the terrain layers edge-on. Duplicate a low terrain selection in place with Linked unchecked, then bring a broad piece forward as represented by Plane.014.
2. In Vertex Select, use a Smooth proportional move to give Plane.014 an asymmetric shoulder. In the camera, adjust Plane.013 across the right trees, place the separate Plane.016 copy, and check the smaller left and right mounds against the broad near mound.

Original frame at 660.000 s.

Plane.014 has a highlighted shoulder vertex and an asymmetric low profile.

Choose equivalent source pieces by profile and depth. Several names label new active meshes, while the precise source selections and final placement offsets vary between samples.

Expected result: Low terrain pieces overlap the near trees at several depths and leave the center of the valley open.

Recommendation. Compare a piece's apparent ground contact in the camera with its actual depth from the side.

## 20. Extend the base ground with a proportional edge move (11:49–12:33)

1. Identify the strip Plane.002 in Camera Perspective. Orbit to User Perspective and select the separate base Plane.
2. In Edit Mode, inspect the ground in the available selection modes and perform the demonstrated global Y adjustment in Edge Select with Smooth Proportional Editing.

Original frame at 750.000 s.

The blue-gray viewport shows the global Y guide and circular proportional influence over the selected ground.

The ground footprint can be adjusted using the camera layout and the elevated view together. The exact selected edge set and committed endpoint are unspecified.

Expected result: The base extends under the staged objects and the separate zigzag still reads across it.

Recommendation. If the move distorts too much of the base, reduce the influence and test the coverage from the camera again.

## 21. Seat shallow terrain duplicates near the tree bases (12:33–12:54)

1. Return to Camera Perspective in Object Mode. Duplicate a low terrain piece with Linked unchecked and adjust the height of the green piece represented by Plane.020.
2. Repeat for the shallow left piece represented by Plane.022. Compare the tree bases and foothills while making the final local adjustments.

Original frame at 768.000 s.

A long shallow piece is selected behind the left trees, with other low rises at the mountain base.

The Duplicate Objects offsets and live placement readouts describe separate actions. Source object identities are unresolved.

Expected result: Shallow shapes add another terrain layer without hiding the main silhouettes.

Recommendation. Check whether a piece is floating or buried before matching its projected outline.

## 22. Sculpt shallow ground relief and scatter small accents (12:54–13:51)

1. Use Grab on Plane around the center and left-center of the clearing. Keep the deflection shallow and check how tree bases and mounds meet the ground.
2. Switch to Object Mode and inspect partly buried pieces such as Plane.017. Adjust small accents, including the Plane.024 placement, and pull back to inspect their spacing.

Original frame at 825.000 s.

The wide camera view shows scattered small accents after the ground sculpt and placement passes.

The brush and sampled changes suggest broad relief. Ground tessellation preparation, individual strokes, and the creation commands for several accents are unresolved.

Expected result: Shallow relief supports both large mounds and scattered accents, with open ground between the tall trees.

Recommendation. If a broad pull twists sparse geometry, check the editable mesh density before sculpting further.

## 23. Build the mountain shader and create its blank image (13:51–14:56)

1. On Plane.007, give the ridge its own material named mountain. The source moves from shared Material.001 through Material.003 to mountain. Recommendation. Make a single-user copy when adapting a shared scene material for the ridge alone.
2. In the Shader Editor, connect Texture Coordinate UV to Mapping Vector input, Mapping Vector output to Image Texture Vector, Image Texture Color to Principled BSDF Base Color, and Principled BSDF BSDF to Material Output Surface.
3. Set Mapping to Point with zero Location and Rotation and unit Scale. Create mountain with the dimensions and HSV values shown. Leave the image Alpha output unwired for this shader.

Original frame at 870.000 s.

The mountain image creation dialog sits over the UV-to-Base Color graph.

This chain uses UVs to address a paint image. The image creation alpha is separate from the opaque Principled BSDF Alpha input.

Expected result: The node names mountain and its Color feeds Base Color. The image uses Linear, Flat, Repeat, Generated, and sRGB at this checkpoint.

Recommendation. Check the active object's material slot before renaming or changing nodes.

## 24. Inspect the mountain UVs and prepare an external PNG (14:56–15:38)

1. Arrange a UV Editor or Image Editor to the left of the viewport, with the Shader Editor below. Inspect the mountain mesh and its angular UVs in Edit Mode, then display mountain in the Image Editor in Object Mode.
2. Recommendation. Use Image > Save As... and choose a writable texture folder. The browser shows mountain.png and texture_demo. Confirm Save As Image when the intended folder is open.

Original frame at 930.000 s.

The save browser has texture_demo selected and mountain.png entered.

This records the save setup. Folder entry and completion of the write are unconfirmed.

Expected result: The UV view shows angular outlines, and the PNG save dialog targets mountain.png with RGBA enabled.

Recommendation. Check the path bar after selecting the folder to confirm the destination before writing.

## 25. Create trees_1 and unwrap the five foreground silhouettes (15:38–16:19)

1. On Plane.004, populate Material.003 with the UV-to-Base Color chain and create trees_1. Use the demonstrated image size and HSV creation values.
2. In Edit Mode select the foreground conifers and run Unwrap with the settings below. Inspect the UV islands against the silhouettes.

Original frame at 975.000 s.

Five tree-shaped UV islands appear with the Unwrap settings and the trees_1 shader.

The separate islands let a learner place paint on individual silhouettes using the same image.

Expected result: Five pointed UV outlines are visible and the active Image Texture reads trees_1.

Recommendation. On a substitute mesh, check for overlap and paintable island spacing at the chosen resolution.

## 26. Prepare the ground image on the existing UV grid (16:19–16:37)

1. Select Plane and use New to create its material, shown as Material.004. Inspect the subdivided ground in Edit Mode and check the regular UV grid.
2. Add the UV-driven Image Texture chain and create a blank ground image with Alpha enabled. Choose the fill by eye on a substitute scene.

Original frame at 990.000 s.

The regular ground UV grid and the ground image creation form are visible together.

The form is shown here. A later shader view confirms that ground is assigned. The exact fill values and earlier subdivision command are unresolved.

Expected result: The regular grid covers the subdivided ground and the image is ready for the broad paint pass.

Recommendation. Check that the UVs span usable image space before painting.

## 27. Create road and identify the shared material users (16:37–17:07)

1. Select Plane.002 by its winding outline. Add the UV-fed Image Texture chain to Material.001 and create road with the shown blank-image settings.
2. Verify road in the node. If saving it manually, select road in the Image Editor before using Save or Save As.... The Image menu sample still shows trees_1 as the editor image.
3. Recommendation. Check the users of Material.001 before editing. Give the strip a separate material on a reproduction if its paint image should be independent.

Original frame at 1020.000 s.

The shader uses road while the open Image menu belongs to an editor displaying trees_1.

The Shader Editor and Image Editor can show different datablocks. A menu opening establishes neither the selected save command nor an image write.

Expected result: The road image drives Base Color on Plane.002 and the current material's shared status is understood before painting.

Recommendation. If another object changes with the road, inspect its material and its Image Texture datablock.

## 28. Unwrap the backdrop and give it the sky image (17:07–17:31)

1. On Plane.010, use Unwrap in Edit Mode with the demonstrated Angle Based settings.
2. In Material.005, assign sky to the UV-fed Image Texture and use Color for Base Color. Choose the initial fill on your asset because its exact RGBA is unreadable.

Original frame at 1050.000 s.

The completed Material.005 chain shows sky in the node and under Base Color.

The backdrop has its own image target for the later textured sky pass.

Expected result: The backdrop has usable UVs and Material.005 identifies sky as its paint image.

Recommendation. If the image placement is reversed, inspect the plane's UV orientation before painting.

## 29. Compare cloud UV layouts and run Smart UV Project (17:31–18:31)

1. Inspect Plane.012 in Edit Mode. Compare the compact tapered layout, the taller angled layout, and the broad outline that follows the cloud profile. The commands between these three layouts are unresolved.
2. Use Smart UV Project on the selected cloud mesh with the demonstrated settings. Inspect the resulting islands for paint coverage.

Original frame at 1095.000 s.

The Smart UV Project settings appear beside selected cloud islands and the dense cloud cage.

A profile-shaped layout suggests projection from a view. Smart UV Project is the directly visible operation that produces the later separated islands.

Expected result: Several elongated and smaller islands appear in the UV tile while the cloud mesh stays selected.

Recommendation. Evaluate overlap and margins on a different cloud before painting, especially with the demonstrated zero Island Margin.

## 30. Assign independent paint images to the two clouds (18:31–19:16)

1. In Object Mode on Plane.012, build the UV-driven base-color chain on Material.006 and create clouds using the displayed blank settings.
2. Select the shorter Plane.011 cloud and create Material.007 with Clouds_2 in the same chain. Choose its image dimensions and fill for your own asset because the creation form is unavailable.

Original frame at 1155.000 s.

The shorter cloud uses Clouds_2 while the left Image Editor still shows clouds.

Each cloud can be painted separately. The two image names are case-sensitive identifiers in the source scene.

Expected result: The long cloud targets clouds and the shorter cloud targets Clouds_2, each through its own material.

Recommendation. Check the Shader Editor breadcrumb and active Image Texture before switching paint targets.

## 31. Set up trees_2 and inspect which rocks still use road (19:16–20:10)

1. Inspect the slender tree UVs on Plane.008 in Edit Mode. In Object Mode, give it Material.008 with trees_2 driving Base Color through the UV chain.
2. Inspect the existing shared Material.001 on the selected rock and terrain objects before changing any images. Choose trees_2 dimensions and fill for the practice asset.

Original frame at 1185.000 s.

The narrow tree group is active with trees_2 assigned in Material.008.

The selected geometry and its active material determine which image is affected. The source opens on multiple objects that still share road.

Expected result: Plane.008 has its own paint target and the shared road image is identified on neighboring objects.

Recommendation. Open the image datablock from the active node or paint slot when the left editor still displays the previous image.

## 32. Unwrap the rocks and set up the rocks and mountains_2 images (20:10–20:54)

1. On Plane.014 in Edit Mode, unwrap the selected pieces with the shown Angle Based settings. Create Material.009 and its UV-fed rocks image. Inspect the tall narrow islands and the smaller pieces over the image.
2. Return to Object Mode and give the lower mountain layer Plane.009 its own Material.010 and paint image mountains_2. Confirm the finished name in the Image Texture node.

Original frame at 1230.000 s.

The rocks image is assigned while the rock UV outlines remain visible in the UV Editor.

The rocks and foothills now have independent paint surfaces available for subsequent passes.

Expected result: The rocks UVs and image line up in the editor, and the lower ridge shader identifies mountains_2.

Recommendation. Check island spacing at the intended paint resolution before using a zero-margin unwrap on another mesh.

## 33. Activate the sky paint slot and load Brush_16 (20:54–21:46)

1. Select Plane.010, enter Texture Paint, activate sky, and switch the viewport to Rendered shading. Use the paint slot and shader to confirm the target.
2. Open brushes.blend in the Append browser and navigate to Brush. Append Brush_16 and activate it as Draw. If the library is unavailable, use a textured Draw brush with a comparable irregular stamp.
3. Orbit out of the camera to inspect the rectangular backdrop and the long cloud in front of it.

Original frame at 1297.500 s.

Brush_16 is active on sky with Blend, Radius, Strength, and its textured thumbnail visible.

The library file and brush image are prerequisites for matching the original stamp closely. The full image path and packing status are unspecified.

Expected result: Texture Paint targets sky, and the selected stamp makes irregular marks on the backdrop.

Recommendation. Test a small stroke and verify access to the brush image if the result looks uniform.

## 34. Inspect face direction and linked tree geometry (21:46–22:17)

1. Use Face Orientation as a diagnostic equivalent in an oblique view and compare the faces visible toward the camera. Locate the initial pale paint patch on the backdrop.
2. Activate Plane.008 in Edit Mode and use Select Linked on individual narrow tree pieces. Compare the highlighted geometry with its UV outlines.

Original frame at 1335.000 s.

Several narrow tree pieces and their UV outlines are selected while Select Linked remains visible.

The red and blue appearance is consistent with Face Orientation. A correction command or confirmed change to normals is unspecified.

Expected result: Disconnected pieces can be selected individually and matched to their visible UV outlines.

Recommendation. Check the intended front side of each card before editing normals.

## 35. Paint the mottled blue sky and check image persistence (22:17–22:48)

1. Return to sky on Plane.010. From a nearly frontal view, overlap pale-blue Brush_16 marks across the backdrop, then inspect the coverage inside the camera border. Match the bluer upper sky and lighter mottling below by eye.
2. Save the .blend. Recommendation. Run Save All Images in Texture Paint and reopen the working project to verify sky persists.

Original frame at 1350.000 s.

Broad mottled pale-blue coverage is visible behind the dark cloud and mountain silhouettes.

The project save is confirmed in the source. Save All Images appears in Quick Favorites, with completion of the image save unconfirmed.

Expected result: The camera crop contains a mostly continuous mottled blue sky behind the scenery.

Recommendation. Sample the brush at the working viewport scale and inspect uncovered areas within the camera crop before saving.

## 36. Add cloud emission and inspect the ground and road shaders (22:48–23:46)

1. Select the broad ribbon Plane.012 and enter Texture Paint on clouds. Keep Image Texture Color linked to Base Color and also connect it to Color under Emission. Set Emission Strength to 1.000 for the demonstrated cloud state.
2. Inspect Plane with ground and Plane.002 with road in Object Mode, then return to the finished clouds graph. The sampled road wire is being dragged toward Color under Emission.

Original frame at 1425.000 s.

The completed clouds shader feeds the same image into Base Color and Color under Emission.

The broad ribbon appears pale by the time the emission link is being dragged. Its prior paint strokes and the road link's completion at this moment are unresolved.

Expected result: The broad pale cloud is distinct from the dark short ribbon and its two Color links are visible.

Recommendation. If emission has little effect, inspect both the Color link and Strength in the active cloud material.

## 37. Check cloud mottling from the side and in the camera (23:46–24:32)

1. Use the smaller Brush_16 setup as a reference for pale blue flecks on clouds. Inspect the broad ribbon, shorter ribbon, and painted backdrop in User Perspective.
2. Return to Camera Perspective and Object Mode. Judge how much of the mottling remains visible at the final framing.

Original frame at 1455.000 s.

The oblique view separates the painted sky plane from the long flecked and short dark ribbons.

The last camera sample shows a mostly even pale broad cloud. The intervening treatment that reduced the visible mottling is unresolved.

Expected result: The main cloud reads light and distinct, with its layered relationship to the backdrop and second cloud clear from the side.

Recommendation. Test the mottling at camera scale before increasing coverage.

## 38. Paint the mountain base, violet tint, and branching highlights (24:32–25:02)

1. Paint Plane.007 on mountain. Verify that its image drives Base Color and Color under Emission at Strength 1.000. Build a pale blue base with Brush_16, increasing the radius from the local patch to the broad pass.
2. Tint the lower slopes muted violet while preserving the light upper faces. Test fine branching mottling with brush_13 and the displayed violet-to-pale Gradient ramp.

Original frame at 1500.000 s.

The brush_13 Gradient setup accompanies bright branching marks on the middle and lower slopes.

These samples show a progression from partial blue to full coverage, then a lower tint and light textured marks. Colors without numeric readouts are visual choices.

Expected result: The upper ridge remains cooler and lighter while violet slopes carry broken pale markings.

Recommendation. If the lighter marks merge, use fewer overlapping stamps or reduce brush coverage in a test area.

## 39. Deepen the mountain bases and paint pale summit caps (25:02–25:39)

1. Return to Brush_16 in Color mode. Build deep blue-violet low on the range, then cover the main faces in brighter lavender with a broken transition.
2. Use the visible near-white caps as the target for the double summit and smaller peaks. Keep lavender below the caps and break up the darkest base as in the later Object Mode view.

Original frame at 1530.000 s.

Near-white summit caps sit above lavender faces and a deep violet base.

The visible violet swatch in the cap checkpoint records the brush at that instant. The actual pale cap color, application settings, and strokes are unspecified.

Expected result: Pale peaks read clearly at camera scale, and irregular dark and lavender areas define the slopes below.

Recommendation. Compare the broken edge of the caps with the silhouette and let violet remain visible in places.

## 40. Paint the second cloud and test pink foothill textures (25:39–26:16)

1. On Plane.011, confirm Clouds_2 in Texture Paint and use a pale cool pass with Brush_16. Check that its Color drives Base Color and Color under Emission.
2. On Plane.009, lay in the pink mountains_2 base and compare the pink triangle in the Image Editor with the hills in camera. Test Brush_15 with the displayed Gradient setup, then compare the later mostly flat pink state before selecting rocks.

Original frame at 1560.000 s.

Brush_15 creates broken pale marks on the pink foothill image and faces.

The later flat state could reflect an undo or revision. The gradient pass is a demonstrated trial, and the later foothill finish has a different visible texture.

Expected result: The short cloud reads pale with some darker detail, and the two low foothills are identifiable on mountains_2.

Recommendation. Verify the active paint selector when the Image Editor continues to display mountains_2 after a target switch.

## 41. Color the rocks, texture the foothills, and paint the ground pink (26:16–27:24)

1. Build pale violet on rocks, then add smaller deep-blue patches and magenta variation. Check the major stones and low ridges in Object Mode.
2. Use the later foothill state as a guide for streaks and darker red-pink patches. The brush for that later hill pass is unspecified.
3. Select Plane and paint ground broadly in pink and violet. Keep the winding dark bands readable as the colored field develops.

Original frame at 1635.000 s.

The ground is turning pink around the winding slate-gray bands with ground active.

The rock, hill, and ground images carry distinct color roles. Use the active image and its geometry to control where each pass lands.

Expected result: Rocks show violet, deep blue, and magenta variation. Hills show broken pink texture, and the ground reads pink around the dark bands.

Recommendation. Identify which winding bands belong to separate geometry or materials before choosing how to isolate your ground pass.

## 42. Build indigo tree bases and compare highlight treatments (27:24–28:30)

1. Paint a deep-blue base on trees_2, then switch to trees_1 for the large foreground group. Test broad pale-mint patches on trees_1 with Brush_16.
2. Try the finer flower_5.jpg pattern with brush_13 on trees_2 using a pale Gradient. Compare the later dark navy-to-indigo ramp and switch back to trees_1 to bring both groups toward dark blue-violet with sparse marks.

Original frame at 1710.000 s.

Trees read predominantly blue-violet with light flecks as brush_13 returns to Color mode on trees_1.

The demonstration compares strong pale coverage with a darker textured result. The exact gradient color components and the intervening revisions are unresolved.

Expected result: Both near and distant conifers frame the pink ground with dark silhouettes and broken highlights.

Recommendation. Judge fleck size in the camera view and reduce broad mint coverage if it flattens the branches.

## 43. Compare stronger pale tree accents and a pale road trial (28:30–28:54)

1. Use brush_13 as the reference for building more pale coverage on trees_1, especially on the tall left and near left-middle conifers.
2. Compare the near-white mottled road trial with the preceding dark road. Inspect Link/Transfer Data if checking material sharing. The source shows the menu after the road is already pale, with the executed command unresolved.

Original frame at 1733.000 s.

The road is already pale when Link/Transfer Data appears.

The visual trial tests how a light road competes with pale tree marks, clouds, and summit caps. Exact settings for the pale road are unspecified.

Expected result: The wide foreground sweep and narrower stretches read continuously in the pale trial state.

Recommendation. Check the road material and image directly when tracing the source of a color change.

## 44. Reposition the foreground rock UV island and refine its paint (28:54–29:17)

1. Select Plane.013, enter Edit Mode, and move the narrow UV island against rocks using Smooth proportional influence as needed. Treat the sampled movement as an in-progress readout.
2. Verify Material.009 with rocks feeding Base Color and Color under Emission at Strength 1.000. Switch to Texture Paint and use brush_13 for a few pale flecks over a blue-violet base.

Original frame at 1748.000 s.

The foreground rock's selected UV island is being adjusted beside a wider red textured island.

Moving the island changes which part of the shared image colors this rock. The committed UV location and exact base-fill command fall between samples.

Expected result: The selected low rock near the small central-right tree has a blue-violet base and restrained pale texture.

Recommendation. Use the active rock face and a test stroke to check that the island samples the intended region.

## 45. Darken the conifers and bring the road back to slate (29:17–30:16)

1. On trees_1, compare the pale-pink Brush_14 setup with the subsequent dark indigo setup. Break up broad pale areas while leaving scattered marks. Review against the pale road with Camera active.
2. Switch to road on Plane.002 and use the dark Brush_14 pass to reduce white coverage across the near sweep and central bend. Leave irregular pale patches in the distance.

Original frame at 1809.000 s.

Brush_14 is active on road as slate overtakes the earlier pale foreground sweep.

The road and the nearest trees become darker foreground elements while the peaks and clouds stay light.

Expected result: The tree masses read indigo with sparse pale detail, and the foreground road is mostly slate with mottling.

Recommendation. If the road loses its shape, keep pale patches near a bend that is difficult to read.

## 46. Tint the cloud and finish the road in blue-violet (30:16–31:21)

1. Use diffuse lilac-pink patches as a target for the broad left cloud while preserving the light outline. The paint sample shows Plane.011 and Clouds_2 active while the left cloud already displays the tint. Identify the image that actually controls the intended cloud on your scene before painting.
2. Inspect the cloud in the tighter camera view, then return to the wide composition. On Plane.002, use the blue-violet Brush_16 pass on road and retain a little broken texture near the front edge.

Original frame at 1880.500 s.

The wide review shows a bluer winding road, a softly tinted left cloud, and indigo conifers.

The sampled cloud target and the visible tint establish simultaneous states. The exact cloud stroke and the camera navigation confirmation are unresolved.

Expected result: The left cloud stays pale with soft lilac variation, and the road reads blue-violet in the wide frame.

Recommendation. Use a reversible test mark to confirm the controlling image before tinting a cloud in a scene with overlapping ribbons.

## 47. Add a separate cube with a volume-only shader (31:21–32:04)

1. Keep the pre-fog camera view for comparison. Add a mesh cube, scale it around the valley, and create Material.011.
2. In the Shader Editor, connect Principled Volume Volume to Material Output Volume and clear the Surface input. Inspect the initial dense state from the side.

Original frame at 1920.000 s.

Material.011 has a single Volume connection and the large cube appears as a dense volume.

The mesh bounds contain the fog. Its final size and elevation should be chosen for the valley in use.

Expected result: The cube loses its opaque surface and becomes a volume whose bounds cover the intended region.

Recommendation. If the cube still looks solid, check that Material Output Surface is empty.

## 48. Lower the fog and compare two uniform emission settings (32:04–32:36)

1. Set Density to 0.010 and lower Cube along global Z. Use the camera crop to place the bank over the valley floor.
2. Compare white Emission Color at Emission Strength 0.100 and 0.010. Start adding Noise Texture after seeing the road return through the lower-emission preview.

Original frame at 1935.000 s.

The lowered uniform fog at Emission Strength 0.100 forms a bright bank over the valley.

The live move and the later Move panel record relative values at different moments. The absolute cube transform remains unspecified.

Expected result: The fog sits low, and Emission Strength 0.010 lets more terrain remain visible than the bright preview.

Recommendation. Check box elevation and Emission Strength if the bank hides the foreground silhouettes.

## 49. Preview a noise mask and connect it to volume Density (32:36–33:09)

1. Connect Noise Texture Fac to Color Ramp Fac. Use a black-to-white RGB Linear ramp and temporarily wire Color Ramp Color to Material Output Surface to inspect the patches.
2. Remove that preview wire and connect Color Ramp Color to Principled Volume Density. Keep the Volume output connected to Material Output Volume. Inspect the irregular gaps, then tint Principled Volume Color toward lavender.

Original frame at 1973.000 s.

The ramp now drives Density, Surface is empty, and irregular gray fog leaves openings over the ground.

The temporary surface preview helps locate bright and dark areas of the mask. Routing the ramp to Density turns it into uneven fog.

Expected result: The preview patches become translucent banks with openings around the road and terrain.

Recommendation. If grayscale patches still cover the cube faces, remove the temporary Surface link and check the Density connection.

## 50. Refine the density ramp and cool the haze (33:09–34:16)

1. Raise the dark threshold until the road and pink terrain show through in broad openings. Use the demonstrated black stop as a refinement reference, then compare the later white stop and paler blue volume Color.
2. Enlarge Camera Perspective and let the viewport accumulate samples before judging the mist around the trees and foothills.

Original frame at 2025.000 s.

The late density graph shows a pale-blue volume Color and the white ramp stop at Pos 0.971.

The exact final black stop and numeric tint are unspecified. The image shows a rendered viewport preview of the low haze.

Expected result: Cool low mist separates the middle ground while leaving the road and nearest silhouettes legible.

Recommendation. If the mist closes all the openings on your scene, test the ramp spacing and emission against the camera preview.

## 51. Duplicate a plant card and create the transparent plant_3 image (34:16–35:09)

1. Inspect the banks, rocks, and tree bases. Duplicate an existing UV-mapped plant card with Linked unchecked and place the copy along the valley floor. Check whether the material is still shared.
2. Create plant_3 as a blank image with a transparent background in the existing Image Texture slot. Preserve Texture Coordinate UV → Mapping Vector → Image Texture Vector. Connect image Color to Base Color and Color under Emission, image Alpha to Principled BSDF Alpha, and BSDF to Material Output Surface.

Original frame at 2108.000 s.

The plant_3 paint context shows the transparent card's UV, color, emission, and alpha connections.

An unlinked object duplicate can still share a material. The source carries over plant and plant_1 as a starting setup and then replaces the shared image with plant_3.

Expected result: The new image can carry color and opacity, with unpainted card areas transparent in the intended view.

Recommendation. Verify blank transparency and material users before painting or making multiple variants.

## 52. Paint slender foliage and prepare a broader foreground variant (35:09–35:49)

1. Texture Paint plant_3 with brush_13 and a pale primary color. Fit the slender foliage within the card and compare the pale stems at several scene positions. Check Plane.018 as its material becomes plant.001 while retaining plant_3.
2. Inspect the foreground Plane.017 in Object Mode and compare its mesh outline with the visible foliage. For the broader variant, use the sampled plant.002 and plant_1 setup with Brush_14 and Flower_2.jpg.

Original frame at 2123.000 s.

The maximized paint view shows pale slender marks, including trial marks clipped by straight card edges.

Several materials can reference the same painted image. Plane.017 later displays a separate material and image, while the exact copying and color sampling gestures are unresolved.

Expected result: Fine pale stems sit against the colored banks, and the variant's card edges are invisible wherever the image stays transparent.

Recommendation. Reduce the stamp radius or move the stamp inward if a straight edge cuts off a leaf or stem.

## 53. Place the slender cards and paint the broad plant_4 variant (35:49–36:24)

1. Seat Plane.018 at the far edge of the strip and adjust Plane.019 vertically at the near edge while it still shares plant.001 and plant_3.
2. Give the near card a separate material variant, plant.003, and create the 4096 × 4096 px alpha-enabled Blank image plant_4. Paint a pale broad-leaf clump with Brush_14 and keep the edges transparent.

Original frame at 2175.000 s.

The near card has a dense pale broad-leaf clump with plant_4 active in Texture Paint.

Changing the image on its own material variant lets the near card differ from the slender plants. The exact material-copy gesture is unresolved.

Expected result: The near-bank broad leaves are distinguishable from the surrounding fine stems and appear grounded in the camera view.

Recommendation. Check the clump's foot and transparent margins at camera scale before adding another card.

## 54. Distribute the foliage accents in the wide composition (36:24–36:54)

1. Return to wide Camera Perspective and fine-tune Plane.018 toward the central bank. Compare broad and slender clumps around multiple tree bases and both banks.
2. Preview a horizontal move for Plane.022 toward the left tree group. Use the distance from the nearest bank and trees as a placement guide.

Original frame at 2205.000 s.

The left-side foliage placement is shown mid-move with plant_1 visible in the shader.

The visible Plane.022 placement is a live horizontal preview. Its final absolute position is unspecified.

Expected result: Pale clumps appear at several depths without obscuring the winding strip or the principal silhouettes.

Recommendation. Space the clumps by their projected plant shapes and check ground contact in the camera.

## 55. Compare the editable valley with the finished shot (36:54–37:03)

1. Compare the foliage placement against the banks, rocks, and tree bases in the finished scene. Check how the pale plants, deep conifers, low fog, cloud bands, and summit caps read together.
2. Observe the central character and pale airborne marks across the two closing samples. Their production methods are unspecified.

Original frame at 2223.190 s.

The closing sample shows the layered valley with a small figure near center and pale airborne marks.

The finished presentation shows how the landscape layers read together and includes additional moving elements.

Expected result: The open winding strip, layered mountain silhouettes, pale sky bands, and sparse ground foliage are all discernible at the wide framing.

Recommendation. Compare your editable camera view with the full shot before making local detail adjustments.

## Finishing the lesson

Review the scene from the wide camera and an oblique view. Check the separate ground strip, layered ridges and clouds, UV paint targets, low volume, and alpha edges on the foliage. Recommendation. Save a working .blend, save or pack the edited image datablocks as appropriate, and reopen the project to verify that the painted textures persist. The source confirms an earlier project save, while completion of the later image save, fog save, and closing render command are unspecified. Source: B471 English original, lesson 23. Use the local original 23.mp4.

Source: B471 English original, lesson 23 (local original)


Narration evidence: English ASR recovered an introductory explanation through 38.00 s of 2223.29 s. Use visual evidence to cover the long demonstration that follows.

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
