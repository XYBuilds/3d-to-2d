# Blender Editors and Workspace Layouts

B471 English original · `5.mp4` · 179.65 s · [Extraction receipt](run.json)

Learn to change the editor in one Blender area, switch the entire workspace from the top bar, and customize a workspace by splitting and joining areas. Use the cube examples to see how the UV Editor, Shader Editor, Outliner, and Properties present different information about a scene.

Original frame at 179.550 s.

The 2D Animation workspace has one wide 3D Viewport above a slim Timeline. The Outliner and Properties remain stacked in the right column, and the lesson's Outliner lists five cubes.

## You will need

The lesson shows the Blender 3.5 interface. Blender 4.1 and 5.1.2 were not execution-tested for this tutorial. Follow the editor names and the intended area arrangement if menus or shader sockets appear in different places in your installation.

**Starting scene.** Start with Blender's General scene in the Layout workspace. The lesson opens with Cube selected and Camera, Cube, and Light in Collection. The 3D Viewport occupies the main area, the Outliner sits above Properties at right, and the Timeline is at the bottom. The lesson then shows an empty viewport, a textured cube, and a separate plain-cube scene. Reproducing the textured example exactly requires the original demonstration project or its mesh, UV layout, and source image. Those demonstration assets are unavailable. To practice on a substitute, use a UV-mapped mesh with an image material you can inspect. The General scene is sufficient for practicing editor changes and workspace layout.

No learner files supplied.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| UV translation during the demonstration | Dx: -0.1417, Dy: 0.0110, magnitude 0.1422. The transform is still active. Choose an offset for your own image and UV selection by checking the viewport. |
| Material.004 surface path | Image Texture Color → Principled BSDF Base Color. Principled BSDF BSDF → Material Output Surface. A second Color wire appears to lead toward Emission, but the endpoint and emission value cannot be confirmed. |
| Image Texture and Principled BSDF in Material.004 | Image Texture displays Linear, Flat, Repeat, Single Image, Color Space sRGB, and Alpha Straight. Principled BSDF displays GGX, Random Walk, Metallic 0.000, Specular 0.500, Roughness 0.500, and IOR 1.450. These are demonstration values. Evaluate the material settings on your own asset. |
| Render and World values shown during the editor tour | Render Engine Eevee, Sampling Render 64 and Viewport 16. The later World view shows a white Background with Strength 1.000. These values describe the displayed projects. |
| Output Properties values shown during the editor tour | 1920 × 1080 px at 100%, Aspect X 1.000 and Y 1.000, 24 fps, Start 1, End 250, Step 1, PNG, RGBA, File Extensions enabled, Compression 15%. Color Depth is partly obscured. Choose output settings only if you intend to render. |

## 1. Find the Editor Type selector in each area (00:00–00:24)

1. In Layout, click the Editor Type icon at the left end of the 3D Viewport header.
2. Locate the corresponding icons at the left ends of the Outliner and Properties headers.

Original frame at 20.000 s.

Arrows mark the editor selectors in the 3D Viewport, Outliner, and Properties.

The selector belongs to its own area. Use it when you want that area to show a different editor.

**Check.** The Editor Type menu opens just below the viewport header, with the workspace tabs still visible above it.

If you activate a tab such as Layout or Modeling, return to Layout and click the icon inside the viewport header.

## 2. Read the four groups in the Editor Type menu (00:25–00:55)

1. Find General, Animation, Scripting, and Data in the menu.
2. Locate the editors underlined in red on the lesson chart. Use the green underlines to locate the additional editors the instructor calls out.

Original frame at 50.000 s.

The enlarged menu groups the editors and marks the ones introduced in the course.

The chart gives you a reference for finding the editor you need. The lesson switches to an empty viewport for the next example.

**Check.** You can find 3D Viewport, UV Editor, and Shader Editor under General, and Outliner and Properties under Data.

The colored underlines are lesson annotations. In Blender's live menu, navigate by the group headings and editor names.

## 3. Open the 3D Viewport's Add menu (00:56–01:06)

1. With the pointer over the 3D Viewport in Object Mode, press Shift+A and open Mesh.
2. Locate Cube, then find Light and Camera in the parent Add menu. Pause at the menu to match the frame.

Original frame at 65.000 s.

The Add menu opens over the empty grid with Cube highlighted under Mesh.

This example shows where a new cube would come from. The next example starts with a cube that already has UVs and an image material. The frames leave its setup unconfirmed.

**Check.** The Add menu and the Mesh submenu are visible together over the viewport grid.

If a different menu appears, put the pointer back over the 3D Viewport and check that its header reads Object Mode before pressing Shift+A again.

## 4. Inspect a UV move on a textured cube (01:07–01:17)

