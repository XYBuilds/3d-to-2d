# Lesson 20 · Project a painted render back onto its geometry

**Original and starting point.** B471 English `20.mp4` shows `oasis_Clear.blend`. The projection requires a framed blockout, its render and an overpaint aligned to that render. At 00:14 the diagram calls for a fixed camera and frame. Record both before rendering. A separate camera can animate close to this view. Evaluate any new viewing angle for areas that the painting does not cover.

**Candidate method.** At 03:10 the viewport reads `Camera Perspective` and the active object overlay includes `(74)` and `<F_74>`. The instructor selects the receiving faces and uses `Project from View` from this timeline frame. At 03:39 `Middle.png` is being connected to `Principled BSDF` / `Base Color`. Repeat the UV projection from the same frame for each receiving mesh. With the material source active, use `Link Materials` (04:07). At 04:34–04:42, a plane receives the paint extending beyond the original silhouette. Lesson 21 starts a separate house example with the projection already in place. [UV choices](../18/README.md) · [Repair projected paint](../21/README.md) · [Method evidence and handoffs](../materials-projection-and-paint.md)

Render a fixed view of a modeled waterfront, use a color ID map and isolated renders to guide an overpaint in Photoshop, then project the painted layers onto Blender meshes. Add and trim a receiving plane where the painted silhouette extends beyond the model.

Original frame at 260.000 s.

The cover shows the painted waterfront in Blender with a gold face, cyan canopies, painted buildings and shore, and reflected color on the water. The closing detail shows Plane.027 trimmed around the rocky foreground paint and its narrow upright feature.

## You will need

The waterfront demonstration shows Blender 3.6.0. The node and material setting labels below follow the recorded interface. Check the corresponding controls and confirm transparency in the Blender version you use.

Starting scene: Start with an editable, modeled and lit Blender scene, overlapping foreground and background objects, and an established shot or camera move. Use Photoshop for the demonstrated selection workflow. To reproduce the original waterfront, you would need the private oasis_Clear.blend project, its referenced scene assets, and the matching paint images, including Middle.png and Foreground_2.png. To practice on your own scene, generate the combined render, isolated renders, and ID map as you follow the lesson. The opening vehicle shot is a title illustration from a separate project. No asset files are supplied or required to read this study note.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Camera.004 in the demonstration | Perspective, Focal Length 50.0000 mm, Shift X 0.000, Shift Y 0.000, Clip Start 0.200, Clip End 100000.000. The dedicated projection camera's identity is uncertain. Choose a pose and lens for your scene. |
| Combined base render in the demonstration | Render Result, Slot 1, view layer base, Frame:0. The sky area shows transparency. Choose the matching frame independently for each painted view. |
| Photoshop Magic Wand in the demonstration | Sample Size Point Sample, Tolerance 15, Anti-alias on, Contiguous on, Sample All Layers on. Test Tolerance, Contiguous, and Sample All Layers on your own ID map. |
| Photoshop canvas in the demonstration | 1920 × 804 px at 72 ppi. Keep your own renders, ID map, and paint layers registered to one another. |
| Color ID material | Emission → Material Output Surface, Strength 1.000 in the demonstration. Choose a palette that separates the regions you need to select. |
| Projection and inspection frames in the demonstration | Timeline frame 74, F_74, for the face and support-plane projection. Timeline frame 0, F_00, for the plane inspection and trim. Project from View operator options are unspecified. |
| Middle.png and Foreground_2.png image settings in the later graphs | Linear, Flat, Repeat, Single Image, sRGB, Straight. |
| Later projected material settings in Blender 3.6.0 | Emission Strength 1.000, Blend Mode Alpha Blend, Shadow Mode Opaque. Choose and test the equivalent controls for your scene and Blender version. |

## 1. Choose an overview for the overpaint (00:00–00:17)

1. Choose a camera angle that shows as many of the objects and surfaces you intend to paint as possible.
2. Plan the work in this order. Set the camera, render a fixed frame, overpaint that render, then project the paint from the matching view.
3. Identify overlapping objects that will need separate renders.

