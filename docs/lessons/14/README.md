# Lesson 14 · Import a model and reuse it from an asset library

Bring downloaded models into Blender, diagnose visibility and texture problems, and choose how to transfer or reuse assets. Practice OBJ and FBX exchange, Append from another .blend, and use the Asset Browser to place assets and build a reusable library.

**Source and task lookup.** In B471 English original `14.mp4`, pause at 00:38 to select `Wavefront (.obj)` or `FBX (.fbx)` under File → Import. At 01:50 the OBJ export dialog has `Selected Only` unchecked, so a selection alone does not limit the export. At 02:10 the Append browser exposes the source file’s data-block categories. To make a library asset, start at 03:06 and follow through to `Capture Screenshot Preview` at 04:02.

**Candidate methods.** Test a model exchange by reopening an exported object and checking its orientation, scale and textures. Test a reusable library entry by saving the marked object in the registered directory and finding it from a fresh file. The van, room, shader library and character examples are separate scenes. A handoff from lesson 13’s tractor scene is unverified. [Related production tasks](../modeling-and-layered-shots.md)

Original frame at 247.500 s.

The cover shows the captured Body thumbnail in Current File. It contains the character’s head and upper torso with visible rig controls. At the end of the lesson, Body is also visible among mixed assets in All Libraries while the rigged character remains open in the adjacent viewport.

## You will need

The lesson shows Blender 3.5.1 and 4.5.0 in separate scenes. Importer labels and Principled BSDF sockets may differ between versions. The lesson identifies Capture Screenshot Preview as a Blender 4.5-and-later feature and demonstrates it in 4.5.0. Use 4.5 or later for that exercise.

Starting scene: You can read this study note without any additional files. To practice, start with an uncluttered Blender destination scene, a local OBJ or FBX, and any companion material and image files. The original car.obj, van textures, and van source .blend are unavailable here. Use your own textured model and a separate .blend containing objects you can append. The room exercise uses Cube Diorama, a separately obtainable demo, or an equivalent scene with object and material assets. For the library exercises, use a writable directory and an editable .blend containing a reusable object. `Shaders_style.blend` (03:35) and `Human Base.blend` (04:02) are separate demonstration projects. The course inventory lists `Shaders_style_2.blend` for the later material gallery. Its equivalence to the file shown here remains unverified. Matching the character thumbnail requires the original rigged Body asset. Any local object asset is sufficient to practice the capture.



## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| OBJ import in the lesson | Scale 1.000, Clamp Bounding Box 0.000, Forward Axis -Z, Up Axis Y. Test the scale and orientation on your own model. |
| Van material in the source project | dif_optimised.jpeg drives Base Color and emit.jpg drives Emission. The later normal chain uses Normal Map in Tangent Space with Strength 1.000. Check the map types and color spaces for your own asset. |
| 3D Viewport clipping sequence | At 01:08, Clip Start 0.01 m and End 1000 m. At 01:15, Clip Start 0.01 m and End 10100 m. At 01:20, Clip Start 0.1 m and End 10100 m. The focal length reads 50 mm in all three frames. Choose clipping distances for your own scene. |
| OBJ export in the lesson | Scale 1.000, Forward Axis -Z, Up Axis Y, Path Mode Auto. Selected Only is unchecked. UV Coordinates, Normals, and Materials > Export are checked. Choose the selection scope and path mode for the handoff. |
| FBX import in the lesson | Scale 1.00, Vertex Colors sRGB, Image Search and Animation checked. Confirm the settings against the contents of your own FBX. |
| Custom Asset Library | The demonstrated entry is User Library with Import Method set to Append (Reuse Data). Choose your own display name and a writable folder. |
| Body preview crop | The illustrated crop is square and frames the head and upper torso. Choose the crop, angle, and overlay visibility for your asset. |

## 1. Choose a downloadable model and identify its format (00:00–00:31)

1. Choose a model from a marketplace or use a download you already have. The lesson introduces free and paid assets and identifies OBJ and FBX as common formats.
2. Recommended for practice, check the file extension and look for an accompanying .mtl file or image folder before moving the model. Keep companion files in the layout expected by the download.

