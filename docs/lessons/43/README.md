# Lesson 43 · Troubleshoot a Blender scene before rendering

Recover missing image textures, clean unused project data and material slots, save a separate project version, and diagnose problems with mesh vertices, face normals, and Grease Pencil strokes.

**Source and handoff.** B471 English original `43.mp4`. At 01:45–02:03 the instructor saves a separate village project named `Village_road_compositing_2.blend`. [Lesson 44](../44/README.md) begins its render work in an assembled village shot. [Lesson 45](../45/README.md) uses the village in its compositor. Whether either lesson opened this particular saved copy remains unverified.

**Candidate method.** Repair missing external textures in a relocated scene. At 00:41–01:15, compare the magenta and restored meteor at scene frame 183, using **File → External Data → Find Missing Files** and the folder containing the originals. For an independent transfer, move a textured practice project and relink the images, then reopen the saved copy and check the same surfaces. The output here is a repaired editable scene. The lesson shows the viewport result and leaves 2D export settings unspecified.

Original frame at 165.440 s.

The closing source frame shows a front-facing User Orthographic view of the robotic-hand panel in Object Mode. The burgundy rectangular border and circular motif crossed by a diagonal stroke are clearly visible over the white and gray panel after the Grease Pencil edit.

## You will need

The reviewed footage shows Blender 3.6.4 at 00:40, 3.6.0 at 01:15, and 5.1.0 in the purge demonstration at 01:25. Check the menu layout and Grease Pencil controls in the version you use for practice.

Starting scene: The lesson starts with an existing textured meteor.blend project showing large magenta areas. It then uses the tractor landscape in Village_road.blend, the mesh BULKA.004 in Animation course3.blend, and a separate robotic-hand project with editable Grease Pencil linework over white panels. Reproducing the original demonstrations requires those editable projects and their external dependencies. For hands-on practice, prepare a saved textured project with accessible originals and a separate copy with broken image paths, a project with a disposable unused data-block, a mesh with a material slot that no face uses, and a writable destination for a versioned save. For the mesh checks, use editable geometry with known duplicate vertices and a paint-ready mesh with an image, usable UVs, and suspect face orientation. For the last exercise, use editable Grease Pencil strokes lying very close to a separate mesh surface.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Meteor scene comparison | Scene frame 183 in both the magenta and restored views. |
| Unused data review | Local Data-blocks, Linked Data-blocks, and Recursive Delete are checked in the demonstration. Both data lists show None. Choose the scope for your own file. |
| Versioned save | Village_road_compositing_2.blend is the demonstrated new filename. Choose a distinct filename for your own copy. |
| Merge by Distance | The demonstration reports 3,258 vertices removed. The distance field is unreadable. Test a distance appropriate to your mesh. |
| Normals command | Alt+N opens Normals. Recalculate Outside is listed with Shift+N. |
| Grease Pencil Move | The demonstration shows Global orientation with X −0.000961 m, Y −0.000005 m, and Z −0.000298 m. Choose the offset direction and distance for your surface. |
| Grease Pencil proportional influence | Proportional Editing is checked with Sphere falloff. Proportional Size reads 0.092 in the Move panel and 0.0923 m in the active transform header. Test the influence size on your asset. |

## 1. Recognize missing textures and pack resources before moving a project (00:23–00:40)

1. Open the textured project in a shaded viewport. Use the large magenta areas in the meteor scene as a clue that Blender cannot resolve its images.
2. For preventive practice, open a working copy whose original images are accessible. Open File > External Data, enable Automatically Pack Resources, and save the copy before moving it.
3. Reopen the relocated practice copy and check whether the textures still display. Continue to the relinking step if the image paths are already broken.

Original frame at 40.000 s.

File > External Data is open over the magenta meteor scene, with the empty Automatically Pack Resources checkbox visible.

Packing while the source images are accessible lets the saved .blend carry packable resources. The lesson frame shows the menu before activation.

Expected result: The relocated practice copy displays its image textures when reopened. The lesson frame confirms where to find the checkbox. Activation and a subsequent save are unverified in this segment.

