# Lesson 15 · Layer a painted landscape for camera parallax

Turn a painted countryside into a Blender scene with depth. Import the illustration as separate planes, space them for parallax, trim the trailer mesh, and use camera-projected UVs to put the painted tree canopy and road on geometry with volume and depth.

**Source and handoff.** The B471 English original `15.mp4` begins the layer import in an unsaved Blender 4.5.0 scene (00:33). The completed countryside in Blender 3.5.1 is `Village_road.blend` (06:39). Lesson 16 opens on that same named landscape with camera keys already present. The exact project revision between recordings remains unverified. [Camera handoff and candidate methods](../modeling-and-layered-shots.md)

**Candidate methods.** Start at 00:42 to build a parallax stack from registered PNGs, 03:58 to project a painted tree onto canopy geometry, or 05:09 to project the road onto horizontal ground. To test transfer, use a different layered illustration and compare alignment from the reference camera with the depth revealed by a short lateral move.

Original frame at 390.000 s.

The wide Camera Perspective view at 06:30 shows a pale road entering from the foreground and receding into the painted countryside. The tractor and the trailer sit among vegetation in front of distant hills, clouds, and birds. This viewport view shows how the elements read together from the intended camera. The preceding oblique view shows the horizontal road surface and upright backdrop as separate scene elements.

## You will need

The footage shows Blender 4.5.0 for batch import and the separate transparency and floor demonstrations, and Blender 3.5.1 for the countryside project. The lesson caption describes mesh-plane image import as built in from Blender 4.2 onward. If you use another version, verify the available image-plane importer and transparency controls in that version. The 4.5.0 insert and the 3.5.1 project show different road image names. Their camera settings, image contents, and mesh geometry could not be matched from the footage.

Starting scene: You will need a Blender scene ready for a perspective camera, a layered illustration with transparent cutouts, and a reference for the original framing and canvas dimensions. The study note requires no additional files. Faithful reproduction requires the private demonstration artwork, including the 15 PNGs in 00_Projections and an original composition reference. The folder shows 01_base.psd, and the later Photoshop tab reads proj.psd. To continue directly from the later demonstration, you would need Village_road.blend and its linked or packed artwork. For practice, use your own illustration with separate foreground and background layers, a sparse trailer-like cutout, a painted tree on its own material-bearing plane, and an upright road or ground reference. Keep the tree and road source materials available for transfer to the new meshes.

An editable Chapter 2 project for this illustration remains unverified in the course inventory.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Batch import | 15 PNGs ordered from foreground to background. Shader Emission, displayed strength 1, Texture Alpha enabled with Straight. Size Mode Absolute, Height 1 m, Align +Y, Offset Planes enabled, offset direction -Z. Distance initially displays 0.1 m. At 01:10.7–01:11.6 the completed field reads 0.25 m just before import. |
| Preview and output | EEVEE in the Blender 4.5.0 preview. The later Blender 3.5.1 scene displays Resolution X 4409 px, Y 2160 px, 100%, Aspect X and Y 1.000, and Frame Rate 24 fps. Match the framing and dimensions to your source artwork. |
| Tree proxy | The displayed Add UV Sphere operation uses Segments 32, Rings 16, Radius 0.04 m, Generate UVs enabled, and Align World. Sphere.004 later shows a uniform scale operation of 1.732. Choose the dimensions and placement for your tree silhouette. |
| Tree and floor UVs | Project from View in Camera Perspective. The floor is projected once as a face, subdivided into a grid, and the projection command is opened again. The narration suggests subdividing three or four times. The final cut count and UV offset are unspecified. |
| Road material in the Blender 3.5.1 project | Material Properties shows road.png beside Emission and Alpha, Emission Strength 1.000, Blend Mode Alpha Blend, Shadow Mode Alpha Clip, and Clip Threshold 0.500. Test overlapping alpha in the renderer you intend to use. |

## 1. Prepare the illustration as ordered PNG layers (00:00–00:26)

