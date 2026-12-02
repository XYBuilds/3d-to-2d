# Lesson 22 · Retouch an existing paint image with Quick Edit

**Original and starting point.** B471 English `22.mp4` starts with a red-and-blue cube that already has UVs and an active, painted image. Choose the visible faces and viewing angle before capturing. In Blender Preferences, point the image editor field at the external editor executable. At 00:39 the `External` panel shows 2048 × 2048 px and the buttons `Quick Edit`, `Apply` and `Apply Camera Image`.

**Candidate method.** Use `Quick Edit` to send the view to Photoshop, paint, merge any added layers and save the exchange image. Return to Blender and use `Apply` while the captured view still matches. Compare the black strokes in Photoshop at 00:51 with the projected strokes at 01:04. The texture-paint cube in lesson 21 is a suitable starting state. The hand-painted landscape in lesson 23 takes a Blender-only route. [Prepare a paint image](../21/README.md) · [Landscape demonstration](../23/README.md) · [Method evidence and handoffs](../materials-projection-and-paint.md)

Capture a view of an existing textured mesh, paint over the capture in Photoshop, and project the saved marks back onto the active Blender texture. Repeat the process and compare how the viewport displays the edited colors.

Original frame at 80.060 s.

The final rotated viewport shows a mostly blue cube with a dark spiral near the upper front corner, larger dark loops across the top and two sides, and a small red patch near the upper-left edge. Image Texture Color feeds Material Output Surface directly, and View Transform reads Standard.

## You will need

The demonstration uses Blender 4.5.0 on Windows and Photoshop 2025.

Starting scene: Start with a UV-mapped cube or another textured mesh, a material that displays its existing paint image, and that image selected as the active Texture Paint target. The demonstration starts with an already painted red-and-blue Cube.001 and the image Untitled in Material.001. To match the opening pattern exactly, you would need the original .blend and its paint image. Their distribution remains unverified. Use your own prepared scene or a close substitute for hands-on practice. You also need an installed copy of Photoshop. The study note requires no additional files. Blender generates the capture PNGs during the exercise.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Image Editor | The Windows demonstration uses Photoshop.exe from Adobe Photoshop 2025. Browse to the executable for your installation. |
| External capture size | The demonstration changes both fields from 1024 px to 2048 px and opens a 2048 × 2048 px PNG. Choose the capture size to suit your asset. The underlying Blender texture dimensions are unspecified. |
| Active paint image | Untitled on Cube.001 in Material.001, Slot 1. For your scene, choose the image that should receive the projected marks. |
| Paint Hard brush | The first Blender paint view shows Mix, Radius 46 px, and Strength 1.000. The later blue paint view shows Mix, Radius 353 px, and Strength 1.000. Treat the radii as demonstration settings. |
| Color Management | The blue pass shows Display Device sRGB, View Transform Standard, Look None, Exposure 0.000, and Gamma 1.000. |

## 1. Set Photoshop as Blender’s external Image Editor (00:08–00:27)

1. Open Edit > Preferences > File Paths. Scroll down to Applications and locate Image Editor.
2. Use the folder button beside Image Editor to browse to Photoshop.exe for your own installation. Confirm the selection with Accept, save Blender’s preferences, and return to the 3D Viewport.

Original frame at 26.000 s.

The Image Editor field points to Photoshop.exe, and Blender displays Preferences saved.

Quick Edit uses this preference to open the viewport capture in the external editor. The executable path depends on where Photoshop is installed.

Expected result: The Image Editor field ends in Photoshop.exe and the preference is saved.

If Quick Edit does not launch Photoshop later, return to Image Editor and check that the field points to the executable inside your installation folder.

## 2. Check the active paint image and open External (00:28–00:36)

1. Select your prepared mesh and enter Texture Paint mode. Verify that the intended image is active. In the demonstration, Cube.001 uses Untitled, and a broad blue mark crosses the top toward the front edge.
2. In the 3D Viewport sidebar, scroll down the Tool tab to Options and expand External. The English caption calls the parent section Outputs. Use the visible Options label to locate it.

Original frame at 36.000 s.

Options > External exposes the capture-size fields and the Quick Edit, Apply, and Apply Camera Image buttons.

Apply transfers the edited view to the active paint image. In the starting material, Texture Coordinate UV feeds Mapping Vector, Mapping Vector feeds Image Texture Vector, Image Texture Color feeds Principled BSDF Base Color, and Principled BSDF BSDF feeds Material Output Surface. The Image Texture node displays Untitled.

Expected result: The intended paint image is active, and External shows its two size fields, Quick Edit, Apply, and Apply Camera Image.

If External is missing, verify that the 3D Viewport is in Texture Paint mode, then scroll farther down the Tool tab.

## 3. Capture the three-face view at 2048 × 2048 px (00:36–00:42)

1. Frame the surfaces you want to paint. To follow the demonstration, use a perspective view from above a corner so the top and two sides are visible.
2. Set both size fields in External to 2048 px for the demonstrated capture. In the narrow sidebar, the label is clipped to Screen Gr….
3. Click Quick Edit. Use the PNG that opens in Photoshop as your painting surface.

Original frame at 42.000 s.

Photoshop opens project_edit_Cube_001.png with the three visible cube faces on a transparent checkerboard and a 2048 × 2048 px document size.

The capture uses the current viewport angle, so choose the view based on the surfaces you want to edit. Its pixel dimensions describe the generated PNG. The dimensions of the underlying paint image are unspecified.

Expected result: Photoshop shows a 2048 × 2048 px PNG with the same visible faces and red-and-blue markings.