Original frame at 30.000 s.

The ArtStation 3D models page is filtered to Blender while the caption names OBJ and FBX.

The model and download source are your choices. The file extension determines which importer to try. Companion files may contain material definitions or referenced images.

Expected result: You have a local model, know its extension, and can locate any material and image files supplied with it.

If the download contains several versions of the same model, start with the format you intend to test and keep the companion files for that version together.

## 2. Import the OBJ and identify the resulting mesh (00:32–00:48)

1. For a menu-based import, open File > Import, choose the entry that matches the extension, and browse to the model. The lesson’s Blender 3.5.1 menu lists Wavefront (.obj), Wavefront (.obj) (legacy), and FBX (.fbx).
2. For the demonstrated drag-and-drop route, drag car.obj from Windows File Explorer into the Blender 4.5.0 3D Viewport. Review the options and choose Import Wavefront OBJ.
3. Find the new object in the viewport and Outliner. Recommended for practice, inspect its scale and orientation before using the demonstration’s axis settings on another asset.

Original frame at 44.000 s.

The import popup for car.obj shows the scale, axes, and mesh-processing options before confirmation.

The menu and drag-and-drop examples are shown in separate Blender sessions. The drag-and-drop result is the selected gray van mesh Plane.018. The Shader Editor shows its material zuk.001 in the three-quarter view.

Expected result: The imported mesh exists in the destination scene and you can select it. If it looks gray, continue with the image and shading checks.

If the object arrives sideways or at an impractical size, check your source’s units and orientation and review the importer settings before trying again.

## 3. Find the texture files and trace the van material (00:49–01:02)

1. If your mesh looks gray, the recommended first checks are material-capable viewport shading, the asset’s texture folder, and the Image Texture nodes in the Shader Editor. Check that the nodes can load the expected files and that the mesh has usable UVs.
2. In the van’s source .blend, trace dif_optimised.jpeg Color to Principled BSDF Base Color and emit.jpg Color to Emission. Trace Principled BSDF BSDF to Material Output Surface.
3. Compare 01:00 and 01:01. The normal image’s Color output is unconnected in the first view and connected directly to Normal in the second. For your own tangent-space normal map, the recommended setup to test is Non-Color image data through a Normal Map node. The later source-project view shows that node in the chain.

Original frame at 61.000 s.

The teal van and material zuk are visible in the original source project. This intermediate graph shows the direct connection from the normal image to Normal.

The lesson cuts through a separate gray prop before showing the texture folder and the van’s source project. That project provides a reference for identifying the intended images. The normal image’s Color Space field is obscured, and the sampled graph leaves the use of internal_ground_ao_texture.jpeg unclear.

Expected result: You can locate the image files, identify the Base Color and Emission links, and explain how the normal connection changes between the sampled states. In the source project the van has teal bodywork, dark windows, and bright headlamps.

If the material still looks wrong, trace each image file to its intended socket and test one map at a time. Check the UVs if a loaded image appears stretched or misplaced.

## 4. Frame the model and adjust viewport clipping (01:03–01:21)

1. Select the model in the Outliner if needed. The lesson mentions the Numpad, and the exact demonstrated key is unclear. The recommended shortcut to try is Numpad Period for Frame Selected.
2. If surfaces disappear as you move the viewpoint, open the 3D Viewport sidebar and inspect View > Clip Start and End. Compare the close view with the two wider views and choose distances appropriate for your scene.

Original frame at 80.000 s.

A wider three-quarter view of the van appears beside Clip Start 0.1 m and End 10100 m.

The sampled views show changes in clipping settings and framing. They leave any change to object scale unverified.

Expected result: You can see the model at a useful viewing distance. In the last sample, the van’s front and side are visible and the viewport cuts off the bottom of its front wheel.

If framing reveals that the model is unexpectedly small or large, check its dimensions before changing object scale. Adjust clipping when surfaces disappear at the near or far viewing limit.

## 5. Check whether Blender can read the source format (01:22–01:29)

