# Lesson 36 · Turn a drawn leaf outline into a textured flower mesh

Turn a hand-drawn Grease Pencil silhouette into an editable petal, paint its surface and outline independently, and build a five-petal flower with drawn center details, animated accents, and pollen. Then place the flower in a curved grass setting and compare the composition with the finished preview.

**Candidate method · convert an editable contour into a petal.** In B471 English original `36.mp4`, start with a top-view Grease Pencil drawing of a closed leaf silhouette and enable `Grease Pencil to Curves` (00:24). In `GP to Curves`, use `Convert GP to Curve` (00:42–00:48), select the resulting curve, then convert it to a mesh (00:53–01:01). Keep the original drawing available for a stroke-only outline. Reduce perimeter points while preserving the silhouette and fill between opposing edges. At 01:45 the new crosswise edges are visible. Use one lattice to bend the mesh and its outline together (01:57–02:39). The textured version also needs UVs and a paintable image (02:47–03:18). An independent silhouette has yet to be tested.

**Companion and handoff.** The opening conversion insert uses an unsaved Blender 5.0.1 scene. At 01:12 the footage shows `GP_Mesh.blend`, the name visible again at 09:07 during painting on the flower. Inspect `Chapter 5 Grease Pencil/4 GP_TO_MESH/GP_Mesh.blend`. It contains a `leafs` mesh with `UVMap` and material `leafs.004`, and a separate `GPencil.046` drawing with a Noise modifier. Blender 5.2 also reports invalid Noise modifier drivers on several drawings. Animation and rendering in this version remain unverified. The exact initial conversion object and save revision remain unverified. [Lesson 37](../37/README.md) revisits the same named project as a longer demonstration. Compare the outline at `37.mp4` 01:10, textured petal at 05:00 and flowers in grass at 44:40. The lesson 35 walk cycle supplies no input to this conversion.

Original frame at 823.030 s.

The closing preview shows pink flowers with luminous centers and glossy petal droplets among dense blue-violet grass and dark upright stalks. The main flower's curved petals, stem, and leaves are visible, with companion blooms at different depths and small floating lights. The lesson shows how the flower and grass composition are assembled. The preview supplies a visual reference for the later effects whose construction is outside the demonstrated workflow.

## You will need

Compatibility targets: Blender 4.1 / 5.1.2. Most of the lesson uses Blender 3.6.0. A separate conversion example is shown in Blender 5.0.1. Blender 4.1 and 5.1.2 are untested. For either version, verify the conversion add-on, Grease Pencil brushes and modifiers, material transparency controls, and legacy particle systems before following the recorded UI paths and settings.

To practice the opening steps, start in a Blender scene with room to draw from above and a compatible conversion add-on. The worked example uses a lattice to bend the shape. For the finishing steps, prepare a surface material with paint and mask images, a separate outline material, Grease Pencil brushes, an emitter with an instance object, and grass assets. The recording refers to the earlier shader material `leafs`, the Toon Shader Guide material `lineart`, the Daniel Martinez Lara brushes, `Particle`, `Grass` and `grass_8`. The [course inventory](../../course-inventory.md) identifies the supplied finished scene. Availability of every original working asset and texture is unverified. When substituting your own, check UVs, opacity, stroke placement and scatter on the curved surface.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Initial Grease Pencil drawing | `Ink Pen`, `Black.001`, `Radius` 41 px, `Strength` 1.000, `Fill` enabled and `Stroke` disabled at 00:30. |
| Outline conversion and cleanup | `Decimate Ratio` 0.07 at 00:46. `Checker Deselect` shows `Selected` 1 and sampled `Deselected` values of 51, 68, and 69. Committed values for the repeated passes are uncertain. |
| Leaf deformation | Mesh `Lattice` modifier targets `Lattice` at `Strength` 1.00. The live bend reads 0.5114 m along global Z at 02:27. The committed displacement is unknown. |
| Surface and outline UVs | Surface `UVMap`. Use `line_art` for the outline to match the visible `UV Map` node reference. |
| Later `Solidify` outline | `Simple`, `Thickness` −0.0155 m, `Offset` −1.0000, `Fill` on, `Only Rim` off, `Flip` on, `Material Offset` 1, `Rim` 0 at 04:16. |
| Outline and surface coverage | Outline `alpha` feeds a `Constant` ramp, with the white stop at `Pos` 0.935 at 05:00. Surface `Light_mask.001` `Color` feeds `Mix Shader` `Fac`, with `Overlay` first and `Transparent BSDF` second. |
| Raised petal patch | `Subdivision`, `Catmull-Clark`, `Levels Viewport` 1, `Render` 2, `Optimal Display` on at 06:14. |
| Stroke animation and weight | `Noise` `Position` 0.50 on both drawings. The center has `Thickness` below `Noise`, with `Uniform Thickness` off and `Thickness Factor` 1.699 at 10:47. |
| Pollen emission snapshot | `Number` 400, `Seed` 0, `Frame Start` −50.000, `End` 300.000, `Lifetime` 20.800, `Lifetime Randomness` 0.000, `Render As` `Object` at 10:30. |
| Main grass system snapshot | `Grass_1` uses `ParticleSettings.001`, `Hair`, `Number` 1000, `Seed` 0, `Hair Length` 1.01 m, `Segments` 5, and `Render As` `Path` at 12:30. |