1. Decide which parts of the illustration need to move independently, then export those parts as separate PNGs. Keep the original composition and its canvas dimensions for framing. If the illustration was made from a camera, keep that viewpoint as a reference.
2. Recommendation: export your own layers on a shared canvas so their positions line up when stacked. Preserve transparency where the layers behind them should show through.

Original frame at 25.000 s.

The 00_Projections folder shows 15 selected PNGs beside 01_base.psd, from foreground trees through the sky.

The layer files become individually editable scene elements. The clip opens with the files already prepared, so the PSD layer-splitting and PNG export controls are unspecified.

Expected result: You have separately importable PNGs and a reference composition with known pixel dimensions.

Recommendation: if a layer jumps out of position when previewed over the composite, check whether export cropped the canvas or shifted the artwork.

## 2. Place a perspective camera for the layer stack (00:30–00:41)

1. With the pointer in the 3D Viewport, press Ctrl+Numpad 1 to reach the demonstrated Back Perspective view.
2. Add a Camera and move it backward to leave space for the incoming planes. Aim it at the import area using the original composition as your reference. Choose the exact position and lens for your artwork.

Original frame at 40.000 s.

An oblique User Perspective view shows the selected camera set back from the 3D cursor.

The perspective camera establishes the viewing direction for the depth stack. The exact alignment command, displacement, and focal length are unspecified.

Expected result: The camera points into the area where the PNG planes will be placed, with room for layers at several depths.

Recommendation: if the planes later appear edge-on, orbit outside the camera and compare the direction of its frustum with the face of the imported planes.

## 3. Select the PNGs for one mesh-plane import (00:42–00:53)

1. Open Add with Shift+A and follow the displayed Image → Mesh Plane route. Open 00_Projections or the folder containing your own exported layers.
2. Select the PNGs together, leaving the PSD unselected. Check that the displayed order runs from the closest artwork to the background before confirming the import settings in the next step.

Original frame at 51.000 s.

The Blender file browser shows the selected numbered PNGs with 99_sky.png at the end.

The ordered batch gives the importer the foreground-to-background sequence. The demonstrated set includes two bird files with the same numeric prefix.

Expected result: The foreground tree PNG comes first, the sky comes last, and only the intended PNGs are selected.

Recommendation: if your file browser puts a background layer near the beginning, adjust the filenames or sort order and check the selection again.

## 4. Import a spaced stack of emissive image planes (00:54–01:16)

1. In Material, set Shader to Emission and use the displayed strength of 1 if you want the painted appearance to stay independent of scene lighting. Under Texture, keep Alpha enabled with Straight for the demonstrated cutouts.
2. In Transform, set Size Mode to Absolute and Height to 1 m. Use Align +Y, enable Offset Planes, and choose -Z in the offset direction control. At 01:09, Distance still reads 0.1 m. At 01:11 it reads 0.25 m after the instructor edits the field. Choose a small starting distance for your artwork and verify the result from the camera.
3. Confirm the import and orbit to check that the PNGs became separate parallel mesh planes.

Original frame at 75.000 s.

The viewport shows the separated plane outlines and the message Added 15 Image Plane(s).

Emission preserves the illustrated shading, and alpha lets the layers behind each cutout show through. The offset direction is an importer setting. Use an oblique view to verify the actual stacking direction in the scene. The full generated shader graph is unverified.

Expected result: Fifteen separate textured planes form a depth stack in the demonstration. Your batch should produce one editable mesh plane per selected image.

Recommendation: if planes overlap exactly or extend away from the intended view, check Align, Offset Planes, and the direction against the camera frustum.

## 5. Preview the composite and establish camera framing (01:18–01:34)

1. Set Render Engine to EEVEE for the demonstrated preview and enter Camera Perspective.
2. From the camera view, use the displayed Shift + ~ shortcut to start navigation. Reposition the view to compare the sky, hills, road, and foreground overlap with the original composition. Choose the camera position from that comparison.

Original frame at 87.000 s.

The assembled landscape is visible in Camera Perspective while the navigation controls are active.

Seeing the planes together gives you a first framing reference before you set the final output dimensions. The movement controls are consistent with Walk Navigation. The exact camera transform and lens are unspecified.

Expected result: The layers read as one landscape, with the camera border available to judge coverage and cropping.