1. Compare the downloaded file’s extension with the entries under File > Import. The lesson highlights glTF 2.0 (.glb/.gltf) while discussing format support.
2. If your Blender version has no suitable importer, use an application that can read the source file to convert it to a supported format, then return to the import step. The lesson leaves the unsupported extension, converter, and conversion settings unspecified.

Original frame at 86.000 s.

The import menu is open with glTF 2.0 (.glb/.gltf) highlighted during the format-support discussion.

This branch applies when the source format has no suitable importer. The screenshot illustrates where to check the available formats.

Expected result: You can match the original or converted file to an importer and attempt the import.

Recommended for practice, confirm that the conversion preserves the data you need, then import the result into a clean scene and inspect it.

## 6. Inspect the imported geometry before reuse (01:30–01:41)

1. Recommended for practice, orbit your imported mesh and examine it from several angles and distances. Look for missing surfaces, distorted parts, and shading defects that affect your intended use.
2. Record any defects you need to investigate before export. The lesson illustrates inherited geometry problems with game footage and leaves Blender repair procedures unspecified.

Original frame at 95.000 s.

The lesson uses game footage to illustrate its warning that downloaded meshes can arrive with geometry problems.

This check follows either direct import or conversion. It helps you identify what needs investigation before committing the asset to a scene or handoff.

Expected result: You can identify any visible defects that would affect the intended use.

If a defect is hard to locate, isolate the mesh in the viewport and inspect the affected area more closely.

## 7. Select the intended objects and configure OBJ export (01:42–01:50)

1. In the scene you want to transfer, select the intended objects and open File > Export. The lesson highlights Wavefront (.obj) (legacy) and then shows an Export Wavefront OBJ browser. The exact menu click is unclear.
2. Choose the destination folder and filename. Review Selected Only, axes, Scale, Apply Modifiers, UV Coordinates, Normals, Materials > Export, and Path Mode. The demonstration leaves Selected Only unchecked. Enable it if your handoff should contain only the selected objects.
3. Recommended for practice, confirm with Export Wavefront OBJ, then locate the OBJ and any companion files for the receiving-application check.

Original frame at 110.000 s.

The OBJ export browser shows the proposed filename and options for selection scope, transform, geometry, and materials.

The lesson returns to the textured van source project. Its later graph shows normal_optimised.jpeg Color feeding Normal Map Color, and Normal Map Normal feeding Principled BSDF Normal. A grayscale image feeds Specular. The lesson records the proposed export settings and leaves file creation unverified.

Expected result: The browser shows your intended destination, scope, and exchange settings. After a practice export, you can locate the files sent to the recipient.

If your test export includes extra objects, review Selected Only and the active selection, then export to a new filename and inspect that copy.

## 8. Compare OBJ and FBX in a receiving scene (01:51–02:02)

1. Use the OBJ export to test mesh transfer, including any UV coordinates, normals, and companion material files you chose to export. Consider FBX if the handoff needs textures, rig bones, empties, or other scene elements.
2. For a separate FBX test, choose File > Import > FBX (.fbx), select your own FBX, and review the import settings. The demonstrated browser shows Image Search and Animation checked. The shown filename field is empty.
3. Recommended for practice, wait for shader compilation, then inspect the transferred mesh, images, and any required lights, empties, or rig data in the receiving scene.

Original frame at 115.000 s.

The Import FBX browser shows the demonstration’s options, including Image Search and Animation.

The lesson cuts from an OBJ export browser to an FBX import browser. The later pale van is consistent with an FBX import, with its shaders still compiling. The chosen FBX path, origin of the lights, and settled material appearance remain unverified.

Expected result: After your test import settles, the receiving scene contains the geometry and any other data needed for the handoff.

If needed data are missing, check whether the source file carries them and whether the chosen importer exposes corresponding options. Check external image paths separately.

## 9. Append the van objects from a source Blender file (02:03–02:22)

