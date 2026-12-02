# Lesson 34 · Build a leaf-stamp brush for Grease Pencil

Create leaf and branch stamp brushes from Grease Pencil drawings. Prepare a transparent stroke image and a separate colored preview for each brush, test how the stamps overlap, and use them to paint a small tree.

**Candidate method · stamp foliage from a drawing.** In B471 English original `34.mp4`, start with a drawable Grease Pencil object, a camera and a closed, filled leaf silhouette. Frame it square (01:21–01:31), render a PNG mask with transparency (01:39–01:49), then recolor the drawing and render the brush preview separately (01:49–02:20). Duplicate a brush and assign the mask to a Grease Pencil stroke material. At 02:53–02:54, the `Dots Stroke` material has Line Type `Dots`, Style `Texture` and image `flower.png`. Blend changes from 0.000 to 1.000. The colored preview identifies the brush in the shelf. Compare the leaf and branch marks at 04:05–04:23. Reopening a newly authored brush in an independent project remains untested.

**Companions and handoff.** At 02:29 and 04:27 the Blender 5.0.1 title bar names `brushes4_3.blend`. Under the B471 companion directory, open `Chapter 5 Grease Pencil/2 Brush/brushes4_3.blend` for the brush board. The neighboring `brushes5_0_1.blend` is another library. Both contain `GP_BRUSH_01` and `GP_BRUSH_09` with textured dot strokes. Both also report missing linked images when opened locally, including `flower_7.png`. Inspect the selected material's image before relying on a preset. The Chapter 5 directory distinguishes these files from the [Chapter 3 painting brushes](../../course-inventory.md). The opening demonstration makes a new leaf drawing. It can be followed without the [lesson 33 tractor](../33/README.md).

Original frame at 265.000 s.

The 04:25 drawing shows a compact Grease Pencil tree with dark branching limbs, bright green leaf clusters, and darker foliage under parts of the canopy. Exposed limbs and white gaps keep the branch structure visible. This is the final painted example. The following scenes cover asset saving and a comparison of brush marks.

## You will need

Compatibility targets: Blender 4.1 / 5.1.2. The drawing, material, and stroke settings are shown primarily in Blender 3.6.0. Blender 5.0.1 inserts show a separate render export example and the brush asset commands. The two projects use different materials and images, so follow the controls for the version shown in each step. Blender 4.1 and 5.1.2 are untested, and reuse after reopening an edited asset was not demonstrated.

Begin with File > New > 2D Animation. Prepare a Grease Pencil object, a camera or front-facing drawing view, room for test marks and a draw brush you can duplicate, such as Ink Pen. The local Chapter 5 companions include the brush board. A matching copy of the leaf-drawing project `leaves.blend` remains unverified. Make your own leaf and branch silhouettes and colored previews in the early steps, or use equivalent images. The Blender 5.0.1 asset workflow needs a writable asset library. A pressure-sensitive tablet lets you compare light and firm strokes.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Square render size | The Output fields show 1080 × 1080 px at 100%, with Aspect X and Y both 1.000. The narration says 1024 square. Use either square size depending on which example you want to match. |
| Leaf drawing color and material | Color Attribute, Mode Stroke & Fill, Mix Factor 1.000. In Solid Stroke, clear Stroke and enable Fill. The working leaf frame shows a white Fill > Base Color. |
| Transparent export example | Film > Transparent enabled. The first save dialog shows PNG (.png), RGBA, Color Depth 8, and Compression 15%. |
| Leaf stamp material | Dots Stroke with Stroke enabled, Line Type Dots, Style Texture, flower.png, Blend 1.000, Alignment Path, and Rotation 0°. |
| Leaf brush Randomize example | Radius 0.212, Strength 0.000, UV 0.299, Hue 0.000, Saturation 0.000, Value 0.105, Jitter 0.686. Treat these as starting values to retest with your own silhouette. |
| Branch brush setup example | Brunches shows Radius 500 px and Strength 1.000. The setup shows Randomize and Radius pressure disabled. The later branch test shows Radius 305 px with Radius pressure enabled. |
| Brush asset destination in Blender 5.0.1 | User Library, catalog Brushes/Grease Pencil Draw/Draw. Choose a writable library and a brush name for your own copy. |

## 1. Identify the shapes behind the foliage brushes (00:00–00:42)

1. Look at the exposed limbs of the bare branch and the overlapping leaf shapes in the assembled foliage.
2. Use those two motifs as drawing references. Prepare one leaf shape and one branching silhouette for the separate brushes.