## 1. Prepare a blank Grease Pencil object for black fill (00:00–00:32)

1. In Preferences → Add-ons, enable `Grease Pencil to Curves`. Add a blank Grease Pencil object, switch to `Draw Mode`, and use `Top Orthographic`.
2. Choose `Ink Pen` and set up a black material with `Fill` enabled and `Stroke` disabled. Use the displayed brush values as demonstration references.

Original frame at 30.000 s.

The blank drawing is active from above, with `Black.001` and its fill controls visible.

The filled drawing gives you a silhouette to judge before its perimeter becomes editable geometry.

Expected result: A test mark shows a solid black filled area.

Recommendation: If the mark is invisible, check the active material and fill opacity with a short test stroke. The exact demonstration alpha is unreadable.

## 2. Draw an asymmetric leaf silhouette (00:33–00:45)

1. Draw one freehand outline from above with a broad curved body and a tapered end. Bring the endpoints close together so the filled shape reads as a continuous leaf.
2. Recommendation: Choose the tip direction and width for your drawing, and inspect the endpoints before conversion.

Original frame at 39.000 s.

A black leaf silhouette with a broad body and a taper toward the lower left.

This perimeter determines the petal outline. The lesson shows a second silhouette in its separate conversion example.

Expected result: The fill reads as a solid asymmetric leaf in top view.

Recommendation: Check for a seam after conversion. A filled preview alone leaves stroke closure uncertain.

## 3. Convert the drawing to a perimeter curve (00:45–00:54)

1. In `Object Mode`, open the viewport sidebar and choose `GP to Curves` → `Convert GP to Curve`.
2. Keep the source Grease Pencil object available for the later outline. Follow the panel's instruction to apply preparation modifiers before conversion if you choose to add any.

Original frame at 52.000 s.

The generated `GPencil_curve_Layer` appears as an outline in the separate conversion example.

The curve gives you a perimeter to turn into mesh edges while retaining the drawing for a later outline pass.

Expected result: A curve traces the filled shape and the source drawing can still be restored.

Recommendation: On a different drawing, check whether the curve retains the tip and major bends before choosing a more aggressive reduction.

## 4. Make the perimeter editable as a mesh (00:54–01:09)

1. Select the generated curve in `Object Mode`. Use Object → Convert → Mesh, then enter `Edit Mode` and work in vertex selection.
2. Recommendation: Inspect the perimeter and identify any open ends before reducing the vertex count.

Original frame at 60.000 s.

The `Object` menu shows `Convert` on the perimeter curve in the main project.

The conversion gives you vertices and edges you can dissolve and bridge with faces.

Expected result: The leaf outline retains its shape and exposes mesh vertices in `Edit Mode`.

Recommendation: If you still see curve control points, verify that the generated outline was selected when you converted it.

## 5. Reduce the perimeter while keeping the leaf shape (01:10–01:35)

1. Select all vertices in `Edit Mode` and run Select → `Checker Deselect`. Adjust the pattern so retained points describe the tip and the curves on both sides.
2. Press Ctrl+I to invert the selection, then use X → `Dissolve Vertices`. The narration describes two more rounds. Recommendation: Check the point spacing after each pass and repeat only as needed for your drawing.

Original frame at 92.000 s.

The reduced perimeter has readable vertex spacing and a small opening near one end.

Dissolving redundant points simplifies the outline while preserving the edges needed for filling. The visible operator fields give snapshots during adjustment.

Expected result: The silhouette is still recognizable and both sides have enough points for crosswise faces.

Recommendation: Undo a pass if the tip flattens or the sides lose points you need for filling. The repeated-pass narration leaves the field associated with 1 ambiguous.

## 6. Fill the leaf with crosswise faces (01:36–01:52)

1. In edge selection, select two opposing perimeter edges and press F to create a face. Work along the shape, making successive faces across the leaf.
2. Fill the remaining end regions. Recommendation: If the original drawing left a seam, connect the appropriate boundary ends and inspect the join in a shaded view.

Original frame at 105.000 s.

Crosswise edges span the perimeter while the upper end is still being filled.

The strip of faces supplies the petal interior and gives the surface crosswise geometry for the bend.

Expected result: The leaf interior is one connected surface with closed end regions.

Recommendation: Inspect the face count and joins at both ends if a patch looks detached. The exact end-face construction is unresolved.