Original frame at 15.000 s.

The opening diagram places the fixed-frame render before overpainting and projection.

The overview gives the paint its original framing. Rendering the overlapping elements separately gives you access to surfaces the overview obscures.

Expected result: You have a proposed overview and can name the elements that need extra coverage.

Recommendation. If an important surface is hidden, flag it for a separate render or a second angle before painting.

## 2. Set a fixed projection view and check the moving camera (00:18–00:49)

1. Use the overview for the primary render. Establish a secondary camera angle where you need to paint a surface that the overview poorly exposes.
2. Keep the projection pose fixed. For a moving shot, keep the animated camera's positions close to the projection pose where the shot allows.
3. Choose the camera pose, lens, and reference frame for your scene. Recommendation. Preview the ends of the move to see which painted surfaces will need additional coverage.

Original frame at 42.000 s.

The animated Camera.001 is selected with its transform keyframes visible.

Camera.004 supplies an example of the demonstrated framing controls, and Camera.001 is visibly animated. The exact camera assigned exclusively to static projection is uncertain.

Expected result: The projection framing stays fixed, and you know where the animated view exposes surfaces outside that framing.

Recommendation. If the moving camera reveals a required surface, plan a matching render and overpaint from a secondary angle for that area.

## 3. Render the combined painting reference (00:50–00:58)

1. Render the whole scene from the chosen fixed camera and reference frame. To follow the base treatment shown, use a simple light material on the untextured scenery, keep the separate water treatment, and render the sky area transparent.
2. Save the combined image from the render window. Recommendation. Choose an export format that retains alpha if you intend to composite the sky separately.

Original frame at 55.000 s.

Render Result shows light scenery and reflective blue water beneath a transparent sky area.

This image provides the shared composition for the Photoshop layer stack. The recorded base render displays Frame:0. The face projection later uses its own documented reference at timeline frame 74.

Expected result: The render contains the whole composition, and the saved image retains sky transparency if needed.

Recommendation. Reopen the saved image and check the sky pixels for alpha before building the paint stack. The recording leaves the image export settings unspecified.

## 4. Isolate occluding collections and retain the lights (00:59–01:32)

1. Select occluding objects that need their own render, such as palms in front of the scene. Press M, choose New Collection from Move to Collection, and name the collection for the objects it contains.
2. Keep the required lights in a separate collection. Exclude other geometry collections from the render to isolate the target objects.
3. Recommendation. If you also need the surface behind the occluders, render a companion image with the occluders excluded and the background geometry restored. Keep the camera, timeline frame, and image dimensions consistent across images that will be stacked.

Original frame at 80.000 s.

Palm and boat elements remain visible with much of the surrounding scene excluded.

Separate renders let you paint an occluder independently and give you access to the modeled surface behind it.

Expected result: The target collection renders in isolation with the required lights still enabled. Any companion render aligns with the combined image.

Recommendation. If unwanted objects appear in the export, check the collection's render inclusion as well as its viewport visibility.

## 5. Use the example ID map to select an object in Photoshop (01:33–01:54)

1. Study how the flat colors in the example ID map correspond to object regions in the painted image. For your scene, create the ID image in step 6, then place it on an aligned Photoshop layer.
2. Make the ID colors available to sample and use the Magic Wand on a target color.
3. Keep the selection active while revealing the paint layer. Inspect the boundary, then use the selection to cut out the element or paint it independently.

Original frame at 105.000 s.

With ID MAP selected, the selection marquee follows the stem and base of the central terracotta post.

The ID map gives the Magic Wand a flat color region to sample. The resulting selection can be used on the registered artwork.

Expected result: The selection follows the intended part of the object. In the example it encloses the post beneath the bowl.

Recommendation. Test Tolerance and Contiguous if the selection spills into neighboring regions or misses wanted pixels. Review Sample All Layers if the tool is sampling visible paint layers.

## 6. Make a flat-color ID render with Emission materials (01:55–02:08)