Original frame at 40.000 s.

The opening close-up shows green leaf clusters above dark limbs, with part of a bare branch to the left.

An individual leaf supplies the repeated canopy shape. A branching silhouette supplies the limbs and twigs beneath the foliage.

Expected result: You can identify a leaf motif and a branch motif to draw separately.

Recommendation. Follow the outer contour of a single leaf or branch. Use the assembled foliage as a reference for how the marks overlap.

## 2. Start a 2D Animation scene and configure Ink Pen (00:42–00:57)

1. Choose File > New > 2D Animation. In Draw Mode, use the Stroke object on the Lines layer with Ink Pen and the Solid Stroke material.
2. In the Color panel, switch from Material to Color Attribute. Set Mode to Stroke & Fill and Mix Factor to 1.000, then choose white in the drawing color picker.

Original frame at 55.000 s.

Color Attribute is active and the color popup shows Stroke & Fill. The swatch is still green at this point, while the subtitle calls for white.

A fresh project provides an editable Grease Pencil drawing and camera for making the brush images. The drawing color is applied to both parts of the material when Mode is set to Stroke & Fill.

Expected result: Ink Pen is ready to draw on Lines using Color Attribute, with white chosen before the leaf is drawn.

Recommendation. If the color controls differ, check that the Grease Pencil object is in Draw Mode and that Ink Pen is active.

## 3. Set a dark drawing background and a fill-only material (00:57–01:08)

1. Confirm that the Ink Pen drawing swatch is white. In World Properties, under Surface, set the Background Color to black so the white leaf will be easy to see.
2. In Material Properties, select Solid Stroke, clear Stroke, and enable Fill. Choose white for Fill > Base Color before drawing the silhouette.

Original frame at 65.000 s.

The canvas is black and Solid Stroke has Stroke disabled and Fill enabled. The open Fill color picker is still black at this moment.

The World color controls the background. The Grease Pencil fill controls the interior of each drawn shape. The working drawing in the next step shows the white fill setting.

Expected result: The canvas is dark and the active material can draw filled shapes with no visible outline.

Recommendation. If the leaf comes out dark, check the brush color and the material’s Fill > Base Color separately from the World color.

## 4. Draw the white leaf silhouette (01:08–01:21)

1. With Ink Pen in Draw Mode, draw tapered lobes that meet at a common center and extend a narrow stem from the leaf.
2. Recommendation. Choose the number and curvature of the lobes by eye. Let the fills meet or overlap at the center so the leaf reads as a single silhouette.

Original frame at 80.000 s.

A white multi-lobed leaf and a narrow rightward stem are visible on black. Fill > Base Color is white.

The silhouette is the source for the leaf stamp. The frame establishes its overall shape and the fill settings. The exact number of drawn strokes is unresolved.

Expected result: The leaf has a continuous outline, a readable stem, and no prominent stroke border.

Recommendation. Extend the filled shapes into the center if gaps break the silhouette. Check that Stroke is disabled if outlines appear.

## 5. Fit the leaf into a square camera frame (01:21–01:38)

1. In Output Properties > Format, set Resolution X and Y to the same value. Use 1080 px for both at 100% to match the screen, or 1024 px for both to follow the narrated size.
2. In Object Mode, select Stroke and adjust its placement in camera view until the lobes and stem fit inside the square. Choose the position and rotation by eye.
3. Render a composition test as directed in the lesson. Check the silhouette against the frame edges.

Original frame at 95.000 s.

The camera view shows the whole leaf inside the square after the positioning adjustment.

Leave a margin so the exported image does not crop a lobe or the stem. The demonstrated numeric transform is unavailable.

Expected result: The camera view contains the entire silhouette with space around its extremities.

Recommendation. If a tip touches an edge, move the drawing inward or adjust its scale before exporting.

## 6. Export the transparent leaf stroke image (01:38–01:51)

1. In Render Properties > Film, enable Transparent and render the leaf again.
2. From the Render Result, open Save As Image, choose PNG (.png) and RGBA, and save the image. The save example uses Color Depth 8 and Compression 15%. Use a name you can find later. The main material setup later uses flower.png.
3. Recommendation. Reopen the saved image and check the alpha around your leaf. The Blender 5.0.1 insert shows a black leaf with a different contour and new_brush in the filename field. Use your own white drawing for the main sequence.

Original frame at 107.000 s.