## 7. Restore the original drawing as a black outline (01:53–02:02)

1. Make `GPencil.003` visible again. In `Black.001`, enable `Stroke` and disable `Fill`.
2. Inspect the mesh and outline together from an oblique angle.

Original frame at 120.000 s.

The polygonal leaf sits inside the Grease Pencil outline.

The mesh supplies the filled interior and the original drawing supplies a separate dark edge.

Expected result: The dark stroke follows the perimeter of the mesh.

Recommendation: If the drawing covers the interior, check the `Fill` control on `Black.001`. If the perimeter is missing, verify object visibility and `Stroke`.

## 8. Fit one lattice to the mesh and drawing (02:03–02:22)

1. Add or select a `Lattice` cage and fit it around the flat leaf and its outline. Recommendation: Choose the cage scale and subdivisions for your drawing and check the fit from two angles.
2. Add a `Lattice` modifier to the mesh and set `Object` to `Lattice`. Follow the narration and use the same cage in the Grease Pencil object's `Lattice` modifier.

Original frame at 139.000 s.

The leaf mesh's `Lattice` modifier points to the fitted cage.

A shared cage lets the separate surface and perimeter bend together.

Expected result: The leaf surface and stroke are inside the same cage and respond to edits of it.

Recommendation: If one object stays flat in a test bend, check its modifier target. The original Grease Pencil modifier panel and cage subdivisions are unconfirmed.

## 9. Arch the petal and add geometry where the bend needs it (02:23–02:44)

1. Edit the lattice control points and move an interior section along global Z. Check that the surface and stroke arch together.
2. Subdivide the mesh where broad faces need more geometry to follow the curve. Recommendation: Choose the amount by judging faceting and the alignment of the outline from an oblique angle.

Original frame at 150.000 s.

The surface and outline arch together inside the deformed lattice.

The cage gives the leaf a nonplanar profile before shading. The subdivision operation, cut count, and exact selection remain unresolved.

Expected result: The petal has a visible rise and the outline follows its deformed edge.

Recommendation: Inspect broad faces and the edge under an oblique view. Use the live transform as a reference for this scene and choose a displacement for your own leaf.

## 10. Assign `leafs` and unwrap the petal surface (02:44–03:07)

1. Assign the shader lecture material `leafs` to the bent mesh. If you have the original material, bring in its referenced images too. Recommendation: For a substitute, use a leaf material with an editable color image and a separate surface coverage mask.
2. Create a surface UV map named `UVMap` and unwrap the leaf faces. Choose the unwrap method and seams for your geometry.

Original frame at 183.000 s.

The bent mesh displays mottled shading and its mesh data lists `UVMap`.

The surface UVs give the color texture and later mask consistent placement on the leaf.

Expected result: The mottled surface reads across the bent leaf and the original contour is still visible.

Recommendation: If the image stretches or lands off the petal, inspect the UV island and confirm which UV coordinates the material reads. The original unwrap options are unresolved.

## 11. Paint branching details into the surface image (03:08–03:31)

1. Select the Image Texture whose name begins `Paint_texture.jpg` in the Shader Editor. In `Texture Paint`, confirm `Mode` is `Material` and the same image is active under `Texture Slots`.
2. Paint vein-like detail over the mottled texture. Recommendation: Choose brush size and vein placement for the leaf, and test a short stroke on the intended side first.

Original frame at 201.000 s.

The paint image is active in `Texture Slots` and `Brush_8` is visible in the header.

The visible shader uses `Texture Coordinate` `UV` into `Mapping` `Vector`, then sends `Mapping` `Vector` to both the tile and paint image `Vector` inputs. The paint image's downstream `Color` destination is outside the frame.

Expected result: The intended paint image changes and branching detail appears on the surface.

Confirm the paint target first. If the brush still has no effect, follow the lesson's conditional normals advice and use `Flip` or `Recalculate Outside` in `Edit Mode` as appropriate. The footage leaves the complete shortcut unconfirmed.

## 12. Set up a second outline using `Solidify` and `lineart` (03:32–04:02)

1. Keep the Grease Pencil contour available for comparison. Recommendation: Hide it while evaluating the Toon Shader Guide outline so you can see the generated shell clearly.
2. Use `lineart` as the second material after `leafs`. The demonstration gets it from the second slot of the striped `mat_12` sample.
3. Add `Solidify` in `Simple` mode. Start from the early thickness and offset, enable `Flip`, and set `Material Offset` to 1. Check the displayed stack before continuing.

Original frame at 227.000 s.

The early `Solidify` setup now appears above `Lattice` in the stack.

The flipped shell uses the outline material via the slot offset. The lesson shows `Lattice` above `Solidify` first, then `Solidify` above `Lattice`, so test how changing evaluation order affects the outline.

Expected result: The second material slot is available to the shell and you can inspect the modifier-generated edge independently.