Recommendation: if the landscape fills only a small part of the camera border, compare with the original framing and inspect the output aspect ratio before committing a large camera move.

## 6. Match Blender's output to the source canvas (01:35–02:06)

1. Open Output Properties → Format. Read the source composition's pixel dimensions in Photoshop's Image Size dialog or in your artwork editor.
2. For the demonstrated canvas, set Resolution X to 4409 px and Y to 2160 px, use 100%, and keep Aspect X and Y at 1.000.
3. Recommendation: if you need a different delivery size, preserve the source aspect ratio or reframe deliberately. Check the target format's requirements for odd dimensions. The illustrated example uses a width of 4409 px.

Original frame at 121.000 s.

The Blender 3.5.1 project shows the wide camera frame and the canvas-matched 4409 × 2160 output.

The earlier Blender view displays 1920 × 1080. Matching the source dimensions restores the intended frame proportions before fine positioning. The clip does not establish the transition between the two Blender scenes.

Expected result: The Format fields reflect the source or intended delivery size, and the camera border has the correct proportions for composition checks.

Recommendation: if the border is wider or narrower than expected, compare Resolution X and Y and check both pixel-aspect fields.

## 7. Inspect layer depth and identify gaps in the camera frame (02:10–02:39)

1. Orbit with Middle Mouse and pan with Shift+Middle Mouse in User Perspective. Locate the active camera, the nearest cutouts, and the sky at the rear of the stack.
2. Return to Camera Perspective with Numpad 0. Inspect the frame edges and preview a small rotation with R to see which boundaries become exposed.
3. Recommendation: test parallax with a small sideways camera translation. Compare a nearby landmark with a distant one, then restore the baseline framing before adjusting the layers.

Original frame at 156.000 s.

The active camera is in a rotation preview, with background coverage gaps visible inside the camera frame.

The oblique view reveals separation that is easy to miss in the composite. The camera view reveals how much spare coverage you have when the framing changes. The displayed rotation is a live preview.

Expected result: You can identify exposed layer boundaries in the camera frame and see which artwork sits nearest and farthest from the camera.

Recommendation: if you need to judge depth-dependent movement, translate the viewpoint and compare the change in near and far landmarks.

## 8. Move the background farther back and preserve its apparent size (02:40–03:04)

1. Use G to move distant layers such as the sky, clouds, and mountains farther from the camera while keeping the foreground artwork closer. Inspect the separation from an oblique view.
2. Return to Camera Perspective with Numpad 0. Uniformly enlarge planes that became too small after moving them back, then reposition them to restore overlap with neighboring layers.
3. Choose the depth and scale for your artwork and intended camera travel. Check the complete camera frame for exposed sky edges before proceeding to the trailer.

Original frame at 170.000 s.

The oblique view shows mountains active between the distant backdrop and the foreground cluster.

Moving an image plane away makes it appear smaller in perspective. Uniform scale compensates for the change while preserving the illustration's proportions. The demonstrated final offsets and scale factors are unspecified.

Expected result: The foreground and background are visibly separated from the side, and the background covers the necessary camera area at the intended composition.

Recommendation: if the sky covers only the center of the camera frame, compare its edges with the camera border after uniformly resizing and repositioning it.

## 9. Trim the trailer plane to a rectangular patch (03:05–03:29)

1. Select the telega trailer plane, isolate it with Numpad /, and enter Edit Mode. Zoom in on the painted trailer.
2. Use Ctrl+R for Loop Cut and Slide. Put a vertical cut just past the trailer and horizontal cuts above and below it so one face contains the complete illustration.
3. Press 3 for Face Select and select the trailer-bearing face. Press Ctrl+I to invert the selection. Open Delete with X and choose Faces, as directed by the narration.

Original frame at 205.000 s.

One selected rectangular face contains the trailer bed, rails, and wheels.

The cuts separate the painted area from most of the empty rectangle. The later close view is consistent with a smaller retained patch. The Delete menu capture precedes confirmation, so the precise final topology is unspecified.

Expected result: The retained patch contains the complete trailer and a small protective margin, ready for a tighter cut.