If the copy is already magenta, locate the original images and restore their paths before testing packing.

## 2. Restore image textures by relinking the originals (00:41–01:15)

1. In the magenta project from Step 1, open File > External Data > Find Missing Files.
2. In Blender File View, navigate to the folder containing the original image files, click Find Missing Files, and allow time for the images to reload.
3. Compare the shaded scene at the same scene frame. For practice, save the repaired copy once the affected textures display.

Original frame at 75.000 s.

At scene frame 183, the sky, meteor, figure, and terrain are visible again in the shaded viewport.

The restoration is consistent with Blender resolving the original images again. The shader graph visible for Plane.008 is existing scene context. Transparent BSDF feeds the upper Shader input on Mix Shader, Emission feeds the lower Shader input, and Mix Shader feeds Surface on Material Output. A cropped upstream node feeds Color on Emission and Fac on Mix Shader. Its name and output labels are unreadable.

Expected result: The landscape artwork replaces the broad magenta areas at scene frame 183. The final search folder and a subsequent save remain unconfirmed in the reviewed frames.

If parts of the scene stay magenta, verify that the search folder contains the required original images and use File > External Data > Report Missing Files to identify unresolved paths.

## 3. Review unused data before purging it (01:16–01:32)

1. Open the separate tractor project, Village_road.blend, or a working copy with disposable unused data. Use File > Clean Up and choose the unused-data purge command available in your Blender version.
2. In the demonstrated Purge Unused Data from This File dialog, review Local Data-blocks, Linked Data-blocks, and Recursive Delete. Choose the scope appropriate to your file and inspect the lists.
3. If the lists contain data you intend to remove, confirm with Delete. For practice, check the report or inspect the data again after the purge.

Original frame at 85.000 s.

The Blender 5.1.0 purge dialog shows all three options checked and None under both data categories.

This is a file-level review of unused data-blocks. In the tractor example, the reviewed lists contain no eligible entries. The exact command label that opened the dialog is outside the captured menu state.

Expected result: The review identifies the chosen scope and any eligible data. A practice file with disposable data gives you a before-and-after check. The lesson frames establish the dialog state, while confirmation and a removal count remain unverified.

If both lists show None and you want to test removal, use a practice copy with a known disposable unused data-block.

## 4. Remove a material slot that the mesh does not use (01:33–01:45)

1. In the tractor project, select the mesh you want to clean. The demonstration begins with Cylinder.010, which has mat_7.003 and a second blank slot.
2. Open Material Properties, open the arrow menu beside the material slot list, and choose Remove Unused Slots.
3. Keep the same object active to compare the slot list before and after. For practice, also check the surface in the shaded viewport.

Original frame at 99.000 s.

Cylinder.010 has two visible slot rows, and the material slot menu shows Remove Unused Slots.

The material-slot command operates on the mesh object. The same-object comparison shows that the extra slot disappears and the assigned material remains.

Expected result: By 01:40 the slot list for Cylinder.010 shows only mat_7.003. A later tractor view displays the report Removed 1 slots with Sphere.005 active.

If a slot remains on your practice mesh, check whether any faces are assigned to it and confirm that the intended mesh is active.

## 5. Save a separately named project version (01:45–02:03)

1. From the active tractor project, use File > Save As and choose a writable destination. Enter a distinct .blend filename to preserve the previous version. The demonstration changes the filename field from Village_road_compositing.blend to Village_road_compositing_2.blend.
2. Click Save As, then confirm the new filename in the title bar and save notification.
3. If you need recent work after a crash, inspect File > Recover for Last Session or Auto Save.... The lesson also refers to backup settings discussed earlier in the course.

Original frame at 120.000 s.

The title bar and notification confirm Village_road_compositing_2.blend. The Recover submenu is open.

A distinct filename gives you a separate saved version. The recovery menu offers ways to look for recent work after an interruption. The backup preference values and an actual recovery are unverified in this segment.

Expected result: Blender displays the new filename after saving, and the separately named earlier version remains available for comparison.