The Blender 5.0.1 save dialog shows PNG (.png), RGBA, and new_brush over a black silhouette with a transparent surround.

The transparent pixels keep the rectangular image bounds from appearing around the stamp. The save dialog demonstrates the settings and filename entry. The click that writes the file is unconfirmed.

Expected result: Your saved RGBA image contains the complete leaf with transparent pixels around it.

Recommendation. If the render shows the Grease Pencil warning about Combined and Depth, check both passes and rerender. If the background appears opaque in the saved file, check Film > Transparent and RGBA.

## 7. Recolor the same leaf in Vertex Paint (01:51–02:11)

1. Return to the original Stroke drawing and enter Vertex Paint. Select Vertex Draw, choose a bright green visually, and keep Mode at Stroke & Fill.
2. Enable the point-selection mask identified as Only Points in the subtitle. With the pointer over the drawing, press A to select all editable points.
3. Choose Paint > Set Color Attribute to apply green to the selected drawing.

Original frame at 130.000 s.

The leaf is bright green with selected contours. Film > Transparent is still checked in this frame.

Recoloring the original drawing preserves its outline and framing for the preview. No numeric green value is shown.

Expected result: All the leaf lobes and the stem turn green while the outline and square framing stay the same.

Recommendation. If a region stays white, check that its points are selected and that Mode includes Fill before running Set Color Attribute again.

## 8. Render and save the green leaf preview on white (02:11–02:29)

1. Clear Film > Transparent as directed in the narration. In World Properties > Surface, change the Background Color to white.
2. If you are using the demonstrated compositor, connect Render Layers Image to Composite Image and leave Use Alpha enabled on Composite. The Render Layers Alpha output is unconnected in this view.
3. Render the green leaf. In Save As Image, save it as a separate preview such as flower_2.png. The example shows PNG, RGBA, Color Depth 8, Compression 15%, and Copy enabled. Keep the transparent flower.png alongside it for the stroke material.

Original frame at 145.000 s.

Save As Image is open over the green-on-white render. The folder contains flower.png and the filename entry reads flower_2.png.

The transparent image supplies the stamp shape. The green-on-white image makes the brush easy to identify in the selector. The leaf preview render and its save dialog are visible in this part of the lesson. A later branch export dialog lists flower_2.png.

Expected result: You have two identifiable files, one with transparency for the material and one displaying a green leaf on solid white for the preview.

Recommendation. If the preview still renders on a checkerboard, check Film > Transparent and the World Background Color. Verify the white background in the new render before saving.

## 9. Duplicate Ink Pen as an editable brush asset (02:29–02:36)

1. In the Blender 5.0.1 Draw Mode brush shelf, select Ink Pen and use its right-click duplication command. The Brush Asset menu also offers Duplicate Asset….
2. In Save as Brush Asset, give the brush a distinct name and select a writable library and catalog. The demonstration uses User Library and Brushes/Grease Pencil Draw/Draw.

Original frame at 155.000 s.

The duplicate is active as new brush_1, and Blender reports saving new brush_1.asset.blend.

The duplicate provides an independent brush whose preview and material association can be edited. The 5.0.1 project shown here uses GP_BRUSH_09. The next material example returns to the 3.6.0 project.

Expected result: The named duplicate appears in the shelf and Blender confirms its initial save.

Recommendation. If the save destination is unavailable, choose a writable library before duplicating again.

## 10. Turn the transparent leaf image into a textured dot stroke (02:36–02:55)

1. In the Blender 3.6.0 material example, select Dots Stroke in Material Properties. Under Surface, enable Stroke, set Line Type to Dots and Style to Texture, and leave Fill disabled.
2. Use Open in the Stroke image row to load the transparent flower.png or your equivalent mask. Set Blend to 1.000. Match the displayed Alignment Path and Rotation 0° for the first test.
3. Enter Draw Mode with the textured material active.

Original frame at 175.000 s.

The material lists flower.png with Blend 1.000. Draw Mode is highlighted in the mode pie.

Dots place repeated copies of the texture along the drawn mark. The loaded image determines the shape and transparent surround of each copy.

Expected result: The Stroke image field names your leaf mask and the textured material is ready for the first dab.

Recommendation. If the material still draws a plain dot, check Line Type, Style, the active material slot, and Blend after loading the image.

## 11. Test the leaf stamp in a contrasting color (02:55–03:07)