Recommendation: before using X, confirm that the trailer-bearing face is outside the inverted selection and that the cuts clear the wheels and rails.

## 10. Trace a tighter trailer cutout with Knife (03:30–03:39)

1. Stay in Edit Mode and press K. Start at an edge as directed in the lesson, then place Knife points with the left mouse button outside the painted bed and wheels. Press Enter to confirm the cut.
2. Recommendation: bring the cut back to a boundary or close the contour so the surplus can be selected separately. Inspect the retained faces before deleting the surplus.

Original frame at 216.000 s.

The Knife path is in progress, with points tracing underneath the trailer wheels.

A tighter outline reduces the amount of empty mesh around a sparse painted object. The frame shows the live path, leaving contour closure, confirmation, and final face deletion unspecified.

Expected result: The Knife path isolates the surplus while keeping all painted parts of the trailer on the retained mesh.

Recommendation: if the path clips a rail or wheel, move the cut outward and allow a small margin for the thin painted details.

## 11. Identify transparency problems where image planes overlap (03:40–03:57)

1. Inspect overlapping cutouts in the rendered viewport from an oblique angle. Look for rectangles that cover artwork which should show through.
2. Open Material Properties for an affected layer and inspect Surface, Alpha, and Render Method. In the separate Blender 4.5.0 example, the active material displays Dithered while the narration discusses Blended and mentions Cycles.
3. Recommendation: compare several overlapping layers from both the camera and an oblique view in your intended renderer before choosing a setting.

Original frame at 234.000 s.

Opaque-looking rectangles remain in the viewport while the selected material displays Render Method Dithered.

The insert documents a symptom to look for in a layered scene. The active engine, source image output sockets, and any successful setting change remain unspecified.

Expected result: In your scene, transparent areas reveal the correct layers behind them. The insert still shows artifacts at the end of the comparison.

Recommendation: verify that the intended image supplies Alpha, then reproduce the symptom with two or more overlapping layers while evaluating the material setting.

## 12. Build tree canopy volume from UV spheres (03:58–04:14)

1. In the Blender 3.5.1 countryside scene, keep the painted tree plane in place. Add a UV sphere over a large canopy mass.
2. Move and scale overlapping spheres to follow the painted canopy. Use a larger central form and smaller surrounding forms as needed. Check the silhouette from the intended camera as well as the depth from an oblique view.
3. Choose the sphere sizes and count for your artwork. The displayed add and scale values are demonstration examples.

Original frame at 252.000 s.

Six selected rounded forms cover the painted canopy, with Sphere.005 active.

These forms give the canopy volume for the camera to see during a viewpoint change. Their surfaces will receive the source tree material in the next step.

Expected result: The rounded forms occupy the main canopy masses without obscuring the intended outline from the reference camera.

Recommendation: if the forms protrude past the painted silhouette, adjust individual spheres and check the camera view after each change.

## 13. Link the source tree material to the canopy forms (04:15–04:19)

1. In Object Mode, select the canopy forms and make the material-bearing trees_1 plane active. To set the active object, Shift-select that source plane last.
2. Press Ctrl+L and choose Link Materials. Keep the source tree plane available for the camera-view comparison.

Original frame at 257.000 s.

trees_1 is active, the operation is set to Link Materials, and painted imagery appears on the selected forms.

The canopy uses the material already carrying the painted tree. The next step sets how that image maps onto the curved geometry.

Expected result: The receiving forms use the tree material and are ready to have their UVs projected from the camera.

Recommendation: if the forms stay gray, check whether trees_1 was active and whether the proxy objects received its material.

## 14. Project canopy UVs from the reference camera (04:20–04:41)

1. Enter Camera Perspective with Numpad 0. Select the receiving canopy geometry, enter Edit Mode, and press A to select all of the receiving mesh.
2. With the intended view active, press U and choose Project from View. The accelerated sequence revisits the same command on several selected foliage regions.
3. Recommendation: compare the canopy with the original painted trees from the reference camera, then inspect any stretched edges or doubled silhouettes through the intended camera move.

Original frame at 265.000 s.