1. Recommendation. Make the separate working copy described in step 7 before replacing materials used by the normal render.
2. In the Shader Editor, add Emission. Connect its Emission output to Material Output Surface, replacing the Principled BSDF link. The example uses Strength 1.000.
3. Choose a distinct Color for each object or group that needs an independent selection. Share a color where objects should be selected together. Recommendation. Make a shared material independent before changing its Color for just one object.
4. Render the color ID image at the same camera, frame, and image dimensions as the corresponding paint reference.

Original frame at 125.000 s.

Material.012 has Emission connected to Material Output Surface, while colored regions appear on the waterfront geometry.

The instructor mentions a unique material index as another way to make a mask. The demonstrated mask uses visible colors that can be sampled directly in Photoshop.

Expected result: Individual selection targets appear as distinguishable flat colors, and objects assigned the same ID share a color.

Recommendation. Inspect the saved ID image next to the base render. Adjust the palette if two neighboring targets are hard to distinguish, and check material sharing if a color change affects several objects.

## 7. Save the ID-map project and assemble the images for painting (02:09–02:22)

1. Use Save As to give the ID-material project a separate name. The demonstration reaches the filename oasis_Clear__idMap.blend in the open dialog. For your own run, start the copy before editing the ID materials, then save the finished ID scene there.
2. Bring the combined render, isolated renders, and color ID image into Photoshop as aligned layers. Keep the ID image accessible for selections while you work on the paint.

Original frame at 142.500 s.

Blender File View shows oasis_Clear__idMap.blend in the filename field with the Save As button visible.

The saved Blender project preserves the ID material setup. The exported ID image is the file used in the paint stack.

Expected result: The ID-material project has a separate filename, and the combined image, isolated elements, and ID colors register in Photoshop.

Recommendation. Toggle the Photoshop layers and compare a shared silhouette. If it moves, check the camera, timeline frame, image dimensions, and any crop offset.

## 8. Use the ID selections to guide the overpaint (02:22–02:45)

1. Use the Magic Wand on ID MAP to select a region, then paint the corresponding area over the aligned render.
2. Keep paint close to the modeled silhouettes where the meshes should receive it. Where the composition benefits from a shape that extends beyond the model, preserve the extension and identify where it will need an extra receiving surface.

Original frame at 150.000 s.

The Magic Wand selection encloses the blue region of a small pedestal in the ID map.

The selections establish object boundaries. The lesson also allows painted departures from those boundaries, which you can support later with geometry.

Expected result: The selection boundary follows the intended region, and deliberate extensions beyond the model are identifiable in the paint.

Recommendation. Toggle the underlying image layers to distinguish the selection marquee from painted pixels before correcting an edge.

## 9. Separate the finished paint into projection images (02:46–02:58)

1. Review the complete composition at the render framing, then split the overpaint into the images the receiving meshes will use.
2. Keep each image associated with the camera angle it was painted for. Recommendation. Preserve the original canvas registration on export, or record the crop offset if you export a cropped layer.

Original frame at 175.000 s.

The image viewer shows Back_v2.png as a separated dark blue painted fragment.

The full composition is the visual reference for the projected result. The separated images carry the parts that individual meshes or groups will receive. The exact angle for Back_v2.png, the full layer inventory, and the export settings are unspecified.

Expected result: You can match each projection image to its reference render and restore its placement on that render.

Recommendation. Overlay an exported layer on the reference render and compare known landmarks before using it in Blender.

## 10. Project the first receiver's UVs from the matching camera view (02:59–03:12)

1. Restore the camera and timeline frame used for the render underlying the paint. Enter camera view and select the first receiver, the main face mesh in the demonstration.
2. Enter Edit Mode and select the faces that should receive the paint. Select all faces if the entire mesh is a receiver.
3. With the pointer over the 3D Viewport, press U and choose Project from View. Use the exact menu entry shown. Project from View (Bounds) appears directly below it.

Original frame at 191.500 s.

