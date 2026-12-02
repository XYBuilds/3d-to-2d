# Blender Menus, Preferences, and Workspaces

B471 English original · `2.mp4` · 217.36 s · [Extraction receipt](run.json)

Use Blender’s top bar to manage project files, recover work, reuse data from other projects, manage external textures, configure undo and autosave, and find the workspace for each stage of a project.

Original frame at 215.000 s.

At 03:35, the Rendering workspace displays the shaded cube as Render Result for frame 1. This is the last visible task result. The final sample returns to Scripting. The footage leaves the command that produced the still and any disk save unconfirmed.

## You will need

The footage shows Blender 3.5.1 and 4.0.2. The steps were not execution-tested in Blender 4.1 or 5.1.2. Menu entries, importer choices, and workspace layouts may differ by version.

**Starting scene.** Start with Blender’s built-in General scene in Layout. The opening frame shows Cube selected and Camera, Cube, and Light listed in the Outliner. The study note requires no supplied files. For hands-on file practice, prepare a disposable .blend, an existing autosave for recovery, a saved source .blend and a separate destination for Link and Append, an FBX or OBJ for import, a model to export, and a textured .blend with at least one accessible external image for packing. Matching the demonstration exactly requires the unavailable eyes.blend library and its textures, faraway.blend, and the character project with its assets visible behind Preferences. You can practice the commands with your own files and use the General scene for the preferences, workspace, and rendering exercises.

No learner files supplied.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Link source and mesh | eyes.blend > Mesh > GEO-head_stylized |
| Link option for the mesh route | Instance Object Data checked |
| Linked bust transform in the destination | Location 0 m on each axis, Rotation 0° on each axis, Scale 1.000 on each axis, XYZ Euler |
| Append source category | faraway.blend > Object. The confirmed source row is uncertain. |
| Resource packing result in eyes.blend | Packed 15 file(s). The count belongs to that demonstration file. |
| System > Memory & Limits | Undo Steps changes from 32 to 100. Undo Memory Limit reads 0 and Global Undo is checked. |
| Save & Load > Blend Files | Auto-Save checked, Timer (Minutes) 2, Save Versions 1, Recent Files 20, Save Prompt checked. |
| Displayed still | Render Result, Frame:1, Eevee |

## 1. Find File and start a General scene (00:00–00:12)

1. Open File at the upper left and locate New. Use File > New or Ctrl+N to open the template choices.
2. For practice, choose General to start with a fresh cube scene.

Original frame at 10.000 s.

The File menu is open over the selected cube and shows New with Ctrl+N.

File is the starting point for creating a project and for the file operations that follow. The footage shows the New entry with its submenu closed.

**Check.** In practice, the General template opens with Camera, Cube, and Light in the Outliner.

If you need the current project, save a working copy before opening a fresh scene.

## 2. Find a project with Open or Open Recent (00:13–00:18)

1. Choose File > Open... or press Ctrl+O. In Blender File View, browse to your practice .blend and choose Open.
2. Use File > Open Recent or Ctrl+Shift+O to find a project you have already opened.

Original frame at 15.000 s.

Blender File View shows a .blend filename field and the Open button.

Open browses the filesystem. Open Recent uses Blender’s recent-file history. The footage establishes both entry points and leaves the project opened, if any, uncertain.

**Check.** Open displays the file browser. In practice, the scene you recognize from your chosen file loads in Blender.

If the file is missing from Open Recent, browse to its saved location with Open....

## 3. Find a recovery snapshot in Auto Save (00:19–00:31)

1. Choose File > Recover > Auto Save.... Last Session is the other recovery entry shown in the submenu.
2. For practice, compare filenames and Date Modified values, choose the snapshot for your project, and click Recover Auto Save. Inspect the recovered scene before saving a copy.

Original frame at 25.000 s.

The recovery browser displays candidate autosave files and the Recover Auto Save button.

An autosave can supply an earlier scene state. The filename field in the footage identifies a candidate. Successful recovery is unconfirmed.

**Check.** In practice, the recovered scene contains the work captured by the chosen snapshot.

If the snapshot is for the wrong project or contains older work than expected, inspect another candidate before saving.

## 4. Save the current project or name a working copy (00:32–00:34)

1. Use File > Save or Ctrl+S to save the current project. Use File > Save As... or Ctrl+Shift+S to choose a folder and .blend filename.
2. For recovery practice, use Save As... with a distinct filename so you can keep the recovered snapshot and your original project available.