The UV Mapping menu highlights Project from View over the tree proxy in Camera Perspective.

The operation lays out the texture from the viewpoint used to judge the painted silhouette. The footage leaves the transition to the later Sphere foliage mesh and the saved UV state unspecified.

Expected result: The texture follows the canopy shape from the reference camera and reads as part of the scene when the selection overlay is cleared.

Recommendation: if the paint and silhouette are offset, return to the intended camera, verify that the receiving faces are selected, and repeat the projection from that view.

## 15. Fit duplicated foliage beside the trailer and fence (04:42–05:08)

1. Work on individual textured pieces of the Sphere foliage mesh in Edit Mode. Use G and S to fit a piece and Shift+D to duplicate it near the fence.
2. Pan and orbit to check its depth relative to the trailer and fence. Return to Camera Perspective to judge the silhouette and placement, then leave mesh editing and inspect the ground and surrounding artwork from an oblique view.

Original frame at 286.500 s.

An orange foliage lobe is visible near the fence during an Edit Mode duplicate move.

The placement pass reuses rounded foliage in nearby scene elements. The recorded values describe temporary transforms or the visible operator panels. The final placement and visibility are unspecified.

Expected result: The added foliage reads in the intended place beside the fence in the camera frame and fits the foreground depth when you orbit.

Recommendation: if the piece looks correct from the camera but intersects the fence from the side, adjust its depth and recheck the silhouette in Camera Perspective.

## 16. Add a level floor and fit it to the painted road (05:08–05:45)

1. Keep the upright 03_road image plane as the artwork reference. Add a separate mesh plane and place it horizontally beneath the painted road.
2. Fit the new Plane in Camera Perspective. Keep it level and size and position it so the far edge reaches the distant end of the painted ground and the near extent covers the road at the bottom of the frame.
3. Choose the dimensions and position for the established camera and your specific artwork.

Original frame at 340.000 s.

The upper arrow marks the far edge near the narrow end of the road. The lower arrow marks the camera's bottom boundary, with the floor extending forward beyond it.

The lesson switches to a separate Blender 4.5.0 example for this operation. Plane is the horizontal destination for the projection. 03_road supplies the original artwork and material.

Expected result: The far edge reaches the painted ground boundary, and the plane has enough foreground extent to cover the bottom of the camera view.

Recommendation: if the distant edge lines up but the bottom cuts off the road, extend the floor toward the viewer and check that the far edge still lines up.

## 17. Assign the road material to the fitted floor (05:45–05:52)

1. Assign the existing 03_road material to Plane. Keep the road image and its alpha available through that material so the painted ground can sit over the other layers.
2. Make Plane active and use Numpad 0 to work from the camera used to fit it.

Original frame at 350.000 s.

The horizontal Plane is active in Camera Perspective (Local), with 03_road in its material slot.

The destination uses the source artwork. The narration calls for copying the material, and the slot shows a material shared by two users. The exact assignment command and shader connections are unspecified.

Expected result: The floor's material slot reads 03_road and the transparent parts of the artwork reveal the checkerboard in the isolated view.

Recommendation: if the new plane stays untextured, check that you assigned the existing material from 03_road to Plane. Inspect the UVs after the next operation if the image is present but misplaced.

## 18. Project the road onto the floor from the camera (05:52–05:58)

1. With Plane selected in the established Camera Perspective, enter Edit Mode and select the floor face.
2. With the pointer in the 3D Viewport, press U and choose Project from View. Inspect the road and its shoulders in the same camera framing used to fit the floor.

Original frame at 355.000 s.

Project from View appears as the last operation, and the road is visible on the selected floor face.

This gives the horizontal mesh a UV layout based on how the road should look from the reference viewpoint.

Expected result: The painted road and pale shoulders sit in the intended foreground area in the camera view.

Recommendation: if the road shifts substantially, verify the active camera view and the fit of the floor before projecting again.

## 19. Subdivide the floor and revisit the projection (05:58–06:03)

