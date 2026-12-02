# Lesson 37 · Build a painted flower and frame it in a blue-violet meadow

Use a Grease Pencil silhouette to build one cupped, paintable petal. Arrange five petals into a flower, draw its curled center, and place the finished plant among two distinct layers of vegetation. To jump to the original, look for the bent outline at **04:30**, painted petal at **14:26**, whole bloom at **27:58**, and stalks surrounding the bloom at **41:40**.

**Source.** All times below refer to B471 English original `37.mp4` (45:06.567). At 38:10 the original and the AI translation both show blue-violet grass, shader nodes, and part of the pink petal. The translation ends at 38:11.97. The original continues for another 6:54.60, through grass refinement, flower placement, lighting and camera framing. This guide condenses the 63-step English BlenderLore extraction (`gpt-6.2-sol`, `high`) and includes menu labels and settings checked against the original. English ASR explicitly used `en` and returned zero usable speech segments. The evidence here comes from the screen. [Run evidence](run.json)

**Where lesson 36 fits.** The preceding lesson explains the drawing-to-mesh conversion in a shorter pass. Its 01:12 frame shows the outline and its 11:10 frame shows a flower inside the curved ground. Both title bars read `GP_Mesh.blend`. Lesson 37 demonstrates the construction again, starting with the silhouette. Its 01:10, 26:40 and 44:40 frames show the same project name across the outline, stem and meadow stages. The course supplies `Chapter 5 Grease Pencil/4 GP_TO_MESH/GP_Mesh.blend` for inspection. The exact saved revision used by either recording and the identity of the first working object in the supplied file remain unverified. [Lesson 36](../36/README.md) · [Course inventory](../../course-inventory.md)

**What to prepare.** For the petal, have a Grease Pencil drawing, a black fill material, a way to convert the outline via a curve to a mesh, a lattice, and UV-mapped images you can paint. To follow the flower and meadow, also prepare drawing brushes, a small particle instance, a curved ground mesh, a textured stalk and a camera. The footage uses existing materials and assets, including `leafs`, `lineart`, `Grass` and `grass_8`. Use equivalents for practice. Particle, brush and shader controls below follow the recorded Blender 3.6 interface. Cross-version behavior remains untested.

## Shape one petal · 00:00–04:36

1. Draw a broad, asymmetrical silhouette with a tapered tip, seen from above. At 00:35 it reads as a solid black shape. Keep the original Grease Pencil drawing. At 00:48 the `Object` → `Convert` menu highlights `Bezier Curve`. The resulting outline is visible beside the black drawing at 00:50. With the derived curve active, choose `Object` → `Convert` → `Mesh` (highlighted at 01:04). Reduce the dense perimeter while preserving the shoulder and tip. The number of cleanup passes remains uncertain.
2. Build spans between opposite sides. At 02:15 edges already cross the mesh. Switch the original drawing to a stroke so you can compare the contours. Fit a shallow lattice around the profile in top and side views. At 03:11 each axis shows resolution 4 and interpolation `BSpline`.
3. Use the lattice to lift and bend the surface and its outline. Orbit the result. At 04:30 the profile curves in depth inside the cage. A front view alone can hide a flat petal. Carry this single, cupped surface into painting.

## Paint the face and break up the rim · 04:37–16:00

1. Preview `leafs` on the cupped mesh. Paint branching veins and patches of color on the face. At 05:00 the mottled surface is visible. From 06:49 the striped sphere is a material reference. Select the **petal** before changing its modifiers or material slots.
2. Keep `leafs` in the first slot and put `lineart` in the second. In `lineart`, the `UV Map` node uses `line_art` and sends `UV` to the image texture's `Vector`. At 08:38 the petal's `Solidify` shows `Simple`, `Thickness` −0.0155 m, `Offset` −1.0000 and `Material Offset` 1. The striped sphere at 07:22 shows a different material offset. Inspect the petal edge-on to judge the width.
3. Make a transparent image called `alpha` for the rim. Route its `Alpha` into `Color Ramp` → `Fac`. Paint separated marks so the dark outline breaks up along the edge. In the face material, at 11:30 `Light_mask.001` → `Color` feeds the `Fac` input of `Mix Shader`, and `Transparent BSDF` → `BSDF` feeds the lower `Shader` input. Check which image is active before painting. A stroke on the face mask changes surface coverage.
4. Fit the overlapping patch against the folded surface. Refine its mask and paint striations in the direction of the cup. At 14:26 the painted fold, interrupted edge and brush marks read together on one petal. Orbit it before making copies so gaps and intersections are visible.

## Assemble the bloom, stem and drawn details · 16:01–34:38

