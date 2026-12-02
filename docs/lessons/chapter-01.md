# Chapter 1 · Foundations and the bouncing ball

## Find a lesson by goal

| Goal | English original and evidence |
|---|---|
| Match the instructor’s interface and pen navigation | [01](01/README.md), 03:08 and 03:53–04:08. The instructor keeps the English interface, changes navigation preferences and configures a Blender-specific pen profile. |
| Recover a scene, bring in another file or pack its textures | [02](02/README.md), 00:24, 00:45–01:10 and 01:36. Choose the file operation according to whether the asset should stay linked or become locally editable. |
| Reframe a selection and rotate it about a chosen point | [03](03/README.md), 01:08, 01:34 and 02:58–03:50. Frame the selected object, isolate it, or snap its origin to a vertex before rotation. |
| Find an extension or the image-plane import command | [04](04/README.md), 00:28–01:16. Check the Blender version first. The recording includes both the older add-on list and the 4.2 extension changes. |
| Put an appropriate editor alongside the viewport | [05](05/README.md), 00:32, 01:17 and 02:26–02:54. The named workspace supplies a layout. The editor type controls what each area displays. |
| Preview a glow around an emissive subject | [06](06/README.md), 01:38–01:48. In the Blender 4.2 example, enable the viewport compositor and insert a Glare node. The note also covers output format and render settings. |
| Change mesh topology and manage a selection | [07](07/README.md), 01:03–02:00 and 03:10. Use the edit-mode tool shown for the intended geometry change. Check the mode before using a shortcut. |
| Key and inspect a first bounce | [08](08/README.md), 02:10–03:40 and 04:21–04:43. Learn to key pose controls, duplicate a contact pose and inspect how the ball approaches the floor. |
| Judge weight through spacing and deformation | [09](09/README.md), 01:45–02:10 and 02:58–04:02. Compare ball positions at equal times, then compare the silhouette on approach and at impact. |
| Animate a ball over uneven steps | [10](10/README.md), 01:23–02:20, 03:38–04:29 and 05:13–06:20. Plan the contacts, key the rig and add direction-dependent squash and stretch. |

## Which scene should I open?

The three local paths below start in the B471 course folder under `配套素材/素材/Chapter 1 Base/Home_work/`. Their spelling matches both the supplied files and the Blender title bars in [09](09/README.md). Open the file for the exercise you intend to do.

| Exercise file | Where the original identifies it | Supplied starting scene |
|---|---|---|
| `1_squash_Stretch_bouncing_ball_straight.blend` | 09 at 03:53–03:56, the ball bouncing in place | Ball and rig above a plane. Playback range 1–57. |
| `1_squash_Stretch_bouncing_ball_go.blend` | 09 at 03:46 and 03:57–03:58, forward travel | Ball and rig, a plane, camera and `GPencil`. Range 1–120. |
| `1_squash_Stretch_bouncing_ball_different.blend` | 09 at 03:59–04:02 and 10 at 00:06, multiple surfaces | Ball and rig, seven platform meshes named `Cube` through `Cube.006`, and `GPencil.001`. Range 1–120. |

All three files opened at 24 fps. Each has a collection named `Ball_Rig` and an armature object named `ball_rig`. The `Ball.Root` pose bone carries the rectangular `B_Cube` control. Its children `Ball.Top` and `Ball.Bot` carry the two squash controls. `Ball.Body` has a Stretch To constraint. Blender reported an empty Actions collection in each supplied file. Use these as scenes to animate. The keys in the original recordings belong to the instructor’s demonstration.

## Handoff from tools to an animation

1. **Learn the controls in 08.** At 02:26–02:54 the instructor uses a file titled `Ball_rig.blend` and demonstrates the pose controls. A standalone file by that name was absent from the chapter’s supplied files. Use the rig already present in the exercise you open. The frame-15 playhead is visible at 03:22 despite the caption saying 50. Frames 10 and 20 are the floor poses in this short example.
2. **Choose the exercise in 09.** At 01:45–02:10 the same timing can give different spacing through interpolation. At 03:14–03:39 the silhouette lengthens before impact and widens at contact while retaining apparent volume. At 03:46–04:02 the instructor identifies the three practice variations. The ball-with-tail and hand arcs at 05:00–05:14 are additional prompts. No dedicated file for either was found in this folder.
3. **Use the stepped scene for 10.** At 00:06 the instructor refers to the previous forward bounce while the title bar already names the stepped file. By 00:59 the platforms and ball illustrate the scene provided for the learner. At 01:23–02:20 the instructor plans the arc and begins keying pose controls. A completed action from 08 or 09 is unnecessary. At 03:38–04:29 inspect the speed into contact, then at 05:13–06:20 add deformation and recover the round shape near each apex. The instructor continues refining poses after 06:37. At 08:45 the full staircase is visible during the closing preview.

## Candidate methods and validation status

| Candidate | Evidence for a distinct visual result | What a transfer test still needs |
|---|---|---|
| Animate a weighted bounce across uneven surfaces | 08 supplies rig and curve controls. 09 gives silhouette and spacing criteria. 10 shows the order of contacts, smaller later hops and direction-aligned stretch. Inspect the pre-contact stretch at 06:40 and the flattened pose at 07:55 in 10. | Use an independently made rig and a different arrangement of surfaces. Compare the contact locations, bounce heights, timing and conservation of apparent volume. Target path, timing, deformation strength and rest pose are choices for that scene. |
| Build a viewport bloom around an emissive subject | 06 at 01:44–01:47 shows `Render Layers` → `Glare` → `Composite` through the `Image` sockets. The instructor selects `Bloom`. At 01:48 the viewport shows the halo. | Reproduce it on another emissive subject and compare before and after under its exposure and compositor settings. Establish appropriate threshold and size there. |

These are candidates for separate method work. The tool, setup and workspace lessons remain available as references. This chapter records no independent transfer result or released skill for either candidate.