1. Open the destination Blender scene and choose File > Append. Navigate to a separate source .blend. The demonstration locates the van’s source in the free-zuk-3d-model/source folder.
2. Enter the .blend and open Object to see individual scene objects. For the demonstrated result, select Lamp.000 through Lamp.006, Plane.003, and Plane.018, then choose Append. This set is reconstructed from the source listing and the destination Outliner. For your own source, choose the objects you need.
3. Check the viewport and destination Outliner for the appended meshes and lights.

Original frame at 140.000 s.

The destination contains the textured van, visible light guides, and the nine selected objects listed in the Outliner.

The browser first shows the source file’s data-block categories, then lists the contents of Object. The sampled sequence establishes the objects added to the destination. The exact selection gesture and confirmation input fall between the sampled frames.

Expected result: The demonstration destination contains two mesh objects and seven light objects. In your practice file, the chosen objects appear in the Outliner and their visible geometry appears in the viewport.

If something is missing, reopen the source .blend through Append and check that you are in Object and selected the intended names. If the geometry arrives gray, check its image references.

## 10. Identify object and material assets in Cube Diorama (02:22–02:34)

1. In the separate Cube Diorama project, find the object thumbnails in the left Asset Browser and the material spheres in the lower Asset Browser. Both library selectors show Current File.
2. Compare the highlighted Desk asset with the outlined desk in the 3D Viewport. Identify the dresser, round table, and low round stool so you can orient yourself in the room.

Original frame at 150.000 s.

Cube Diorama shows object thumbnails on the left, the room in the viewport, and material spheres below.

The lesson uses this separate project to introduce drag-and-drop reuse. The visible Desk selection and Add Object panel suggest a recent placement. The order in which the room’s furniture was added is unclear.

Expected result: You can distinguish the object and material browsers and identify the viewport where you will place or apply assets.

If your layout differs, locate the Asset Browser and 3D Viewport. Choose Current File to find assets stored in the open project.

## 11. Locate the Cube Diorama asset bundle (02:35–02:48)

1. Follow the lesson’s Download > Demo Files route and look under Asset Bundles for Cube Diorama by Blender Studio.
2. Recommended for practice, extract the bundle to a working folder and open cube_diorama.blend. If you are using a substitute, open a scene where you can access both an object asset and a material asset.

Original frame at 160.000 s.

The recorded Demo Files page lists Cube Diorama under Asset Bundles between Human Base Meshes and Ellie Pose Library.

The recorded page identifies the public source for the room exercise. The download and extraction are outside the sampled sequence.

Expected result: You have located the bundle and opened the room project, or opened a substitute scene suitable for both placement exercises.

If you use a substitute, confirm that it has a clear placement area and an existing mesh surface for the material drop.

## 12. Place an object asset in the room (02:48–02:57)

1. Drag an object thumbnail from the left Asset Browser into the 3D Viewport. In the window example, choose Curtains and position its placement preview at the window.
2. Drop the asset and inspect its position against the room geometry. Choose the placement visually. Exact transform coordinates are unclear.

Original frame at 175.000 s.

The Curtains placement guide is at the window. The orange-outlined object on the floor is Bird Cage.001.

The placement guide indicates where the dragged object will go. The next room view shows white curtains flanking the window.

Expected result: In your scene, the new object appears where you dropped it. For the room example, check that the curtains sit at the window.

If positioning is awkward, adjust the viewport angle so you can see the target clearly and retry the placement.

## 13. Apply a material asset to a surface (02:58–03:03)

1. Drag a material sphere such as Wood 5 from the lower Asset Browser onto a mesh in the 3D Viewport. Choose the target surface for your exercise and release to apply the material.
2. Recommended for practice, inspect the target in material-capable viewport shading and check its material slots if the change is hard to see.

Original frame at 180.000 s.

The Wood 5 sphere is in transit over the furnished room. White curtains, a wood-finished left wall, a framed windmill picture, and an easel are visible.

The sphere is a drag preview. The final receiving mesh and material slot remain unclear. The left wall already has a wood finish in the sampled view.

Expected result: Your chosen mesh shows the dropped material and its material slots identify the new assignment.

If the wrong object changes, undo the drop, make the intended surface easier to see, and try again.

## 14. Register and select a custom Asset Library (03:03–03:32)