1. In UV Editing, compare the orange UV selection over the image at left with the image placement on Cube in the viewport at right.
2. For practice with your own UV-mapped mesh and image material, enter Edit Mode, select the UVs to move, then press G over the UV Editor. Choose the displacement by watching the textured faces.

Original frame at 75.000 s.

The UV Editor shows the selected UVs during an active translation, while the viewport shows the textured cube.

Moving UVs changes which part of the image each face samples. The on-screen offset is an in-progress demonstration value. The final committed position, full selection, and unwrap method are uncertain.

**Check.** The image sits beneath the UV selection, and the viewport lets you see how the placement affects the target faces.

If you need to check coverage, move a smaller UV selection and watch the corresponding faces before confirming.

## 5. Trace the image through the Shader Editor (01:18–01:31)

1. Switch to Shading. With the textured mesh selected in Object Mode, compare the source image at lower left, the textured viewport above, and the Shader Editor below.
2. In Material.004, follow Image Texture Color to Principled BSDF Base Color, then Principled BSDF BSDF to Material Output Surface.
3. Follow the second wire from Image Texture Color toward the lower Principled BSDF sockets. Treat Emission as a possible endpoint until you can inspect the original graph. If you try emission on a substitute material, test its effect separately from Base Color.

Original frame at 85.000 s.

Material.004 shows the confirmed texture-to-surface path. The subtitle partly covers the endpoint of the lower wire.

The Base Color link supplies the surface color from the image. The BSDF link sends the shader to the material output. The lower wire's exact endpoint and the nearby emission value are uncertain.

**Check.** You can trace both confirmed links and locate the source image used by the textured preview.

If your graph has a different arrangement, follow each wire by its socket label. Choose roughness, specular response, and any emission by testing your own asset.

## 6. Match selected objects to their Outliner rows (01:32–01:43)

1. In the lesson's separate plain-cube example, inspect Collection under Scene Collection.
2. Match Cube and Cube.001 to the viewport objects. Find the highlighted row and identify the eye and camera icons on the right.

Original frame at 100.000 s.

Cube.001 is highlighted in the Outliner and its cube is outlined in the viewport.

Use the Outliner to find objects by name and see which collection contains them. You can practice matching a row to an object with the cube in your General scene.

**Check.** You can identify the selected cube in both the Outliner and the viewport and locate its visibility controls.

Expand Collection if its object rows are hidden.

## 7. Find render, world, output, and modifier controls (01:44–01:59)

1. Find Properties below the Outliner and locate the Render, World, and Output tabs.
2. Open World to inspect Surface, then Output to inspect the resolution, frame controls, and image format. Treat the table's values as examples from the displayed scene.
3. Select a mesh, open the Modifiers tab, and open Add Modifier. Find Physics alongside the other categories. Pause with the menu open to match the demonstrated state.

Original frame at 115.000 s.

Add Modifier is open for Cube.004 and shows the Modify, Generate, Deform, and Physics columns.

Properties groups scene settings and object settings into tabs. By this point the lesson shows five plain cubes and a Duplicate Objects label. Any selected mesh is sufficient to explore its modifier options.

**Check.** World displays the surface controls, Output displays the resolution and frame range, and Add Modifier opens a categorized menu for the selected mesh.

If mesh modifier options are unavailable, select a mesh in the Outliner and reopen the Modifiers tab. The displayed Color Depth is partly obscured, so choose it yourself if you render.

## 8. Locate Dope Sheet, Timeline, and Graph Editor (02:00–02:08)

1. Open the 3D Viewport's Editor Type menu and find Animation.
2. Locate Dope Sheet, Timeline, and Graph Editor. Use the names to identify the lower editors in the workspace exercise that follows.

Original frame at 125.000 s.

The yellow box groups Dope Sheet, Timeline, and Graph Editor on the lesson chart.

These are available editor types. The lesson highlights Graph Editor in the open menu and leaves the viewport visible behind it.

**Check.** You can identify all three rows in the Animation group.

If the shortcut shown on the chart behaves differently in your setup, identify the editor by name in the menu.

## 9. Use the top bar to reach 2D Animation (02:09–02:29)

1. Locate the workspace tabs across the top bar and click + to inspect Add Workspace.
2. For the layout exercise, select the 2D Animation tab. If it is absent, use Add Workspace to add the 2D Animation preset available in your installation, then select the new tab.
3. Identify the upper viewport, the Grease Pencil Dope Sheet immediately below it, the separate slim Timeline at the bottom, and the editors on the right.

Original frame at 135.000 s.

The top-bar + opens Add Workspace while Shading is active.

Each workspace has an arrangement of areas. The 2D Animation tab is visibly active at the start of the split in the next step. The exact preset-selection click is unconfirmed.

**Check.** For the next step, 2D Animation is active and the upper viewport shares a horizontal border with a wide Dope Sheet above the slim Timeline.

