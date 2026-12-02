# Blender Add-ons for Image Planes and Mesh Modeling

B471 English original · `4.mp4` · 138.21 s · [Extraction receipt](run.json)

Learn how to find Blender add-ons, bring a flat image into a scene as a textured mesh, find extra mesh primitives, extend an open mesh with F2, and practice cutting a stepped shape with Bool Tool.

Original frame at 135.000 s.

The closing view shows a stepped tan Cube.002 with a lower ledge, a taller section, and two wireframe boxes. Cube, Cube.001, and Cube.002 remain in the Outliner. The separate image-plane exercise ends with the image-bearing House_concept mesh, and the F2 exercise ends with a new quad on Cube.003.

## You will need

The reviewed footage shows Blender 3.5.1 for the legacy workflow and Blender 4.5.0 Beta for the newer interface. The lesson dates the Extensions workflow and built-in Mesh Plane command to Blender 4.2. Blender 4.1 and 5.1.2 are untested for this study note. To practice, use the image import command available in your version and have Extra Mesh Objects, F2, and Bool Tool available for the corresponding exercises.

**Starting scene.** The lesson moves between separate examples. The earliest reviewed view shows Blender 3.5.1 with Preferences open over a light Object Mode viewport. Camera, Cube, Cube.001, Cube.002, and Light are listed in the Outliner, with the three cubes hidden in the viewport. The newer Preferences example uses a separate scene with Cube selected. For practice, start from a new General scene. Use a local image for the import, prepare a separate partly open mesh for F2, and create three solid cubes for the Boolean exercise. The original demonstration scenes and Photoshop artwork are unavailable. Reproducing the original artwork would require House_concept.psd or equivalent flat artwork. Working with the Photoshop layers individually would require separate layer images. The study note itself requires no input files.

No learner files supplied.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Newer image import menu | Add > Image > Mesh Plane, shown in Blender 4.5.0 Beta. |
| Legacy image import menu | Add > Image > Images as Planes, shown in Blender 3.5.1. |
| Legacy image material settings visible before import | Material Type = Principled, Blend Mode = Blend, Shadow Mode = Clip. |
| Legacy image import options visible before import | Relative Paths has a dimmed checkmark. Show Backface and Overwrite Material are checked. Force Reload, Animate Image Sequences, Setup Corner Pin, and Backface Culling are unchecked. |
| F2 action | F in Edit Mode with vertex selection active on the demonstrated open mesh. |
| Legacy Bool Tool popup | Shift + Ctrl + B. Auto Boolean > Difference is highlighted in both views of the popup. The exact command executed is uncertain. |
| Practice Boolean placement | Choose cube sizes and overlaps that leave a visible cut. Position the second cutter so the target retains both a ledge and a taller section. |

## 1. Find the add-on checkboxes in Preferences (00:00–00:32)

1. Open Edit > Preferences and select Add-ons.
2. Read the checkbox beside each entry to see whether the add-on is enabled. Enable the tool you need when you reach its exercise.

Original frame at 20.000 s.

Blender 3.5.1 Preferences with Add-ons selected. Import-Export: glTF 2.0 format is checked, and several entries below it are unchecked.

An add-on makes extra tools available in Blender. Preferences is where the lesson starts before showing where individual tools appear in the viewport.

**Check.** You can find the Add-ons category and distinguish checked entries from unchecked ones.

If the Preferences window is already open on another category, select Add-ons in its sidebar.

## 2. Find installed tools and see how to obtain extensions (00:33–01:00)

1. In the newer interface, open Preferences > Get Extensions. Look for the Installed section before getting a package.
2. For an online installation, choose Allow Online Access if prompted, search for the extension, and install it. For an offline installation with a package you already have, use Install from Disk.
3. Check Add-ons to see whether the installed tool is enabled, then look for its command in the viewport.

Original frame at 45.000 s.

Get Extensions with the Online Extensions prompt and the Continue Offline and Allow Online Access choices.

The newer interface separates finding and installing extensions from checking which add-ons are enabled. The lesson shows the access prompt and later the package list. The choice that dismissed the prompt and any installation activity are uncertain.

**Check.** You can locate the installed extensions, the online access choices, and the Add-ons category where you check whether a tool is enabled.

If the online list is unavailable, check whether Blender has online access. If you have the extension package locally, use Install from Disk.

## 3. Import a local image as a textured mesh plane (01:01–01:31)

1. Use an Object Mode viewport. In the newer route, open Add > Image > Mesh Plane. For the legacy route, enable Images as Planes in Preferences if needed, then open Add > Image > Images as Planes.
2. Choose a local image in Blender File View. The demo points to House_concept.psd and later shows a mesh named House_concept. Use your own image for practice.
3. Review the legacy browser settings in the parameter table and confirm the import. Recommended for an image with transparency: test its transparent areas on your own plane before relying on the displayed material settings.
4. Check the mesh in the Outliner and the image in the viewport.

Original frame at 85.000 s.

The legacy viewport shows the selected House_concept plane and the notification Added 1 Image Plane(s).

This command creates a mesh plane that displays the image on its surface. The lesson shows the newer menu, then uses the legacy browser for the completed example. The import panel records the settings visible before confirmation. The material node wiring and lower browser options are outside the visible area.