1. In the Asset Browser, open the library selector to see the available sources.
2. Go to Edit > Preferences > File Paths. Under Asset Libraries, use the plus button to add an entry. Choose a display name and set Path to a writable folder where you will save asset .blend files. The lesson recommends allowing disk space for the library to grow.
3. Return to the Asset Browser and select your registered library. The demonstrated entry is User Library.

Original frame at 195.000 s.

Preferences shows the User Library entry under File Paths > Asset Libraries, with its Path and Import Method.

This example uses Shaders_style.blend, a separate file with shader sample objects. The folder and display name are your choices. The demonstrated path has the readable ending 02_3D/Blender_library/, with an ambiguous character near the beginning.

Expected result: Your registered library is selectable in the Asset Browser. The demonstrated library contains thumbnails and shows Human and Unassigned in its catalog tree.

If the library is missing from the selector, check the registered folder path and reopen the selector.

## 15. Mark a reusable object and save it in the library (03:32–03:47)

1. In the source .blend, select an editable local object in the Outliner, right-click, and choose Mark as Asset. The demonstrated object is leaf.
2. Save the source .blend inside your registered library folder. Use Save As if you need a separate library copy.
3. Select the registered library in the Asset Browser and look for the object’s thumbnail.

Original frame at 220.000 s.

Mark as Asset is highlighted in the Outliner context menu, and a leaf tile is already visible in the Asset Browser.

The lesson shows where to find Mark as Asset. The leaf tile is visible before and after the menu closes. The save operation and any catalog assignment are unsampled.

Expected result: The asset mark persists when you reopen the saved source file, and you can find the object in the registered library.

If the tile is missing, check the saved file’s location and asset mark, then check the selected library and catalog filters.

## 16. Capture a screenshot preview for a local asset (03:48–04:11)

1. In Blender 4.5 or later, open the .blend that owns the asset. In the Asset Browser, choose Current File and select the local asset. The example uses Body in Human Base.blend.
2. With the pointer over the Asset Browser, press N to show the sidebar. Find Preview, open its arrow menu, and choose Capture Screenshot Preview.
3. Move the capture rectangle onto the character’s head and upper torso, then use Confirm. The crop is chosen visually. The exact confirmation input is unsampled.
4. Check the updated thumbnail. Recommended for practice, adjust the viewport angle and overlay visibility for your subject before recapturing if needed. Save the source .blend to retain the preview.

Original frame at 245.000 s.

The square capture rectangle frames Body’s head and upper torso, with the capture controls visible along the bottom.

Body begins with a generic preview. The capture produces a thumbnail of the pale character with rig-control lines visible. The lesson identifies the command as available from 4.5 onward.

Expected result: The Body tile, or your own asset’s tile, shows the intended viewport crop after the capture rectangle closes.

If the command is missing, check the Blender version, open the .blend that owns the asset, and select the local asset in Current File. If the subject is too small, tighten the viewport framing and recapture.

## 17. Find Body in the combined library view (04:12–04:15)

1. Switch the Asset Browser library selector from Current File to All Libraries and select All in the catalog tree.
2. Find Body among the mixed asset thumbnails and confirm that it retains the captured preview.

Original frame at 255.320 s.

All Libraries and the All catalog show Body among other assets, with the rigged character still visible beside the browser.

The final view demonstrates how to find the updated local asset thumbnail while browsing across libraries.

Expected result: Body is identifiable by its screenshot thumbnail in the combined view. For your practice asset, verify that its preview is recognizable among the other entries.

If you cannot find it in the combined view, return to Current File and confirm the asset and preview are present. Then clear any catalog filter that hides the asset.

## Finishing the lesson

Use exchange files to transfer a model between applications, Append to bring chosen data-blocks from another .blend into the current scene, and an Asset Library for assets you expect to reuse. Recommended for practice, save a working copy before testing a transfer. Reopen exported files in the receiving application and check the data your handoff needs. Save asset marks and previews in the source .blend, then verify that you can find the asset in the Asset Browser. Source: B471 English original, lesson 14.

Source: B471 English original, lesson 14 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