Original frame at 34.500 s.

Save and Save As... appear together in File while Append... is highlighted.

Save As... gives the working project a chosen location and name. The footage shows the menu entries. A completed save and its destination are unconfirmed.

**Check.** After a practice save, the chosen folder contains the .blend under the expected filename.

If you cannot find the saved project, reopen Save As... to inspect the folder and filename fields.

## 5. Link a mesh from a source .blend (00:35–01:04)

1. In a separate destination scene, choose File > Link.... Open the saved source .blend in Blender File View and enter Mesh.
2. Select GEO-head_stylized if you have eyes.blend, or select a recognizable mesh in your own source file. Check Instance Object Data for this mesh workflow and confirm with Link.
3. Find the resulting object in the Outliner. For practice, test moving or scaling it in the destination and edit the underlying mesh in the source file.

Original frame at 60.000 s.

The selected GEO-head_stylized bust is visible in the destination with its Object Transform values.

Link retains a dependency on the source .blend. The checked Instance Object Data option and the resulting Outliner entry indicate that the mesh was instantiated as an object in the destination. The sample shows that object before any verified transform change.

**Check.** The linked mesh is visible in the destination. The demonstrated bust has zero location and rotation and unit scale. Check placement separately when using your own asset.

If the object is missing, confirm that you entered Mesh in the source file, selected the intended datablock, and enabled Instance Object Data.

## 6. Append an object into the destination scene (01:05–01:16)

1. In the destination scene, choose File > Append.... Browse inside the source .blend and open Object.
2. Select the object you want and choose Append. Check the new object in the Outliner and 3D Viewport. In practice, use the corresponding datablock category if you need image or animation data.

Original frame at 75.000 s.

After the Append example, a broad platform is outlined, a small raised block is visible, and Cube.001 appears in the Outliner.

Append brings a copy of the chosen datablock into the destination. The lesson browses faraway.blend, then shows a changed viewport. The confirmed source row and the origin of the raised block remain uncertain.

**Check.** An appended object is visible in the destination and can be inspected there.

If you cannot identify the new object, use a clearly named object in your own source file and check for that name in the destination Outliner.

## 7. Choose an importer for an external model (01:17–01:23)

1. Open File > Import and choose the entry matching your file, such as FBX (.fbx) or Wavefront (.obj).
2. For practice, choose your model in the file browser, confirm the import, and inspect the objects added to the scene.

Original frame at 80.000 s.

The Import submenu shows FBX (.fbx) highlighted and two Wavefront entries.

The file format determines which importer to use. The video shows the format menu. A source file, import settings, and resulting geometry remain unconfirmed.

**Check.** With a suitable practice file, the imported model appears in the scene and its objects are listed in the Outliner.

If the file does not appear in the browser, check its extension against the importer you opened.

## 8. Choose an export format for the receiving application (01:24–01:28)

1. Open File > Export. Choose a format your receiving application can read.
2. For practice, set the intended object scope and destination in the exporter, confirm, and verify that the output file was written.

Original frame at 85.000 s.

The Export submenu lists formats including Wavefront, FBX, and glTF 2.0.

Export produces a file for another application. The lesson shows available exporters. The chosen format, exporter settings, and written file remain unconfirmed.

**Check.** The practice destination contains a file in the chosen format with the intended model content.

If the file contains the wrong objects, check the exporter’s object scope and repeat the export.

## 9. Pack external textures into a working project (01:29–01:48)

1. Open a textured working .blend whose image paths Blender can resolve. In File > External Data, locate Pack Resources and Automatically Pack Resources.
2. For practice, use Pack Resources to pack the current resources. Enable Automatically Pack Resources if you want Blender to handle packing on later saves.
3. Save a working copy and reopen it where Blender cannot access the original image folder. Check that the expected textures still display.

Original frame at 100.000 s.

The textured character is visible in eyes.blend and Blender reports Packed 15 file(s).

Packing stores supported resources inside the .blend. The lesson shows the packing report in eyes.blend, then shows image files in its textures folder. The command that produced the report and portability after saving and reopening remain unconfirmed. The later checked Automatically Pack Resources box belongs to the cube scene.

**Check.** In practice, the saved copy displays the packed textures without access to their source folder. Your resource count depends on your project.