1. With Dots Stroke active in Draw Mode, choose a contrasting drawing color and make a short dab beside the green reference. The example uses an orange swatch, Radius 500 px, and Strength 1.000.
2. Recommendation. Choose a radius that lets you see the lobe tips and stem at your own canvas scale.

Original frame at 185.000 s.

An orange leaf-like test mark appears beside the larger green reference leaf.

The contrasting color makes it easy to compare the texture outline with the source drawing. The frame does not establish how many stamps overlap in the test mark.

Expected result: The mark follows the leaf motif, and the canvas shows through around its edges.

Recommendation. If you see a rectangular image edge, test a single isolated dab and check the PNG alpha and active material settings.

## 12. Assign a recognizable preview to the leaf brush asset (03:07–03:17)

1. In Blender 5.0.1, select the duplicate and open the arrow menu next to the preview in Brush Asset. Choose Edit Preview Image….
2. Select your colored leaf preview in the image chooser and click Load Preview Image. Check the thumbnail in both the Brush Asset panel and the brush shelf.

Original frame at 195.000 s.

The Blender 5.0.1 Brush Asset card and shelf show a yellow-green leaf on a black square.

The thumbnail identifies the brush in the shelf. The insert uses a different preview appearance from the green-on-white flower_2.png example, and its chosen image path is unconfirmed.

Expected result: The duplicate has a recognizable leaf thumbnail in the card and on its shelf tile.

Recommendation. If the tile still shows the old Ink Pen thumbnail, confirm you edited the duplicate and loaded the image through the preview chooser.

## 13. Vary leaf stamps with Stroke randomization (03:17–03:31)

1. In the 3.6.0 tool settings, open Stroke and enable Randomize. To reproduce the displayed trial, use Radius 0.212, Strength 0.000, UV 0.299, Hue 0.000, Saturation 0.000, Value 0.105, and Jitter 0.686 inside Randomize.
2. Draw an isolated dab and a short curved stroke to compare the silhouette with the overlapping stamps.
3. Recommendation. Retest Radius, UV, and Jitter when changing the leaf image. With a tablet, compare light and firm marks to choose the pressure controls that suit the texture.

Original frame at 205.000 s.

The Stroke popover shows the Randomize values beside a curled green trial stroke made of overlapping leaves.

The brush can vary repeated leaves across a stroke while retaining recognizable leaf tips. The 3.6.0 brush in this view reads Ink Pen and shows the green-on-white flower_2.png preview.

Expected result: Leaf tips remain recognizable at the edges of a stroke, and overlapping stamps build a varied foliage outline.

Recommendation. If the stroke loses its leaf shape, compare it with a single dab and reduce Radius variation, UV variation, or Jitter one control at a time.

## 14. Prepare a transparent branch image and a brown preview (03:31–03:46)

1. Draw a dark branch with tapered twigs using a fill-only Grease Pencil material. Fit it in the camera and export an RGBA image with a transparent surround, following the leaf mask workflow.
2. Use Vertex Paint to make a brown version of the same branch. Clear Film > Transparent, set the World background to white, and render the colored preview.
3. Recommendation. Save the preview under a different name from the transparent image. The demonstration uses Brunches_1.png in the visible filename field, which is red and matches an existing thumbnail. The final name for that preview save and its image dimensions are unresolved.

Original frame at 220.000 s.

Vertex Paint is active and the compositor shows the dark branch over a transparency checkerboard.

The transparent image preserves the spaces between the fine twigs in the stamp. The brown render gives the corresponding brush a recognizable preview.

Expected result: The transparent image preserves gaps between twigs. The colored preview shows the same branching form in brown on white.

Recommendation. Reopen the transparent image and inspect the twig gaps at full size. Give the brown preview a unique name if the filename field matches the mask.

## 15. Set up a branch brush with a consistent stamp size (03:46–03:57)

1. Duplicate a draw brush for the branch. Repeat the leaf workflow using the branch mask in a textured dot stroke and the colored branch image as the preview. The exact preset and stroke image field used in the demonstration are unconfirmed.
2. In Stroke, clear Randomize. In Brush Settings, turn off the stylus toggle next to Radius to disable pressure-based size. Use the displayed Radius 500 px and Strength 1.000 as a starting point, then choose a size that keeps your twigs readable.

Original frame at 233.000 s.

The Brunches setup shows Randomize unchecked in the Stroke popover and a gray Radius pressure button.

