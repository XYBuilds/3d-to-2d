# Lesson 26 · Moving water normals and object-contact ripples

In the B471 English original `26.mp4`, the first plane reflects its surroundings through two moving bump patterns. The second plane reads a painted attribute around objects touching the surface. The final setup uses both.

**Starting state.** At 00:25 the title bar reads `Water_beginer.blend`. The local companion with that spelling contains `Plane.001`, `Sphere`, a Sun and the material `water.002`. Use a lit plane and a partly submerged object to judge reflections. At 03:50 the title has changed to `water.blend`. That demonstration opens with an existing stylized shader and Dynamic Paint setup. A standalone copy of that advanced project has not been identified among the chapter's supplied .blend files. For an independent reconstruction, use a mesh with enough vertices to resolve the contact footprint and a brush mesh that intersects or comes within its proximity distance.

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:18–01:33 | Inspect `Bump` **Normal** into `Principled BSDF` **Normal**. With Node Wrangler enabled, Ctrl+Shift+click the Bump node to inspect its colored normals. The instructor suggests a dark **Base Color**, **Specular 0.5–1** and **Roughness 0**. The early panel instead shows **Specular 0.107** and roughness changing during the example. The stated bump settings are **Strength 0.05** and **Distance 2**. Restore the surface shader to judge reflections. |
| 01:34–03:32 | Send **Generated** coordinates through two `Mapping` / `Noise Texture` branches. Mix the two **Color** outputs and feed **Result** into `Bump` **Height**. Change **Location** to move the ripples, using keyframes on two frames or a frame driver. At 03:16 the normal preview fills the viewport. The example first explains `#frame/100`, then names slower divisors 9000 and 10200. The video leaves their exact final component assignments unresolved. In the local companion, the branch with noise **Scale 90** uses `frame/9000` for both X and Y. The branch with **Scale 80** uses `frame/10200` on both axes. |
| 03:39–05:38 | In the second project, use a water plane as the Dynamic Paint **Canvas** and the touching object as the **Brush**. The shown paint source is **Mesh Volume + Proximity**. Assign the canvas output to the color attribute `Waves` and read that same name in the material. At 05:14 the output controls are open beside Suzanne and the water. |
| 05:39–06:42 | Inspect the divergent-wave noise and ramp at 05:46. Change wave spacing or hardness separately from overall water tint, bottom image scale and caustics. Play the animation and move the brush across the surface to check whether the contact band follows. |
| 06:43–07:17 | For a driver whose numerator is the frame, larger divisors slow the motion. A change from `#frame/10` to `#frame/2` advances it five times faster. Bring the first material into the second scene via object copy/paste or Append. |
| 07:17–07:40 | Feed the stylized color into the reflective material. At 07:34 the view near the object's base shows close-packed rings, with a wider cellular pattern farther out. Recheck both the shader and canvas attributes on the receiving plane. |

### Create Waves and point the Canvas outputs to it (05:02–05:23)

1. On Water_anime, open Object Data Properties > Color Attributes and choose Add Color Attribute. Create or verify Waves with Domain Face Corner and Data Type Byte Color. Use the capitalized name shown in the completed list.
2. Open Physics Properties > Dynamic Paint on the same plane. With Format Vertex and Surface Type Paint, go to Output and match the demonstrated Paintmap Layer and Wetmap Layer names, both Waves.
3. If the shader receives an unexpected result with a shared layer, inspect Waves on the evaluated mesh and test each output independently. The frames establish the displayed assignments. Their combined evaluated behavior and the complete modifier order are unresolved.

### Feed the advanced color into the reflective Principled BSDF (07:17–07:31)

1. Transfer the upstream advanced color network into water.001 on Water_realistic_anime. Use the annotated boundary as a guide. Keep the destination Principled BSDF and Material Output as the active shader chain and leave the source output out of the selection.
2. Connect the final color Mix Result to Principled BSDF Base Color. Preserve the existing connection into Normal and the Principled BSDF BSDF link to Material Output Surface.
3. If the color comes through but contact ripples are missing, check Waves on the receiving plane and verify that the imported nodes resolve their bottom image and drivers.

**Production decision.** Reflective drift can be tried independently. Local contact ripples require the brush, canvas and material to agree. Changing a noise scale cannot repair a missing canvas attribute. Plane scale, vertex density, animation rate, environment and brush distance are project choices. Both methods and their combination are candidates. The chapter companions verify the beginner input only. Neither fire lesson takes this water simulation as its input.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