If the workspace picker shows other categories, return to the tab bar and check for an existing 2D Animation tab before adding one.

## 10. Split the upper viewport into two areas (02:30–02:35)

1. Right-click the shared border between the upper 3D Viewport and the Grease Pencil Dope Sheet to open Area Options.
2. Choose Vertical Split. Place the preview divider near the middle of the upper viewport and confirm when the divider lies entirely inside that viewport.

Original frame at 150.000 s.

Area Options is open on the shared border, with Vertical Split highlighted in the active 2D Animation workspace.

The split makes two independently configurable viewports across the upper region. A horizontal split is the control to use when you need stacked areas later in the exercise.

**Check.** Two viewports sit side by side, with a vertical divider that stops at the top of the wide Dope Sheet.

If the preview crosses the Dope Sheet, cancel and open Area Options again from the shared border. Place the split inside the upper viewport before confirming.

## 11. Turn the upper-right area into an Image Editor (02:35–02:40)

1. Open Editor Type in the upper-right viewport header and choose Image Editor from General.
2. Leave the Image Editor empty for this layout exercise. Use New or Open if you want to work with an image separately.

Original frame at 160.000 s.

The empty Image Editor sits beside the left 3D Viewport and above the wide Grease Pencil Dope Sheet.

The area created by the split now hosts the Image Editor. Its neighbor continues to show the scene.

**Check.** The upper-right header shows View, Image, New, and Open over an empty grid. The Dope Sheet and separate Timeline sit below both upper editors.

If the left viewport changes, restore it to 3D Viewport, then use the selector within the right-hand area.

## 12. Add a Compositor strip above the Dope Sheet (02:41–02:47)

1. To reproduce the visible layout, use Horizontal Split on the wide Dope Sheet and place the divider so the resulting upper area forms a strip across the main region.
2. Open Editor Type on the new strip and choose Compositor. Leave Use Nodes unchecked.

Original frame at 165.000 s.

A wide Compositor strip spans the main region beneath the two upper editors and above the Dope Sheet.

The before-and-after frames support this split and editor change as a way to reproduce the layout. The exact clicks and divider position are unconfirmed.

**Check.** The strip shows Use Nodes unchecked and Backdrop in its header. The Grease Pencil Dope Sheet and slim Timeline are still visible below it.

If the split preview crosses the slim Timeline or either upper editor, cancel and reposition the split inside the wide Dope Sheet.

## 13. Keep the Dope Sheet when joining the lower areas (02:48–02:52)

1. For a matching layout, open Area Options on the horizontal border between Compositor and Dope Sheet and select Join Areas.
2. Use the join preview to retain the Dope Sheet, then confirm.

Original frame at 172.000 s.

The Dope Sheet fills the lower region above the Timeline, while the viewport and Image Editor remain side by side.

The arrangement after the join is visible. The frame leaves the confirmation gesture and pointer direction uncertain.

**Check.** The Dope Sheet starts directly below the upper editors and extends to the slim Timeline. The Compositor strip is gone.

If the preview would retain the Compositor, adjust the join direction and check which editor will survive before confirming.

## 14. Restore one wide viewport above the Timeline (02:53–02:59)

1. Use Join Areas on the vertical divider between the 3D Viewport and Image Editor. Follow the narration's left-or-right direction choice and use the preview to retain the 3D Viewport.
2. Use Join Areas on the horizontal border between the now-wide viewport and the Dope Sheet. Retain the 3D Viewport and leave the slim Timeline below it.

Original frame at 177.000 s.

After the upper join, the 3D Viewport spans the main width. The Dope Sheet below is the area to join next.

The first join removes the upper divider so the viewport and Dope Sheet share a border across the main region. The second join gives the viewport that lower space. Use the previews to choose which area survives, since the exact gestures are unconfirmed.

**Check.** The 3D Viewport fills the main region down to the slim Timeline. The Outliner sits above Properties on the right, with the five plain cubes still listed in the lesson scene.

Check the upper join first if the viewport and Dope Sheet do not yet share a full-width border. During the second join, make sure the preview includes the Dope Sheet immediately below the viewport and leaves the separate Timeline outside the join.

## Finishing the lesson

Check that the active 2D Animation tab contains a wide 3D Viewport above the slim Timeline, with the Outliner and Properties on the right. If you want to keep the arrangement, save it in a working copy of your .blend file. The study note requires no additional files. Source: B471 English original, lesson 5.

Source: B471 English original, lesson 5 (local original)

## Source check and lesson connections

At 00:32 the editor selector groups `Dope Sheet`, `Timeline` and `Graph Editor` together under Animation. At 02:26 the arrow identifies the boundary between areas. Changing one area's editor leaves the other area available for the scene. This is a layout prerequisite for following the animation demonstrations in lesson 08.

[Chapter 1 goals, exercises and method candidates](../chapter-01.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
