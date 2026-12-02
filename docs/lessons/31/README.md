# Lesson 31 · Mesh clouds, local fog and world fog

Use density to determine where light travels through a volume. The B471 English original `31.mp4` starts by converting a mesh into a cloud. It then adds fog to a landscape inside a cube, at world level, and with an emission-based variant.

**Starting state.** For the first example, add Suzanne and a Volume object to a lit scene. The instructor chooses Cycles and discusses GPU rendering. For local fog, prepare a scene with foreground and background landmarks, a camera and a mesh enclosing the region to fill. For world fog, edit the scene's world shader. At 01:19 the title bar identifies the village-and-tractor project as `Village_road.blend`. This is also the landscape named in [lesson 29](../29/README.md) at 00:31.

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:12–00:46 | Add **Mesh to Volume** to the Volume object, set its mesh source to Suzanne and hide the source mesh to inspect the result. The narrated settings are **Density 3** and **Voxel Amount 128**. Add **Volume Displace**, create a texture and choose **Clouds**. At 00:38 the fog has a soft but recognizable head silhouette. Add light and adjust material color. |
| 01:06–01:39 | Put a cube over the part of the landscape that needs fog. Connect `Principled Volume` output **Volume** to `Material Output` input **Volume**. Tune **Density** and **Color** from the shot camera. Compare how much of the landscape is still readable under the selected engine and lighting. |
| 01:39–02:26 | Feed `Texture Coordinate` **Object** through `Mapping` to `Noise Texture` **Vector**. At 02:07 **Fac** enters `Color Ramp` **Fac**, then ramp **Color** enters `Principled Volume` **Density**. The visible 3D noise values are **Scale 5**, **Detail 2**, **Roughness 0.5**. The instructor describes a `#frame/100` driver on mapping **Location X**. At 02:24 inspect the haze around the tractor. |
| 02:27–03:19 | Add compositor `Glare` to the render image for a glow around bright areas, and enable viewport compositing to preview it. At 02:37 the compositor paths are visible. Tune volumetric render quality for the final shot while watching the performance cost during playback. |
| 03:20–03:44 | Change the Shader Editor context to **World**. Apply a volume shader to the world output's **Volume** input when fog should extend through the whole scene. Increase density cautiously and compare against a distant landmark. |
| 03:45–04:27 | The alternative cube shader mixes `Emission` and `Transparent BSDF`. At 04:18 a 4D `Noise Texture` drives a constant `Color Ramp`. Its **Color** drives `Mix Shader` **Factor**. Emission occupies the upper **Shader** input, transparency the lower input. The mix goes into `Material Output` **Volume**. The frame shows emission **Strength 0.020** and ramp **Pos 0.771**. |

### Read the alternate Geometry Nodes cloud example (00:51–01:06)

1. Trace the visible downstream chain in the separate Suzanne example from Instance on Points through Realize Instances, Mesh to Points, and Points to Volume to Group Output.
2. Inspect the displayed conversion settings. The narration defers construction to the Geometry Nodes chapter and then mentions free and paid cloud resources. The upstream inputs and resource addresses are unavailable in the evidence.

### Remap the noise into a localized density mask (01:58–02:14)

1. Insert Color Ramp into the density path. Connect Noise Texture Fac → Color Ramp Fac and Color Ramp Color → Principled Volume Density. Keep Principled Volume Volume → Material Output Volume.
2. Use Texture Coordinate Object → Mapping Vector → Noise Texture Vector. Set Mapping to Point. The graph close-up shows Location X 0.55 m, Y 0.25 m, Z 0 m, Rotation 0° on all axes, and Scale 1.000 on all axes. The purple X field's control source is outside this view.
3. Set Noise Texture to 4D and use W 1.650, Scale 0.870, Detail 15.000, Roughness 0.620, and Distortion 0.000 for this shown state. Set Color Ramp to RGB and Linear, with the black stop at Pos 0.476 and the white stop just to its right. The white stop's exact Pos is unspecified.
4. Keep the pale blue Principled Volume Color. In another scene, adjust ramp spacing and cube placement against an unobstructed camera view.

**Companion and handoff.** The local cloud-generator companion `ProceduralCloudscapev0.2.blend` contains `ProceduralCloudscape_v0.2` and `Mist` node groups. The instructor mentions generator resources around 01:00. No handoff of that generator or of lesson 29's `Cloud_fx.blend` material is established for Suzanne's Mesh to Volume exercise or the village fog graph. The landscape also retains the painted-sky setup. At 02:12 the Image Editor identifies `cloud_2.png` and the Outliner lists `cloud_2.001`, both identified in the distant-cloud exercise. The saved revision remains unverified.

**Production decision.** Mesh voxel resolution and displacement affect cloud shape. Bounds, density, light, render engine and sample quality affect fog. The emission alternative needs a separate check against the desired light interaction. These are candidate approaches, with transfer and performance on another scene still to be measured.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