Project from View is highlighted on the selected face mesh in Camera Perspective at timeline frame 74.

The operation creates UVs from the current view. Restoring the view used to make the paint reference lets the mesh sample the corresponding regions of the image. The recording leaves the projection operator settings unspecified.

Expected result: The receiver has projected UVs ready to sample the corresponding paint image.

Recommendation. If the texture appears shifted after material assignment, verify the active camera, timeline frame, selected faces, and Project from View entry. Test the projection settings against the original render framing.

## 11. Record the camera and frame for each painted view (03:13–03:39)

1. For an animated shot, choose the reference frame where the largest usable portion of the object is visible, ideally its full silhouette. Pair that frame with its render and overpaint.
2. Record the camera and timeline frame with the image. Restore the pair for any other receiver that uses the same artwork.

Original frame at 195.000 s.

The selected face is visible in Camera Perspective at timeline frame 74, F_74.

A recorded reference lets you project another receiver or redo a projection from the same framing after moving along the timeline.

Expected result: You can return reliably to the view used for each projected image. The demonstrated face reference is frame 74.

Recommendation. If you lose the reference position, compare framed landmarks against the original render before reprojecting.

## 12. Apply Middle.png to the projected face (03:40–03:51)

1. On the first receiver, add an Image Texture in the Shader Editor and load the paint image that matches its reference view. The demonstration uses Middle.png.
2. Connect Image Texture Color to Principled BSDF Base Color and Principled BSDF BSDF to Material Output Surface. The first readable graph leaves Alpha unlinked.
3. Inspect the painted landmarks in the matching camera view and identify separate meshes that still need their own projected UVs.

Original frame at 220.000 s.

Middle.png feeds Base Color on the projected face at timeline frame 74.

The painted nose, mouth, and cheek stripes provide visible landmarks for checking that the mesh samples the intended areas of the image.

Expected result: The main face displays aligned gold paint and blue cheek lines. At this point, separate eye pieces can still appear gray.

Recommendation. If the paint shifts across the main face, compare the camera and frame to the reference before changing the image material. If only a separate piece is gray, check whether that piece needs the projection and material steps that follow.

## 13. Project the additional receivers in the same framing (03:52–03:56)

1. Keep the matching camera view and timeline frame. Select an additional receiving mesh, enter Edit Mode, and select all faces that should receive the common paint.
2. Press U and use Project from View. Repeat on the other receivers that need this painted view, then return to Object Mode for material linking.

Original frame at 235.000 s.

A separate mesh over the viewer-left eye is selected in Edit Mode at frame 74.

Each receiving mesh needs UV coordinates that locate its own polygon positions within the shared image.

Expected result: The separate receivers have camera-projected UVs and are ready to sample their regions of the common paint material.

Recommendation. If a receiver samples the wrong area after linking, redo its UV projection with the relevant faces selected at the recorded view.

## 14. Link the paint material to the projected receivers (03:57–04:11)

1. In Object Mode, select the receivers first. Add the object carrying the intended material last so it is active.
2. Press Ctrl+L and choose Link Materials. Repeat with the appropriate source for each group of receivers that shares a projection image.
3. Inspect the newly textured objects from the matching camera view.

Original frame at 250.000 s.

The Link/Transfer Data menu shows Link Materials highlighted with several objects selected.

Linking shares the source material across the selected receivers. The UVs you made on each receiver determine where that mesh samples the paint. The menu frame shows a material named head.

Expected result: Each receiver displays the part of the artwork corresponding to its own projected position.

Recommendation. If a receiver gets the wrong material, confirm which object is active before repeating Link Materials. Check the receiver's UV projection if the correct material appears in the wrong place.

## 15. Review the shared projection and locate paint beyond the model (04:12–04:21)

1. Finish projecting and linking the receivers for this painted view. Compare the camera projection with the assembled overpaint.
2. Review the later Middle.png graph. Its Color feeds Base Color and Emission, its Alpha feeds Principled BSDF Alpha, and BSDF feeds Material Output Surface. Use these demonstrated connections where the paint layer calls for that shading and transparency.
3. Locate the foreground shape that extends beyond the modeled shoreline. Identify where it should meet the existing geometry and where an additional receiver needs to cover the paint.