**Check.** One new mesh appears in the Outliner and displays the chosen artwork on its surface. The demonstration result is House_concept.

Recommended if the plane appears gray: switch to Material Preview or Rendered shading and frame the selected plane so you can inspect its surface.

## 4. Find the extra primitives in Add > Mesh (01:32–01:40)

1. Make Extra Mesh Objects available and check that its add-on is enabled in Preferences.
2. Return to an Object Mode viewport and open Add > Mesh. Browse the additional mesh entries. For optional practice, choose one in a separate example to see what it creates.

Original frame at 99.000 s.

The open Add > Mesh submenu shows Grid highlighted and extra entries including Rock Generator, Single Vert, Round Cube, Gears, and Pipe Joints.

Extra Mesh Objects adds starting shapes to the mesh menu. The demonstration browses the menu, and the F2 example begins with a separately prepared mesh.

**Check.** Add > Mesh shows extra entries such as Rock Generator, Single Vert, Round Cube, Gears, and Pipe Joints.

If you see only the standard primitives, check that the mesh add-on is available and enabled, then reopen the menu in Object Mode.

## 5. Add a quad from an open boundary with F2 (01:41–01:49)

1. In the legacy Add-ons panel, search for F2 and enable Mesh: F2. Prepare a partly open mesh with two boundary edges meeting at the corner you want to extend.
2. Enter Edit Mode, switch to vertex selection, and select that boundary corner. In Cube.003 the likely starting point is the upper junction beside the sloping top. The selection marker is indistinct in the frame.
3. Press F and inspect the face and its new outer corner.

Original frame at 106.000 s.

The F keystroke is visible as a new quad spans the open side of Cube.003. Its outer corner at the lower right is highlighted orange.

F2 extends the selected boundary toward a new outer corner. The demonstration starts with Cube.003 already shaped into a partly open, box-like mesh. Build your own open mesh for practice.

**Check.** A quad spans the intended opening and its new outer corner is visible in vertex selection mode.

If F produces an unexpected result, check that F2 is enabled and select a vertex where two suitable open boundary edges meet.

## 6. Make the first cut with an overlapping cube (01:50–02:06)

1. Prepare three solid cubes in Object Mode and enable Bool Tool. Designate one cube as the target. Move the first cutter with G so it overlaps one corner of the target, and leave the second cutter nearby for the next pass.
2. Recommended practice for an editable cut: select the first cutter, then Shift-select the target last to make it active. Open the Bool Tool popup with Shift + Ctrl + B where that shortcut is available. Choose Brush Boolean > Difference so you can adjust the cutter later.
3. Inspect the target from above and select the wireframe cutter to confirm it remains accessible.

Original frame at 126.000 s.

The tan target has its first cut, the first cutter is an orange wireframe box, and the blue cube is still solid.

The overlap determines the volume removed in the practice setup. The demonstration highlights Auto Boolean > Difference in the popup, then shows a cut and a retained box. The highlighted row alone leaves the executed command uncertain.

**Check.** The target has an inset where the first cutter overlaps it. In the recommended practice setup, the cutter remains selectable and the other cube is available for the second pass.

If the cut is hard to see, view the target from above, then check that the cutter intersects it and that the target is active when you invoke Difference.

## 7. Adjust the second cutter until the target has a step (02:07–02:18)

1. In the practice setup, select the second cutter and Shift-select the tan target last. Recommended for an editable second cut: choose Brush Boolean > Difference again.
2. Select the second cutter and move it with G so it overlaps a different part of the target. Use the visible ledge and remaining taller section to judge the placement.
3. Orbit to inspect the step and both cutter boxes. Recommended for your own file: open the Modifiers tab on the target and check that each Boolean refers to the intended cutter. Save a working copy if you want to keep the setup.

Original frame at 133.000 s.

During the G move on Cube.001, the target already shows a stepped cut and two box outlines. The displayed distances are readings from the move in progress.

The second cutter changes the shape of the remaining target volume. The lesson shows Auto Boolean > Difference highlighted again, then shows Cube.001 moving and a stepped result. The retained boxes and the cut visible during the move suggest an editable subtraction. The exact command, modifier settings, and confirmed transform endpoint are uncertain.

**Check.** From an oblique angle, the target has a lower ledge and a taller section. In the recommended practice setup, both cutters remain selectable and moving either one updates its cut.

If the second cut hides the ledge or removes too much of the target, move the second cutter back until both levels are visible.

## Finishing the lesson

Check that your image plane displays the chosen image, your F2 example has a quad across the intended opening, and your Boolean example shows a stepped cut when viewed at an angle. For the editable Boolean practice setup, move a cutter slightly and check that the cut follows it. If you want to keep the exercise, save a working copy with the target and both cutters, and keep the image accessible to Blender. Source: B471 English original, lesson 4.

Source: B471 English original, lesson 4 (local original)

## Source check and lesson connections

At 01:06 the older Add-ons list includes `Import-Export: Import Images as Planes`. At 01:12 the later example opens Add → Image → `Mesh Plane` and at 01:14 the image-import file browser is open. The learner supplies an image and chooses its size and material options. This is preparation for importing separately drawn layers.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