If textures disappear after reopening, restore access to the source images, pack them again, and save the working copy before retesting.

## 10. Choose a scope for cleaning unused data-blocks (01:48–02:03)

1. Open File > Clean Up. Compare the scopes for all unused data-blocks, linked data-blocks, and local data-blocks. Each scope has a recursive command.
2. For practice, use a disposable copy with a known unused data-block. Choose the relevant scope and inspect the data after running it.

Original frame at 120.000 s.

Recursive Unused Local Data-Blocks is highlighted in the Clean Up submenu.

The scope determines which unused data is eligible for removal. A recursive pass can also pick up data that becomes unused during cleanup. The footage shows the submenu and a highlight. Cleanup execution and its result remain unconfirmed.

**Check.** The submenu shows six commands. In practice, the unused data you prepared is removed when it falls within the chosen scope.

If the data remains, check whether it still has a user and whether it is linked or local.

## 11. Locate Undo, Redo, and Preferences (02:04–02:07)

1. Open Edit and locate Undo, Redo, Undo History, and Preferences.
2. For practice, make one reversible change to the cube. Press Ctrl+Z to undo, then Ctrl+Shift+Z to redo before making another edit.

Original frame at 125.000 s.

The Edit menu shows Undo highlighted and Redo dimmed.

Undo and Redo move between edit states. Undo History is available in the same menu, and Preferences opens the settings used next. The footage leaves the effect of an undo or redo unconfirmed.

**Check.** On your practice change, Undo restores the prior state and Redo restores the edit.

If Redo is dimmed, perform Undo after a reversible edit and check Redo again before making another edit.

## 12. Set the depth of undo history in Preferences (02:08–02:30)

1. Open Edit > Preferences > System. Expand Memory & Limits and find Undo Steps.
2. Enter 100 to match the demonstration, or choose a depth for your own workload. Confirm the value in the field.

Original frame at 150.000 s.

System > Memory & Limits shows Undo Steps at 100.

Undo Steps controls the depth of the undo history. The footage first shows the settings over the cube scene, then shows the edit in a character project. Preference persistence after restarting Blender remains unconfirmed.

**Check.** The Undo Steps field displays the value you entered. In the demonstration it reads 100, with Undo Memory Limit at 0 and Global Undo checked.

If the field returns to the previous value, enter the number again, confirm it, and read the field after it loses focus. For a project with heavy memory use, test the chosen depth on that project.

## 13. Read the autosave toggle and timer (02:31–02:47)

1. In Preferences, select Save & Load and expand Blend Files. Check Auto-Save and read Timer (Minutes).
2. Use the demonstrated interval of 2 minutes as a reference. If you choose a shorter interval, test it on your own project and check whether saving interrupts your work.

Original frame at 155.000 s.

Blend Files shows Auto-Save enabled with Timer (Minutes) set to 2.

Timer (Minutes) controls the autosave interval. Save Versions is a separate preference for versions retained when saving the .blend. Creation of a new autosave is unconfirmed in this segment.

**Check.** Auto-Save is checked and the timer shows your chosen interval. The footage shows 2 in both sampled views.

If you cannot find the interval, expand Blend Files and check that Auto-Save is enabled.

## 14. Find the commands to render and view output (02:48–02:58)

1. Open Render. Choose Render Image or press F12 for the current frame. Choose Render Animation or press Ctrl+F12 when you intend to render the animation.
2. Use View Render or F11 to open an existing still result. Use View Animation or Ctrl+F11 when rendered animation output is available.
3. For practice, render the General scene as a still so you can inspect the result in Rendering later.

Original frame at 175.000 s.

The Render menu shows the render and view commands with their shortcuts.

The render commands generate output. The view commands open available results. This segment shows the menu. The lesson shows a still later in the Rendering workspace.

**Check.** After a practice still render finishes, View Render opens its result.

If View Render has no result to display, run Render Image and wait for it to finish.

## 15. Find fullscreen and workspace navigation in Window (02:59–03:12)

1. Open Window and locate Toggle Window Fullscreen. Find Next Workspace and Previous Workspace in the same menu.
2. For practice, try the fullscreen control, observe the title bar, and use the same command to return to the previous window mode.

Original frame at 190.000 s.

Toggle Window Fullscreen is highlighted and its tooltip is visible.

Fullscreen changes the Blender window. Next Workspace and Previous Workspace switch the editor layout within it. The footage shows the fullscreen control while the title bar is still visible.