Original frame at 255.000 s.

The selected waterfront geometry shows Project from View while the lesson introduces paint beyond the model.

Paint outside a receiver's silhouette has no geometry on which to appear. The broader projection view and the Foreground_2.png reference help locate the extension the plane must carry.

Expected result: You can identify the foreground paint extension and the shoreline edge where it needs to join the existing projection.

Recommendation. Compare the painted boundary with the modeled outline in the matching camera view. Confirm registration before adding geometry to support a genuine silhouette extension.

## 16. Place a receiving plane over the foreground extension (04:22–04:27)

1. Add a plane for the area where the paint extends beyond the shoreline. Place it in the projection camera view so the outline spans the protruding painted shape, including the tall narrow detail.
2. Choose the plane's depth, orientation, and size for your scene. Leave enough overlap with the existing geometry and enough spare area for trimming.

Original frame at 265.000 s.

Plane.027 spans the blue rocky foreground and the narrow upright detail at frame 74.

The rectangular plane gives the paint room to project across the full extension and to meet the original receiver.

Expected result: The rectangle covers the rocky extension and the upright feature, with spare area around them.

Recommendation. If the plane misses part of the paint, check its outline in the projection camera and adjust its size and placement before projecting.

## 17. Project Foreground_2.png onto the plane with transparency (04:28–04:35)

1. Restore the projection camera view. In Edit Mode select the plane faces and use the same Project from View procedure as for the other meshes. The example shows the plane in Edit Mode at frame 74.
2. Assign a material with the matching foreground image. For the demonstrated Material.007, load Foreground_2.png in an Image Texture. Connect Color to Principled BSDF Base Color and Emission, Alpha to Principled BSDF Alpha, and BSDF to Material Output Surface.
3. Set the material to display image transparency. Inspect the paint and the unused rectangle, then check the join to the original geometry. The demonstration switches to frame 0 for inspection.

Original frame at 270.000 s.

Plane.027 is in Edit Mode with Material.007 and the Foreground_2.png node connections visible.

The projected UVs align the foreground image to the plane. The image alpha lets the remaining scene show through unused portions of the rectangular receiver.

Expected result: The rocky paint and upright detail are visible, the empty rectangle is transparent, and the paint meets the modeled shoreline from the intended view.

Recommendation. If the full rectangle is visible, check that the image contains alpha, the Alpha sockets are connected, and the material settings use that transparency. If the paint is shifted, check the projection camera and frame.

## 18. Trim the excess plane and inspect the foreground join (04:36–04:45)

1. With Plane.027 in Edit Mode, press K to use Knife. Cut around the rocky artwork and the narrow upright shape, leaving sufficient overlap at the join to the original mesh.
2. Confirm the cut and remove the surplus faces. Inspect the retained outline in Object Mode.
3. Recommendation. Return to the original projection camera and check the join there, then inspect nearby frames if the shot moves.

Original frame at 285.390 s.

The trimmed Plane.027 in User Perspective (Local) follows the rocky outline and retains the narrow raised section.

The cut removes unused plane area while retaining the surface carrying the projected paint. The closing local view shows the reduced outline. Coverage across the camera move remains a check for your own scene.

Expected result: The plane follows the rocky painted outline more closely than the original rectangle, and the narrow upright paint detail survives the trim.

Recommendation. If the trim clips the paint or opens a gap at the seam, restore enough of the cut area and check again from the projection view.

## Finishing the lesson

Save the normal scene, the ID-map copy, and the projected scene with clear names, and keep the paint images available to the projected scene. Recommendation. Reopen the projected scene at the recorded camera and frame, check recognizable landmarks for registration, then inspect the transparent foreground join across the intended camera move. Source attribution. B471 English original, lesson 20.

Source: B471 English original, lesson 20 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