Recommendation: If the shell shows the leaf surface material, verify the order of `leafs` and `lineart`, then check `Material Offset`.

## 13. Give `lineart` its own UV map and opacity path (04:03–04:13)

1. Add a second UV map beside `UVMap`. Name it `line_art` to match the visible `UV Map` reference in `lineart`.
2. Connect `UV Map` `UV` → Image Texture `Vector`, Image Texture `Alpha` → `Color Ramp` `Fac`, `Color Ramp` `Color` → `Principled BSDF` `Alpha`, and `Principled BSDF` `BSDF` → `Material Output` `Surface`.

Original frame at 246.000 s.

The outline graph shows the `line_art` reference and the image-alpha path to `Principled BSDF`.

The shell has its own UV coordinates and a paintable opacity input. The reference graph shows `line_art` in red while the leaf's second map is still being named in a later shot.

Expected result: The node resolves to the leaf's second UV map and the image alpha can control the outline.

Recommendation: If the map name remains red, check its spelling in mesh data and in the node. The completed rename is outside the sampled frame.

## 14. Extrude the base leaf and fit the outline shell (04:14–04:25)

1. In `Edit Mode`, extrude the whole leaf to give the base mesh depth. Follow the visible normal direction. Recommendation: Judge the depth from the side and treat the live distance as a reference.
2. Inspect the shell with the later `Solidify` settings. Make sure the perimeter reads from an oblique angle.

Original frame at 256.000 s.

The in-progress extrusion and expanded `Solidify` settings show how the outline follows the thickened leaf.

Base thickness gives the generated outline a rim to follow. The extrusion variant and committed distance remain unresolved. The later Outliner leaves the exact change to `Lattice` uncertain.

Expected result: A dark edge follows much of the perimeter without crossing the visible surface.

Recommendation: If the shell crosses the leaf, compare the base depth, normal direction, and signed `Thickness` from the side.

## 15. Adjust the outline UV and create a transparent paint image (04:26–04:47)

1. In the UV Editor, inspect the leaf island over `line_texture.png` and adjust its placement to see how the pattern affects the edge. The sampled translation is in progress.
2. In the outline Image Texture node, create an image named `alpha`, with `Generated Type` `Blank` and `Alpha` checked. Recommendation: Choose image dimensions for your asset and keep the node's `Alpha` connected to the ramp.

Original frame at 279.000 s.

The outline image is being created with `Alpha` checked and `Generated Type` set to `Blank`.

The transparent image replaces the existing patterned mask so the visible sections can be painted directly. The confirmed dimensions and final UV placement are unresolved.

Expected result: The blank mask is ready to accept opacity strokes and the earlier patterned contour disappears from the preview.

Recommendation: If the old pattern persists, check which image the outline node uses and whether the ramp receives its `Alpha` output.

## 16. Paint interrupted contour strokes into `alpha` (04:48–05:09)

1. In `Texture Paint`, select `lineart` and choose `alpha` in `Texture Slots`. Paint opacity along selected parts of the outline.
2. View the full leaf and adjust the `Constant` `Color Ramp` while judging where the line appears. Recommendation: Choose stroke lengths and gaps that emphasize the shape without boxing it in.

Original frame at 300.000 s.

The whole petal shows branching surface detail and a segmented dark-green contour.

The painted alpha and the ramp together determine where the shell becomes visible.

Expected result: The dark outline appears in selected stretches with visible gaps between them.

Recommendation: If the outline is solid everywhere or stays entirely invisible, test a short stroke and inspect the active image, alpha link, and ramp position.

## 17. Paint surface coverage separately with `Light_mask.001` (05:10–05:44)

1. Switch to `leafs` and choose `Light_mask.001` in `Texture Slots`. In the `Opacity` branch, the image's `Color` goes to `Mix Shader` `Fac`, with `Overlay` first and `Transparent BSDF` second.
2. Paint textured marks near the curved edge while viewing the result on the leaf. Compare the active paint slot with the image shown in the adjacent editor. Recommendation: Test a short black or white stroke on your material to confirm how it affects coverage before extending the pattern.
3. Inspect the surface and segmented outline from another angle in `Object Mode`. Continue refining the mask before duplicating the geometry.

Original frame at 334.000 s.

White stamped marks have accumulated in `Light_mask.001` while the brush is near the leaf edge.

This pass controls the colored surface separately from the painted outline. With the visible input order, lighter mask values are expected to favor the transparent branch.

Expected result: Local surface coverage changes while the `lineart` outline retains its own pattern.

Recommendation: If strokes change the contour, verify that `leafs` and `Light_mask.001` are active. The adjacent editor can still display `alpha` after the 3D paint target changes.

## 18. Duplicate and separate an upper patch of the petal (05:45–05:55)

1. In mesh `Edit Mode`, select several upper polygons and duplicate them. Use P to separate the duplicate so the original petal remains intact.
2. Recommendation: Choose a connected section that follows the upper curve and can be offset to add visible volume.

