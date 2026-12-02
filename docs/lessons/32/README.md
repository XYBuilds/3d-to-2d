# Lesson 32 · Pin cloth, move it along a path and rig a painted tail

The B471 English original `32.mp4` demonstrates three kinds of motion. Pin a flag so wind bends its free end, combine path travel with cloth simulation, or deform painted tail geometry with a chain of bones.

**Starting state.** Use a subdivided rectangular plane for the flag. For path travel also prepare a curve and an object to follow it. For the tail, use a separate textured mesh with enough vertices to bend and an armature rooted at the tail attachment. At 01:26 the path example reads `Clothe.blend` in the title bar. The tail example at 04:46 and 05:12 reads `cat.blend`. No matching standalone Chapter 4 companion was identified for either project.

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:00–00:52 | Rotate the plane 90° about Y in the example, reshape it as a flag, and subdivide for bending. In Edit Mode assign one vertical edge to a vertex group at weight **1**. Add Cloth and select that group as **Pin Group**. Play first with gravity alone to check that the chosen edge remains anchored. |
| 00:53–01:08 | Add a **Wind** force field and orient it across the flag. The instructor specifies **Strength 700**. At 01:00 the fabric folds while the anchored edge stays in place. The Wind panel reads 1.000 at 01:00 and 700.000 at 01:05. The result depends on plane scale and cloth mass. |
| 01:09–01:49 | Select Suzanne, then the curve as the active object. Use Ctrl+P → **Follow Path**. At 01:26 the parent menu is visible. Check playback and align the mesh to the curve start in Edit Mode if the visible object is offset. |
| 01:49–02:34 | Parent the subdivided fabric to a curve using **Follow Path**, then assign Cloth. An unpinned mesh falls away. Weight-paint the attachment end and assign the resulting vertex group as **Pin Group**. Scrub from the beginning and compare the anchored region with the free cloth. |
| 02:34–04:02 | Tune mass, wind response, quality and collision. When parts intersect, examine where the folds pass through one another during playback. At 03:26 an overlapping fold is visible. At 03:43 the separately painted weight region is shown. Recheck the same frames after changing collision or group assignment. |
| 04:03–05:42 | Use the illustrated cat scene for the rig. Add an armature at the start of the tail. Extrude the bone tips along its curve. Select the tail, then the rig, and parent **With Automatic Weights**. At 05:12 and 05:25 the chain follows the separate textured tail. Pose bones and key the desired poses. Verify that the attachment stays aligned with the body when the tip moves. |

### Paint Group.001 and assign it to Object Collisions (03:33–03:50)

1. Create a second vertex group named Group.001 and make it active. Open the Ctrl+Tab mode menu and enter Weight Paint. Use Draw to paint localized areas around the troublesome fold, guided by your own cloth's pose.
2. Return to Object Mode. In Cloth > Collisions > Object Collisions, set Vertex Group to Group.001. Enable Self Collisions with its Vertex Group left empty. Keep Group in Shape > Pin Group.

### Key the root and curl and review the tail wag (05:23–05:43)

1. In Pose Mode, rotate the root and a bone near the curl to create several poses. The visible channel groups are Bone and Bone.004. Insert pose keys across the shot. Use the Dope Sheet spacing as a guide and choose the exact frames, angles, axes, and transform channels for your rig.
2. Scrub the Dope Sheet and compare the root, middle bend, and tip at different frames. Widen the camera view to include the complete cat for the final playback check.

**Handoffs.** The fixed-edge flag supplies a pinning technique that is repeated on moving cloth. The path demonstration first isolates travel with Suzanne, then combines travel and deformation. The cat tail begins in a different project and uses an armature. The narrator recalls the bouncing-ball rig around 04:36, a conceptual link to [lesson 10](../10/README.md). A transfer of a ball armature, cloth cache or curve into the cat project is unverified.

**Production decision.** Use cloth when forces and contact should drive folds. Use bones when specific silhouette poses must occur on chosen frames. Wind strength, mass, mesh density and collision settings need a scene-scale trial. Bone count, mesh weights and key timing depend on the artwork. These are candidates for independent testing.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