1. Arrange the layered petals around a shared throat, varying their tilt so adjacent petals overlap. At 17:40 five petals surround the center. Adjust the petal palette while retaining the streaks. From 19:44 draw the curled filaments from the center outward on a separate Grease Pencil object. Orbit to check their height. A drawing that looks open from above can lie flat in profile.
2. Work underneath the bloom. At 24:50 green sepals sit at the junction. Extrude and bend the stem, smooth it and fit two leaves at different heights. At 26:40 the stem and one fitted leaf are visible under the bloom. At 27:58 the broad pink petals and red-orange center read from above.
3. Draw bright accents across the petals and inspect the center strokes and the petal accents separately during playback. From 29:46 the drawing objects have separate `Noise` settings. The driver expression behind the changing field remains unverified.
4. Inspect the separate `Particle` emitter at the flower center. At 31:37 it shows `Number` 400, `Frame Start` −50.000, `End` 200.000 and `Lifetime` 20.800, with `Render As` set to `Object` and `Instance Object` set to `Plane.014`. At 31:45 the same panel shows `End` 300.000. Check the flower during playback. By 33:50 there is an assembled plant with painted geometry, curled strokes and separate accents. This is the subject carried into the ground setup.

## Build the field around the flower · 34:39–38:11

Scale and position the rounded `Sphere` ground around the existing flower. Use the separate grass sample as the source when transferring its modifiers to the bowl. At 35:19 the last-operation panel reads `Link/Transfer Data` with `Type` set to `Copy Modifiers`. Inspect which side of the curved ground carries the grass. At 35:24–35:25 the `Normals` menu is open, though the committed command is unclear. At 35:38 `Link Materials` is highlighted, and at 35:39 the bowl appears green. Adjust the Sun to cast a readable shadow, then inspect the ground's `Hair` particles with `Simple` children. Broad green blades surround a single pink flower at 36:55.

Recolor the ground in `Material.001`. At 38:10 the two `Hue/Saturation/Value` nodes feed the `Mix` node in opposite socket order to their vertical position. The upper `Color` output, `Hue` 0.860, feeds `B`. The lower `Color` output, `Hue` 0.910, feeds `A`. Keep the existing `Factor` connection. The field already has cool patches at the translation cutoff. The following work changes blade shape, population, depth and framing.

## Finish the meadow and choose the shot · 38:12–45:06

| Original time | Operation and visible checkpoint |
| --- | --- |
| 38:12–40:36 | Compare grass clumping, strand profile and child count while viewing the flower through the blades. At 39:27 `Clump` is −0.570 and `Clump Noise` is on. At 40:18 the base system shows `Simple` children, `Display Amount` 16, `Render Amount` 16 and `Length` 0.660. Fine grass surrounds the flower. The exact root diameter is obscured. |
| 40:37–41:31 | Use a second system for taller stalks. At 41:00 it shows `Render As` → `Object`, `Instance Object` → `grass_8`, `Scale` 0.330 and `Scale Randomness` 0.470. At 41:24 the stalk's `Material.027` routes image `Color` through `Hue/Saturation/Value` (`Hue` 0.830) to `Principled BSDF` → `Base Color`. Leave the separate image `Alpha` connection in place when changing hue. Its destination is outside this view. |
| 41:32–42:33 | Resize and place the field around the flower. At 41:40 the selected taller plants stand out over the fine blue grass. Check from above for spacing, then through the camera for foreground stalks crossing the warm center. |
| 42:34–43:24 | Choose `Add` → `Collection Instance` → `flower`. At 42:36 the `Add Collection Instance` panel identifies the collection. Position the first smaller bloom, then duplicate the instance twice. At 42:44 and 42:48 the `Duplicate Objects` panel has `Linked` unchecked. A placement at 42:50 shows scale 0.658 on all axes. At 43:00 all four centers are visible at staggered heights and depths. |
| 43:25–44:46 | Position the point lights and inspect the lit petals in camera view. At 44:00 the selected `Point` has a violet swatch, `Power` 35.5 W and `Radius` 0 m. Separate the rear-left bloom from the main one. At 44:45 an overhead view shows the flower spacing and a save confirmation for `GP_Mesh.blend`. |
| 44:47–45:06 | Lower and shift the camera. At 45:03 the border is visible among foreground blades. At 45:06 translation is still active, the main bloom is high in the frame and the right bloom approaches the border. Check both frame edges before confirming a move in your own shot. The recording ends before a subsequent save or final render can be verified. |

## Candidate methods for independent trials

| Production goal | What to test on new inputs |
| --- | --- |
| Turn a drawn outline into a painterly petal (00:23–16:00) | Start with a different silhouette. Check the lattice bend from the side and use separate test marks on the face and rim masks. A rim edit should leave the painted face intact. Compare the shorter conversion walkthrough in [lesson 36](../36/README.md). |
| Build a whole flower with editable drawn accents (16:01–34:38) | Assemble a new bloom, turn it to profile and play the timeline from a fixed camera. Check center height, outline motion and registration of the strokes when the entire flower moves. |
| Keep flowers legible in two layers of vegetation (34:39–45:06) | Use a different ground and stalk asset. Hold the camera fixed and compare base grass alone with the stalk system enabled. Then check center overlap and blade occlusion from the intended camera. |

These are source-demonstrated candidates. Transfer to independent assets, compatible substitutes for the original brush and shader dependencies, and a rendered output remain unverified.

[Find related production tasks and verified skills](../../production-tasks.md)