Original frame at 354.000 s.

The separated patch `GP_Layer.003` is active while `GP_Layer.002` remains listed.

The duplicated faces carry the petal's appearance into a new piece that can be raised and painted separately.

Expected result: The new object selects only the copied section and the full base leaf remains editable.

Recommendation: If the base has a hole, check that you duplicated the faces before separating. The original face count and exact submenu choice are unresolved.

## 19. Raise, smooth, and mask the separated patch (05:56–06:25)

1. Lift the separated patch above the base surface and assign a material variant such as the demonstrated `leafs.001`. Choose the lift from an oblique view so the patch follows the petal's curvature.
2. Paint textured black and white marks into the active mask. Compare the finer `Brush_6` pass with the broader `Brush_3` pass, then check the patch's `Subdivision` and the coverage around its edge.

Original frame at 374.000 s.

The raised section is visible from the side with its `Subdivision` settings open.

The elevated surface creates a second painted layer. The patch's visible mask is still named `Light_mask.001`, so the image's independence from the base is unresolved.

Expected result: The raised patch follows the base curve and its irregular openings reveal portions of the lower petal or background.

Recommendation: If editing the patch mask also changes the base, inspect image sharing and make a separate paint image when independent edits are needed. Choose the lift by visible separation because the final displacement is unresolved.

## 20. Build the five-petal bloom and establish its palette (06:26–06:58)

1. Set the petal origin at its base. Duplicate the layered petal around the join, varying the size, angle, and position while keeping the bases together. Recommendation: Transform each base and its raised layer together if they are separate objects in your scene.
2. Compare the assembly from above and at an angle. Use the later pink-and-purple view as a palette reference. Recommendation: Balance rose surfaces, lavender shadows, and deeper violet edges according to your material. The original color-change operation is unresolved.

Original frame at 405.000 s.

Five lobes converge at the center before the later saturated palette appears.

The curved leaf becomes the repeated petal. Varying the reach and rise of the copies gives each lobe a distinct silhouette.

Expected result: Five layered lobes radiate from a shared center that remains accessible for drawing.

Recommendation: If a raised layer drifts away from its base, check the pairing and pivot before duplicating again. The original origin command and copy-by-copy transforms are unresolved.

## 21. Place a blank Grease Pencil object at the flower center (06:59–07:19)

1. Place the 3D cursor at the petal join and add a blank Grease Pencil object. The demonstration shows the `Cursor` tool with `Surface Project` enabled and `Orientation` set to `View`.
2. Enter `Draw Mode`, enable the drawing canvas as described in the lesson, and choose a Daniel Martinez Lara brush or a textured equivalent. Use `View` as the drawing plane and check the placement control before drawing.

Original frame at 433.000 s.

The brush picker is open for the separate Grease Pencil object at the petal join.

The blank object keeps the flower-center strokes editable independently of the petal meshes.

Expected result: The petal join is in view and the new drawing has an active layer and available brush.

Recommendation: Make a short test mark and orbit to verify depth. Choose the cursor location for your flower. The exact brush import and canvas toggle are unresolved.

## 22. Draw and position curled stamens and pistils (07:20–07:37)

1. Draw a fan of textured strokes from the petal join. Vary their length and curl the longer tips back into hooks or loops.
2. Enter Grease Pencil `Edit Mode` and move selected strokes so their bases gather near the center. Recommendation: Test placement from two angles so tall tips remain separately readable.

Original frame at 452.000 s.

The curled center strokes are editable; orange shows the current selection.

The short and long strokes give the center depth and create individual shapes for the later motion and line-weight passes.

Expected result: The curls spread from a common base with their taller ends visible against the petals.

Recommendation: If the bases look scattered when you orbit, reposition individual strokes in `Edit Mode`. The sampled move applies to the demonstrated selection.

## 23. Add warm colors and pink marks at the flower core (07:38–07:58)

1. Return to `Draw Mode` and use `Color Attribute` in `Stroke` mode with the textured brush. Work warm red and yellow-orange accents into the curled structures and add small pink marks at their bases.
2. Compare the center from two angles. Recommendation: Test `Origin` and `Surface` placement with `View` as the drawing plane and choose the depth that suits each mark.

Original frame at 470.000 s.

Warm curls rise above small pink marks at the petal join.

The warm lines and small basal marks make the center stand out against the pink petals. The swatches are visual references and the exact color values and recoloring sequence are unresolved.

Expected result: The warm accents remain readable when the flower turns, and the pink marks sit visually at the join.

Recommendation: If marks float or sink into the petals, test the placement mode in a side view before drawing more strokes.

## 24. Extract and fit a starter patch under the bloom (07:59–08:19)