A consistent stamp size makes the full branch shape easier to judge in an isolated test. The example preview path is //Alpha_brunches_color2.png. The source spacing is unspecified in this view.

Expected result: An isolated branch dab keeps a readable outline and holds the chosen size as pen pressure changes.

Recommendation. If light dabs are smaller, check the Radius pressure toggle. If the branch shape varies between dabs, check Randomize and test in a clear area.

## 16. Compare isolated dabs with overlapping strokes (03:57–04:08)

1. Draw a few short green leaf marks in clear space. Switch to Brunches and test one small mark and one longer drag with a brown drawing color.
2. Recommendation. Adjust Radius to the scale of your canvas and compare an isolated dab with the dense result of a drag before painting the tree.

Original frame at 245.000 s.

Green leaf marks sit beside a small brown branch test and a much denser stroke of overlapping branches.

Dabs reveal the shape of individual stamps. Dragging builds a denser pattern of overlapping silhouettes. The later branch test shows a smaller Radius and enabled pressure compared with the earlier setup.

Expected result: The leaf and branch shapes read clearly in sparse marks. The dense branch stroke shows how repeated twigs overlap.

Recommendation. If individual twigs disappear in a long stroke, use isolated stamps wherever the composition needs a readable limb.

## 17. Paint a small tree with branches and layered leaf clusters (04:08–04:25)

1. Use the branch brush to place a larger limb and smaller offshoots in a clear composition area. Leave space between limbs for the background to show through.
2. Switch to Leaves and place clusters around the branch ends. The demonstration shows Radius 140 px on GP_Layer and later 92 px on leaves, both at Strength 1.000. Choose the placement, green values, and sizes for your drawing.
3. Recommendation. Keep the branch and foliage work on separate layers so you can adjust overlaps and preserve open spaces between clusters.

Original frame at 260.000 s.

The tree’s dark branching structure shows through the gaps between green leaf clusters.

The branch placements provide a visible scaffold for the canopy. The later view shows darker foliage under the green clusters and a changed layer order. The frames do not isolate the effect of each edit.

Expected result: The drawing reads as one branching tree, with visible brown limbs, grouped foliage, and white gaps in the canopy.

Recommendation. If leaves hide the structure, reduce or move some foliage clusters so the main limbs remain visible between them.

## 18. Pin the brush material and save the asset edits (04:25–04:41)

1. For each brush you want to reuse, select its textured material in Brush Settings and enable the pushpin at the right end of the material row.
2. In the Blender 5.0.1 Brush Asset panel, open the arrow menu next to the preview and choose Save Changes to Asset.
3. Recommendation. Open a fresh project and make one dab with each saved brush to verify the thumbnail, pinned material, and image texture.

Original frame at 272.000 s.

The Blender 5.0.1 panel shows new brush_1 with unsaved edits and a blue pin next to GP_BRUSH_09.

The pin associates the brush with the intended material, and saving stores the edits in the asset library. The panel later loses its Unsaved label. A successful reopen in a separate project remains unverified.

Expected result: The correct material is pinned, the unsaved indicator clears after saving, and a test dab in a fresh project uses the intended stamp texture.

Recommendation. If a reopened brush uses a plain stroke, inspect the pinned material and the availability of its stroke image, then save the corrected asset and test again.

## 19. Read the closing samples as a brush comparison (04:41–04:46)

1. Compare the isolated marks with the longer strokes in the closing Grease Pencil samples. Look for how the stamp shape changes as marks overlap.
2. The lesson mentions ready-made brushes as another option. If you already have a compatible brush, compare its dab and dragged stroke with your custom brushes. The closing frame leaves its import procedure and file requirements unspecified.

Original frame at 286.040 s.

The final comparison workspace shows white Grease Pencil sample marks beside longer strokes.

The comparison provides a simple test for any brush shape. The ready-made brush segment supplies no visible import controls or completed import to reproduce.

Expected result: You can compare the isolated shape and the dragged texture of each brush using the same two marks.

Recommendation. If a dense swatch hides the stamp shape, place a separate dab next to it before making the comparison.

## Finishing the lesson

Keep the transparent leaf and branch images available to their stroke materials and retain the colored images for the brush thumbnails. Save the editable tree in your working project. For brushes you want to reuse, pin their materials and save the asset edits. Recommendation. Open a fresh project and make one dab with each saved brush to check the thumbnail, material, and texture together. Source credit goes to the B471 English original, lesson 34. A source URL was not supplied.

Source: B471 English original, lesson 34 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