**Check.** In practice, the fullscreen command changes the window presentation and a second use restores it.

If you lose track of your workspace after using a navigation shortcut, read the active tab in the top bar.

## 16. Locate the manual, tutorials, and bug reporting (03:13–03:19)

1. Open Help and locate Manual, Tutorials, and Report a Bug.
2. Use a browser with network access if you want to follow an online resource. Close Help before exploring the workspace tabs.

Original frame at 194.000 s.

Help is open with Tutorials highlighted. Manual and Report a Bug are also visible.

Help provides entry points to Blender’s learning resources and reporting tools. The title bar is absent by this sample, which is consistent with a fullscreen switch after the Window segment.

**Check.** You can locate all three entries and return to Layout after closing the menu.

If a resource fails to load, check your browser and network connection.

## 17. Recognize the Modeling workspace and its edit mode (03:20–03:24)

1. Select Modeling in the top bar. Look for the large 3D Viewport and the Properties editor on the right.
2. Read the viewport’s mode selector before editing the cube. To reproduce the displayed state, select Cube and enter Edit Mode if needed.

Original frame at 200.000 s.

Modeling is active and the selected cube geometry is visible in Edit Mode.

A workspace arranges editors for a task. Here the viewport is ready for mesh editing, and modifier controls are visible in Properties.

**Check.** The Modeling tab is active, the viewport reads Edit Mode, and selected cube geometry is visible.

If you still see Object Mode, select Cube and use the viewport’s mode selector to enter Edit Mode.

## 18. Find the camera view and Dope Sheet in Animation (03:25–03:29)

1. Select Animation. Compare the camera-framed 3D Viewport on the left with the User Perspective viewport on the right.
2. Find the Dope Sheet below the two views and read the current frame.

Original frame at 205.000 s.

Animation shows a camera view, a User Perspective view, and the Dope Sheet below them.

The two views let you inspect the camera framing and work from a free perspective. The Dope Sheet is where you inspect animation timing. This sample shows the layout at frame 1.

**Check.** Both viewports show the cube and the Dope Sheet is visible below them.

If the left viewport shows a free perspective, switch that viewport to camera view and leave the right viewport in perspective.

## 19. Identify the Python editors in Scripting (03:30–03:34)

1. Select Scripting. Find the small 3D Viewport at upper left and the Python Console and Info editors below it.
2. Find the central Text Editor and locate New and Open in its header.

Original frame at 210.000 s.

Scripting places the viewport, console, and Info editor beside a blank Text Editor.

The Python Console provides an interactive prompt, Info shows recent operations, and the Text Editor is where you open or create script text. The sample shows the layout before a script is opened.

**Check.** The cube remains visible in the small viewport. The console shows a prompt and the central Text Editor is blank.

If you are looking at the console prompt while trying to open a script, use Open in the Text Editor’s header.

## 20. Inspect the still in Rendering and return to Scripting (03:35–03:37)

1. Select Rendering after a still result is available. Compare the Image Editor with the opening image: its selector reads Render Result and the cube is visible. Read the frame indicator.
2. Select Scripting again to return to the viewport and Python editor layout.

Original frame at 217.260 s.

The final sample shows the return to Scripting. The opening image shows the still displayed in Rendering immediately beforehand.

Rendering gives the still a large area in the Image Editor. Returning to Scripting changes the layout again. How the instructor triggered the render and whether the still was saved to disk remain unconfirmed.

**Check.** The displayed still shows the shaded cube at frame 1. After returning to Scripting, the cube viewport, Python Console, Info editor, and blank Text Editor are visible again.

If Render Result is empty during practice, run Render Image and recheck the Image Editor after the render finishes.

## Finishing the lesson

Use File for project copies and dependencies, Edit for undo and preferences, Render for creating or viewing output, and the workspace tabs for changing editor layouts. For practice, save your work to a separate .blend and reopen it to check the scene and any packed textures. If you need the still as a separate file, save it from the Image Editor. Source: B471 English original, lesson 2.

Source: B471 English original, lesson 2 (local original)

## Source check and lesson connections

At 02:21 System preferences show `Undo Steps` 100. At 02:35 Save & Load shows `Auto-Save` checked and `Timer (Minutes)` 2. They control different things. To work on the exercise rig in lesson 08, open the local practice file directly or append the `Ball_Rig` collection if you need a local editable copy.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