1. Orbit below the bloom. In `Edit Mode` on a petal, use Face Select to choose a small group near the base, duplicate those faces, and separate the copy.
2. Make the detached patch active, inspect its vertices, and fit it under the petal joins. Recommendation: Choose the source faces and move by the visible fit of your own bloom.

Original frame at 495.000 s.

`GP_Layer.007` is in `Edit Mode` with its control cage at the underside join.

The patch gives the sepals and foliage an editable starting surface that carries the petal UV maps.

Expected result: The patch is independently editable and meets the petal bases while the five-petal bloom stays intact.

Recommendation: If the patch is hard to select, choose its Outliner entry and orbit below the bloom. The exact source face membership is unresolved.

## 25. Arrange green sepals around the base (08:20–08:32)

1. Arrange several copies of the small underside patch around the petal bases as sepals. Fit their bases to the join.
2. Make a green variant of the existing textured material. Use the visible ramp and opacity branch as references. Recommendation: Choose green and pale highlight colors for your flower, and check which image or material datablocks are shared before painting.

Original frame at 511.000 s.

Several green lobes are in place on the underside of the bloom.

The grouped green lobes define a transition between the purple petals and the stem. The demonstration's exact color values and internal material duplication sequence are unresolved.

Expected result: Several short green-to-olive lobes meet beneath the petals and remain distinct from them.

Recommendation: If an original petal changes color while you edit the foliage, inspect the material and texture references and make the foliage inputs independent as needed.

## 26. Shape a slender stem and two curled side leaves (08:33–09:00)

1. Shape a slender, slightly bent stem below the sepal cluster. Make a separate tapered side leaf and curl its tip using `Proportional Editing` with `Smooth` falloff. The footage leaves the stem creation command unresolved.
2. Duplicate the side leaf as an unlinked object, rotate the copy about global Z, and place it on the other side. Recommendation: Adjust the attachment height and angle from a wider view so both bases meet the stem.

Original frame at 533.000 s.

The unlinked second leaf is being rotated before its base is fitted to the stem.

A copied leaf retains the foliage treatment and modifier stack while allowing a different orientation and attachment point.

Expected result: One slender stem supports the bloom and two pointed, curled leaves meet it at distinct positions.

Recommendation: Orbit underneath and inspect any gap at a leaf base. The live rotation and sampled vertex move are specific to the original mesh.

## 27. Draw magenta surface accents on a separate object (09:01–09:35)

1. Add another blank Grease Pencil object for the petal accents. In `Draw Mode`, use `Surface` with `View` shown beside it and draw on `GP_Layer` of `GPencil.005`.
2. Use the magenta swatch as a visual reference. Trace portions of the petal edges and add loose interior marks around the center. Recommendation: Test stroke density and depth on your flower, then orbit beneath it to check the foliage joins.

Original frame at 555.000 s.

The separate petal accent object is active in `Draw Mode` with a magenta stroke color.

These strokes supplement the painted textures and can be animated independently of the warm center drawing.

Expected result: The accents follow the petal forms and the center stays readable. A lower view shows both leaf joins.

Recommendation: If the strokes float above the petals, check `Surface` placement with a short test mark. The original surface offset and complete brush image path are unreadable.

## 28. Add `Noise` to the center and petal accents (09:36–10:03)

1. Add a `Noise` modifier to `GPencil.004`, then add one to `GPencil.005`. Use the object-specific samples and turn on `Randomize` as shown.
2. Play the scene and compare center motion with the shifting contours. Recommendation: On a substitute scene, test `Position` and time variation so each stroke remains recognizable and the accents still follow the petals.

Original frame at 600.000 s.

The accent drawing's `Noise` settings are visible during playback.

The two drawings have separate noise setups. The purple `Noise Offset` on the petal accents suggests a driven value. The footage supplies no expression or complete timing curve.

Expected result: Both drawings vary during playback while their overall shape remains readable.

Recommendation: If the motion is excessive or static, test position strength and time variation on each drawing individually. Influence filters and expanded randomization settings are unresolved.

## 29. Place a pollen emitter and an upward `Wind` field (10:04–10:19)

1. Bring in the `Particle` asset from the Asset Browser and place its emission source in the flower cup. Recommendation: If it is unavailable, use an equivalent small emitter and an appropriate object instance.
2. Add `Wind` below the bloom and orient its guide upward through the flower. Choose placement and force strength by playback on your scene.

Original frame at 615.000 s.

The selected `Wind` field sits under the bloom with its direction guide visible.

The emitter places pollen at the flower center. The field is positioned to influence the particles as they leave the cup.

Expected result: The emitter is near the center and the wind direction points generally up through the bloom.

Recommendation: If particles drift away from the intended region, verify force orientation and emitter placement first. The original field strength and falloff are outside the visible panel.

## 30. Tune pollen timing and spread in playback (10:20–10:39)