If the capture omits a face you need, reframe the mesh in Blender and run Quick Edit again. Check the new tab before painting.

## 4. Paint dark loops and save the matching capture PNG (00:42–00:57)

1. Zoom the capture for comfortable painting and brush dark freehand loops across the visible faces. Keep the canvas size and the cube’s alignment for projection.
2. If you add layers, follow the narration’s advice to merge them before saving the PNG. The exact merge command and shortcut are unspecified.
3. Save into the PNG associated with the Quick Edit pass you intend to apply and let the save finish. The lesson shows dense loops in the first tab and then shows a simpler composition saving in a separate numbered tab.

Original frame at 56.000 s.

The active document is project_edit_Cube_001001.png, with a simpler loop composition and a save in progress. The first capture remains open in a separate tab.

The edit needs to stay aligned to its capture so the marks land on the intended faces. The frames show two different PNG tabs. The intervening edits that produced the simpler composition are unspecified.

Expected result: The matching PNG contains the intended marks in their original viewport positions, and Photoshop finishes saving it.

If several captures are open, compare the active Photoshop tab with the capture you intend to apply. Save the marks in the matching PNG before switching to Blender.

## 5. Project the red-and-blue edit onto the Blender texture (00:58–01:00)

1. After saving in Photoshop, return to the mesh in Blender’s Texture Paint mode. Click Options > External > Apply.
2. Orbit the cube after applying to check how the painted loops follow the surface at the face edges. Compare the color appearance with the earlier view.

Original frame at 60.000 s.

A rotated view shows a large dark loop and smaller dark loops on the red-and-blue cube. The material still routes through Principled BSDF.

Apply projects the saved marks from the captured view onto the active Blender paint image. The rotated view shows the loops following the cube. The faces also look darker in this comparison, and the cause of that change is undetermined.

Expected result: The dark loops remain visible on the cube from a changed viewing angle.

If the intended marks are missing, check that the matching PNG finished saving and that the intended Blender image is still the active paint target before using Apply again.

## 6. Route the texture directly to Surface and prepare a blue test area (01:00–01:06)

1. In the Shader Editor, connect Color on the Image Texture node displaying Untitled directly to Surface on Material Output. Keep the UV route through Mapping in place. The observed graph keeps the separate Color connection to Base Color, with the Principled BSDF BSDF output disconnected.
2. For a second test like the demonstration, use the active paint image to prepare a mostly blue surface with a small red patch near the upper-left edge. The larger blue Paint Hard brush shows Radius 353 px and Strength 1.000. Choose a radius that suits your mesh.

Original frame at 66.000 s.

The cube is mostly blue, and Image Texture Color connects directly to Material Output Surface.

This setup lets you repeat the projection with the demonstrated direct texture connection. The frame shows the rewired material and the mostly blue surface together. The order of those two changes and the exact repaint strokes are unspecified.

Expected result: The direct Color-to-Surface connection is visible, and the cube presents a mostly blue area for the next set of dark marks.

If the cube displays a different image, verify that the Image Texture node and the active Texture Paint target refer to the intended paint image and that the Mapping connection still reaches Image Texture Vector.

## 7. Repeat Quick Edit for the spiral and check View Transform (01:06–01:14)

1. Run Quick Edit on the current three-face view. To reproduce the result, paint a dark spiral over the upper front corner in the new PNG, save it, and use Apply in Blender. Those intermediate actions are inferred from the fresh capture and the resulting spiral.
2. Open Color Management and check View Transform. The demonstrated field already reads Standard when it becomes visible. Check the spiral and surrounding blue on your own model using the same viewport angle and shading when you compare appearances.

Original frame at 74.000 s.

The projected spiral crosses the upper front corner in a brighter view. A checkerboard background, the direct texture connection, and Standard are visible.

A fresh capture reflects the changed blue surface. The spiral is visible in both a darker and a brighter Blender view while the direct connection and Standard are visible in both. The available frames leave the cause of the brightness change unresolved.

Expected result: The spiral crosses the upper front corner, and Color Management displays Standard under View Transform.

If the spiral lands in the wrong place, capture the intended angle again, keep the PNG aligned, and confirm that you saved the current capture before applying it.

## 8. Add broader loops and inspect the finished texture (01:14–01:20)

1. To reproduce the ending, capture another view with Quick Edit, draw broader loops over the visible faces, save the matching PNG, and apply it in Blender. The additional loops are visible in Blender. The last external painting and projection sequence is inferred.
2. Orbit the cube and inspect how the spiral and broader loops sit on the faces and cross edges. To preserve your work, save or pack the updated paint image and save the .blend.

Original frame at 80.000 s.

The rotated cube shows the original spiral and several broader dark loops across the mostly blue faces.

Viewing the cube from another angle lets you inspect how the projected marks sit on the surface. The final shot leaves the direct material connection and Standard visible alongside the painted result.

Expected result: The spiral and larger loops are visible together from the rotated view, the small red patch is still visible, and the graph shows Image Texture Color connected to Material Output Surface.

If a loop misses a face, choose a fresh view that exposes that surface and repeat the capture, edit, and projection for that area.

## Finishing the lesson

Inspect the edited texture from more than one angle and check where the marks cross face edges. Recommendation for a different asset. Repeat a small projection first and check the active paint image, edge coverage, and color appearance under your material and viewport settings. To keep the result, save or pack the updated paint image and save the .blend. Source attribution is B471 English original, lesson 22.

Source: B471 English original, lesson 22 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