1. With the initially projected face selected, run Subdivide to create an editable grid. The caption suggests three or four repetitions. The demonstrated Number of Cuts, exact repetition count, and final face count are unspecified.
2. Keep the grid selected in Camera Perspective and reopen Project from View. Recommendation: if your grid needs reprojection, apply it from that same view and compare the road and shoulders afterward.

Original frame at 360.000 s.

The selected floor is now a grid, with Subdivide in the operation panel and Project from View highlighted again.

The floor receives its first projection as a single face. Subdivision produces a grid for further editing. The clip shows the second projection menu open and leaves confirmation unspecified.

Expected result: The floor has visible grid edges in Edit Mode and the painted road remains recognizable in the camera view.

Recommendation: if the image no longer lines up after reprojection, check that the entire grid was selected and that the reference camera framing was active.

## 20. Inspect floor placement and open UV Editing (06:03–06:13)

1. Inspect the textured Plane in Camera Perspective, then orbit to check how the horizontal surface relates to the upright image layers. The Blender 4.5.0 insert shows an object move in the 3D Viewport during this inspection.
2. Open UV Editing with Plane in Edit Mode. Use A with the pointer in the editor whose mesh or UV selection you want to change. The narration suggests trying A again if the initial selection fails. Verify the visible selection before moving anything.

Original frame at 371.000 s.

In Blender 3.5.1, the UV Editor shows road.png and its projected grid while the 3D Viewport shows the selected floor in an oblique view.

The footage returns to the Blender 3.5.1 project for this UV workspace. The two editors expose different parts of the fit: the road image relative to the UV grid and the floor mesh relative to the camera and standing layers.

Expected result: You can see the projected grid over the road image and identify the corresponding horizontal geometry in the oblique view.

Recommendation: if A selects a different part of the scene than intended, put the pointer over the target editor and check whether the mesh is in Edit Mode.

## 21. Fine-tune the road UVs while comparing the camera view (06:14–06:28)

1. Switch the right 3D Viewport to Camera Perspective and select the projected grid in the left UV Editor.
2. If the road needs alignment, make a small UV translation in the left editor while watching the road and its shoulders on the right. Choose the offset by eye for your own artwork.
3. Return to an oblique Object Mode view to inspect the textured horizontal floor in relation to the upright rear artwork, other image layers, and camera.

Original frame at 380.000 s.

The UV Editor shows a live UV move while the right viewport shows the same floor in the camera composition.

Moving the selected UVs shifts the painted road across the floor surface. The earlier 3D transform moved the floor object. The committed UV coordinates are unspecified.

Expected result: The road leads into the composition from the foreground and remains readable across the horizontal floor in the oblique view.

Recommendation: if the road drifts away from the intended foreground edge, undo the UV move and use a smaller offset while watching the right-hand camera view.

## 22. Review the assembled landscape, then inspect the backdrop (06:29–06:46)

1. Return to Camera Perspective with Numpad 0. Inspect the full composition, including how the foreground road leads past the trailer and tractor toward the distant scenery.
2. Use viewport zoom and pan to inspect details. The closing demonstration enters Walk Navigation with Shift plus grave accent and uses W to move toward the distant hills and clouds.
3. Recommendation: after inspecting the backdrop, verify the camera framing you intend to keep before saving a working copy.

Original frame at 400.000 s.

The camera is active in a tighter view of the scene, with the Walk Navigation controls visible below the viewport.

The wide view shows how the layered planes and projected geometry work together. The closing move brings the background into view at a larger scale. The final camera transform and any keyed or saved state are unspecified.

Expected result: In the wide view, the road carries the eye from the foreground into the scene. During the close inspection, the distant hills, clouds, and birds are easy to inspect.

Recommendation: if your review ends on the backdrop close-up, restore your intended wide framing before saving the scene for a later camera pass.

## Finishing the lesson

Check the scene from the reference camera and from an oblique view. From the camera, inspect the sky coverage, painted tree silhouette, and continuity of the road. From the side, confirm that the upright layers are spaced, the canopy has volume, and the road lies on the horizontal mesh. Recommendation: save a working copy with the artwork dependencies available, and verify the active camera after experimenting with navigation. Source: B471 English original, lesson 15.

Source: B471 English original, lesson 15 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