1. Fine-tune the emitter's position at the flower cup. Use the visible `Emitter` settings as a starting reference and inspect playback across several times and angles.
2. Recommendation: Test particle count, size, lifetime, velocity, and wind on your asset. Choose an instance and scale that produce sparse flecks and leave the center readable.

Original frame at 630.000 s.

Pale points appear around the bright source while the `Emission` settings are visible.

The sample emission window starts before frame zero. The watermark leaves the exact render scale and instance object unresolved, and the original wind strength and emitter velocity are outside the visible settings.

Expected result: Small bright flecks appear near and away from the flower cup during playback.

Recommendation: If the points disappear or swamp the petals, inspect the instance, emission range, and count one at a time.

## 31. Adjust line weight on the flower center (10:40–10:49)

1. On `GPencil.004`, add `Thickness` below `Noise` and leave `Uniform Thickness` unchecked. Compare `Thickness Factor` 1.699 with the stroke weight in your shot.
2. Recommendation: Check the center during playback at the intended viewing distance and choose a factor that keeps the warm curls distinct from the pollen.

Original frame at 647.000 s.

The center drawing shows `Thickness Factor` 1.699 below `Noise`, with pollen flecks around the curls.

The line-weight pass strengthens the center while retaining variation in the stroke widths. The purple center `Noise Seed` suggests a driven control whose expression is unresolved.

Expected result: The warm center stays readable against the petals and pale particles.

Recommendation: If tips become too heavy, reduce `Thickness Factor` and recheck the full flower during playback.

## 32. Make an open sphere bowl and bring in the `Grass` plane (10:50–11:05)

1. Add a sphere large enough to surround the flower and retain one half to form an open bowl. Recommendation: Choose a cut and placement that expose the flower and leave room for grass. The demonstration's exact cut command and retained-side axis are unresolved.
2. Position and resize the bowl around the bloom. Bring the previously prepared `Grass` plane in from the Asset Browser and keep it accessible beside the bowl.

Original frame at 665.000 s.

The open bowl surrounds the flower and the imported `Grass` plane is separately selectable.

The sphere section is the curved destination for the grass setup. The prepared flat plane supplies the source systems and surface appearance.

Expected result: The flower sits inside an open sphere section and the `Grass` plane can be selected separately.

Recommendation: Choose the fit in your own scene before transferring grass. The recorded moves and resizes are individual operations at different moments.

## 33. Transfer the grass setup and direct growth inward (11:06–11:23)

1. In `Object Mode`, select `Sphere` first and `Grass` last as the active source. Follow the caption's Ctrl+L → `Copy Modifiers` sequence.
2. Select `Sphere`, enter `Edit Mode`, select the bowl faces, and choose Normals → `Flip` so the normals face into the bowl.
3. Transfer or assign the prepared grass surface appearance as the narration describes. Recommendation: Check the destination's material slots, UVs, vertex groups, and emitter orientation against the source. The exact surface transfer command is unresolved.

Original frame at 675.000 s.

The selected bowl is in `Edit Mode` with `Flip` highlighted in the `Normals` menu.

The grass should emerge into the open interior. The change in normal direction gives the transferred setup the intended facing direction.

Expected result: The destination shows distributed grass inside the curved surface and the source plane remains separately selectable.

Recommendation: If strands point away from the opening or disappear, inspect face orientation and verify that the copied setup can read the destination's dependencies.

## 34. Rotate the `Sun` to improve lighting in the bowl (11:24–11:31)

1. Select `Light` and adjust the `Sun` direction while watching the center of the bowl. Use the demonstrated `Trackball` rotation as a reference.
2. Recommendation: Choose the light direction for your scene so the center shadow recedes and both the grass and flower remain readable.

Original frame at 690.000 s.

Green tufts cover the bowl while the `Sun` and its `Trackball` adjustment are visible.

The instructor rotates the light to address the shadow in the center of the curved ground. The `Trackball` angles describe the operation shown.

Expected result: The flower and nearby grass read together inside the bowl.

Recommendation: If the center remains dark, watch the shadow during a small rotation and stop when the flower reads clearly.

## 35. Inspect the initial green hair grass (11:32–11:45)

1. Inspect the transferred grass at close range around the petals. Use the visible `Render`, `Path`, and `Children` settings as references for this adjustment stage.
2. Recommendation: Compare viewport and render density independently and check the scale of the clumps beside the flower. The complete tuning sequence is unresolved.

Original frame at 705.000 s.

Green grass surrounds the flower and the particle `Render` and `Children` controls are open.

The `Path` render mode and `Simple` children settings describe one visible grass state before the blue-violet recoloring and finer blade pass.

Expected result: Grass covers the interior around the flower while keeping the bloom visible from close range.

Recommendation: If grass hides the bloom, check child count and blade length in a camera view. Several other fields are obscured by the watermark.

## 36. Recolor the grass and frame the first bloom (11:45–12:01)