For practice, verify that the earlier and later files each open. If the Save As browser shows an existing file with the entered name, choose a fresh filename before confirming.

## 6. Consolidate duplicate vertices with Merge by Distance (02:04–02:11)

1. Open the mesh example in Animation course3.blend or use a practice mesh with known coincident or nearly coincident vertices. On the affected mesh, enter Edit Mode, switch to vertex selection, and select all vertices.
2. Press M and choose the distance-based merge operation. The lesson identifies it as Merge by Distance.
3. Read Blender's removal report and inspect the mesh shape. For another asset, test a merge distance small enough to preserve intended gaps and separate details.

Original frame at 131.000 s.

BULKA.004 remains in Edit Mode after Merge by Distance, with the report showing 3,258 vertices removed.

The operation consolidates selected vertices within a distance threshold. The operator settings are collapsed in the result frame, so the demonstrated threshold and its units are unreadable. The meter values visible in the sidebar describe the selection median.

Expected result: Known duplicate vertices consolidate while the intended shape and gaps remain intact. Blender reports 3,258 removals on the lesson mesh. The count on a practice mesh depends on its geometry and the distance chosen.

If separate details join, undo the operation, reduce the distance, and inspect the gaps again before accepting the result.

## 7. Recalculate outward normals and retest texture painting (02:12–02:24)

1. Use BULKA.004 from the previous step, now shown in Texture Paint, or a paint-ready mesh with suspect face orientation. If painting on its exterior behaves unexpectedly, inspect the affected faces.
2. In Edit Mode, select the faces to correct. The lesson instructs selecting all polygons for this example. Press Alt+N to open Normals and choose Recalculate Outside. The menu lists Shift+N as the shortcut for that command.
3. For practice, check the exterior with the Face Orientation overlay, return to Texture Paint, and try a stroke on the affected area.

Original frame at 144.500 s.

The Edit Mode Normals menu lists Recalculate Outside with Shift+N. Flip is highlighted in the captured view.

The operation addresses suspect orientation on the intended exterior faces. A face-orientation check followed by a paint stroke helps determine whether orientation contributed to the symptom.

Expected result: On the practice mesh, the intended exterior faces point outward. If flipped normals caused the paint problem, the affected area should accept a test stroke. The lesson frames establish the menu command, with execution and paint retest unverified.

If the test stroke still fails after the orientation check, confirm that the intended paint image is active and that the affected faces have usable UVs.

## 8. Give Grease Pencil strokes a small clearance from the surface (02:25–02:45)

1. Open the separate robotic-hand scene, or use editable Grease Pencil strokes very close to a mesh. Inspect the linework from the intended view and then from an oblique angle to locate the sections that nearly coincide with the geometry.
2. Select the affected stroke points in Edit Mode. Use Move to shift them a small distance away from the local surface. The demonstration uses Global orientation with Proportional Editing and Sphere falloff.
3. For practice, choose the direction, move distance, and influence size for your asset. Check the clearance obliquely and return to the intended view to confirm that the strokes remain aligned with the panel.

Original frame at 160.000 s.

The Move panel shows the Global offsets, Sphere falloff, and proportional influence used for the Grease Pencil edit.

A small offset can reduce artifacts where the stroke and mesh surfaces lie very close together. The displayed translation is the edit applied in the demonstration. The final stroke-to-surface gap and the full point selection remain unmeasured.

Expected result: The affected strokes read clearly from the intended view and follow the panel design. The closing front-facing view shows the burgundy border and diagonal circular motif over the white and gray panel.

If the artifact persists, check the move direction obliquely. If the linework drifts from the panel design, reduce the move distance or the influence size and inspect it again from the intended view.

## Finishing the lesson

Check recovered textures at the same scene frame and save the repaired working copy. Before saving a cleanup pass, verify that the materials you use still display. After mesh edits, inspect the intended gaps and try a paint stroke on the affected area. Check Grease Pencil clearance from an oblique angle and alignment from the intended view. Save substantial edits under a distinct filename so the earlier version is available for comparison or recovery. Source attribution is B471 English original, lesson 43.

Source: B471 English original, lesson 43 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