1. In `Material.001`, use two `Hue/Saturation/Value` branches and preserve which one feeds each `Mix` input. The upper node's `Color` feeds `B` and the lower node's `Color` feeds `A`. Use the demonstrated hue shift as a reference for your source texture.
2. Frame the main flower against the cool grass and check the camera border. Recommendation: Choose camera placement, lens, and focus so the petal rim, center, and foliage read together.

Original frame at 714.000 s.

The first camera framing places a pink bloom against blue-violet grass.

Two color treatments are combined with a separately driven factor. The upstream factor graph and downstream destination of the visible mix are unresolved.

Expected result: The warm bloom stands out from the blue-violet background while stem and leaves are still readable in the chosen shot.

Recommendation: If the two color treatments appear reversed, check which node feeds `A` and which feeds `B`. The lower node's `Value` and `Fac` are outside the readable area.

## 37. Refine blade shape and check the full grass coverage (12:01–12:30)

1. Compare the broad blue blades with the finer later strand view. Use `Children`, `Clumping`, `Roughness`, and `Hair Shape` to tune the look of your grass. The frames establish sampled values and appearances; the exact edit responsible for each change is unresolved.
2. Inspect close-up blades and coverage across the bowl, then check the active grass system's viewport and render visibility.

Original frame at 750.000 s.

The bowl lists `Grass_1` and `Grass_2`, with the main hair system selected.

The grass needs enough coverage to read across the curved scene and fine enough strands to preserve the flower silhouette up close.

Expected result: Fine blue-violet strands cover the interior without burying the main bloom.

Recommendation: If the close-up and render differ, compare the visibility of both systems and their child counts. The complete `Grass_2` settings and the main system's root diameter are unresolved.

## 38. Add taller vegetation and tighten the composition (12:30–12:48)

1. Use a stalk-like vegetation object comparable to `grass_8` to add a taller layer among the fine grass. The visible `Material.027` wiring sends Image Texture `Color` through `Hue/Saturation/Value` to `Principled BSDF` `Base Color`.
2. Account for the added `Turbulence` force field alongside `Wind`. Recommendation: If reproducing motion, choose and test the affected system and field settings on your scene. The original field settings and distribution mechanism are unresolved.
3. Recheck the bowl size and tighten the framing with the stalks present. Keep the main center visible between foreground stems.

Original frame at 760.000 s.

`grass_8` and its color shader are visible while dark upright stalks punctuate the fine grass.

The taller stalks add depth around the lower grass. `grass_8` is the likely source for the stalks, and the sampled scene does not establish which system distributes them.

Expected result: Fine grass and dark stalks are both visible while the main petals and center remain readable through the tighter border.

Recommendation: If stalks lean unexpectedly or cover the center, check the asset's local growth axis, scale, placement, and camera view. The exact texture filename, `Hue`, and `Alpha` destination are unresolved.

## 39. Arrange companion flowers at several depths (12:48–13:15)

1. Reuse the completed flower for companion blooms. Vary their positions, heights, scales, and rotations so the main flower stays dominant. The original duplication or instancing operation is unresolved.
2. Check the composition through the camera border. Recommendation: Move a stalk or companion if it obscures the main flower's center, and judge where partial blooms cross the border.

Original frame at 795.000 s.

The camera border frames the main flower and portions of the companion arrangement.

Companion flowers add depth and scale around the main bloom. Their transforms depend on the chosen camera angle and terrain.

Expected result: The main bloom reads clearly, with companions lower, farther back, or near the frame edges.

Recommendation: Check the selected object before using reference transforms. The later Transform panel shows values without a readable active object name.

## 40. Compare the composition with the finished preview (13:15–13:43)

1. Compare the main flower silhouette, companion distances, and vegetation contrast with the closing preview. Use the luminous centers, petal droplets, and floating lights as visual references for the additional effects.
2. Recommendation: Check your editable shot during playback and save a working copy. The final lighting, droplet setup, floating-light settings, camera motion, and compositing are unresolved in this lesson.

Original frame at 810.000 s.

The finished animated preview shows the main bloom and companions among dark stalks and floating lights.

The preview shows how the assembled flower and grass read in the finished illustration. The narration mentions additional elements beyond the demonstrated assembly.

Expected result: Pink flowers and their centers remain distinct against cool grass, upright stalks, and small luminous points.

Recommendation: If the flower silhouette is lost at playback scale, review framing and foreground overlap using the preview as the comparison.

## Finishing the lesson

Save a working copy of the Blender scene and save the painted images or pack them into the file where supported. Check the layered petals, both UV maps, the separate outline and surface paint targets, the two Grease Pencil drawings, and the grass inside the bowl. Play the scene to assess stroke variation and pollen, then check the main bloom and companions through the camera. Source: B471 English original, lesson 36. The closing preview credits Alexandr Iwaac. No source URL was supplied.

Source: B471 English original, lesson 36 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
