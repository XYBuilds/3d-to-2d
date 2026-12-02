# Checking lesson 25 against the English original

The B471 root-level `25.mp4` is 1728 × 1080 at 24 fps. FFprobe reports 2,453 video frames, a 102.237460 s audio stream and a 102.238 s container. Frame numbers below are zero-based and relative to this file. The interface identifies Blender 3.6.0 and `Shaders_style_2.blend`. The following checks use frames decoded again from the original after the English ASR was produced.

| Time / frame | Source check |
| --- | --- |
| 00:14 / 336 | The Shading workspace contains multiple shader samples. Later, the object named `leaf` and the material named `leafs` identify the pink-purple sample. |
| 00:24 / 576 | Follow `Principled BSDF` (`BSDF`) → `Shader to RGB` (`Shader`). Its `Color` output enters `Color Ramp` (`Fac`). The ramp shows `B-Spline` and the selected stop's `Pos` is 0.329. The ramp's `Color` enters `Overlay` (`Color1`), whose `Fac` is 0.500. The source subtitles compress the spellings of both blue nodes. Their visible UI titles determine the spelling here. |
| 00:28 / 672 | In the base-color branch, `Mapping` feeds both `Gradient Texture` and `Voronoi Texture`. `Voronoi Texture` (`Distance`) goes to `Mix` (`Color1`), and `Gradient Texture` (`Color`) goes to `Mix` (`Color2`). The `Mix` output `Color` drives `Principled BSDF` (`Base Color`). This `Voronoi Texture` shows `Scale` 607.600 and `Euclidean`. |
| 00:35 and 00:38 / 840 and 912 | The group frame is labeled `Normal`. Trace `Texture Coordinate` (`Generated`) → `Mapping` (`Vector`) → `Noise Texture` (`Vector`). `Geometry` (`Normal`) enters `Linear Light` (`Color1`), and `Noise Texture` (`Color`) enters `Color2`. `Linear Light` (`Color`) drives `Voronoi Texture` (`Vector`). Follow its purple `Position` wire to `Principled BSDF` (`Normal`). |
| 00:35 and 00:38 / 840 and 912 | The normal branch shows `Noise Texture` in `3D` with `Scale` 4.700, `Detail` 15.000 and `Distortion` 0.000. Its field between Detail and Distortion displays 0.500. `Linear Light` has `Fac` 0.942 and an unchecked `Clamp`. The second `Voronoi Texture` shows `4D`, `F1`, `Minkowski`, `W` −0.100, `Scale` 2.300 and `Exponent` 0.500. The last field reads 1.000 but the full field label is clipped. |
| 00:41–00:50 / 984–1200 | Material Properties shows `Geometry` output `Position` as the surface at 00:41 and `Linear Light` at 00:45. The latter lists the geometry normal and noise as its two inputs. At 00:38 the enlarged graph shows the wire to the production normal socket. |
| 00:50–00:59 / 1200–1416 | The English narration describes combining the geometry output and noise with a color mix in linear-light mode. The group at 00:38 provides the actual on-screen label `Linear Light` and the two sockets. |
| 00:59–01:05 / 1416–1560 | The narrator identifies streaking and roughness at the light/shadow boundary. At 01:04 the pink-purple `leaf` sample is centered and the material is `leafs`. At this instant Material Properties still displays `Mix` as `Surface`. The sphere illustrates the narration over a color preview. A before/after with the complete shader is needed to isolate the normal branch's effect. |
| 01:05–01:42 / 1560–2452 | The lesson then describes brush-stroke textures, erasing selected marks with masks in Texture Paint, and other paintable emission examples. These are further options in the library. They do not establish a value for widening the dark band. |

For an independent check, extract a still by seeking to the listed timestamp, for example:

```sh
ffmpeg -ss 00:00:38.000 -i "/private/B471/25.mp4" -frames:v 1 check-0038.png
```

The values above describe the recorded sphere under the instructor's lighting. Transferring the branch requires the user's intended object and material, coordinate choice, shader compatibility, palette and lighting. Isolating a dark-width adjustment requires a fixed camera, light and normal pattern and a separate comparison of ramp positions on the target object.

## Corrections made after checking the generated note

| Point reviewed | Correction in the study note | Recheck |
| --- | --- | --- |
| Starting asset | The generated note asks the reader to look in the supplied `start.blend` for the gallery. The replay fixture is the project's neutral sphere. The instructor has `Shaders_style_2.blend` open. The study note identifies the separate starting states. | Reopened the 00:38 title bar, checked the gallery at 00:14 and compared the staged asset digest with the prototype fixture. |
| Normal-branch parameters | Added the normal Voronoi's visible `W` −0.100 alongside `Scale` 2.300. Kept the base-color Voronoi's `Scale` 607.600 in its own row. Recorded partially clipped controls by value and location. | Matched the numeric fields and outgoing `Position` cable at 00:35 and 00:38, then the base-color texture's `Distance` cable at 00:28. |
| Boundary and dark width | The generated note includes the pink preview in its painted-color section. The study note links the spoken transition description to the earlier normal graph, identifies the preview state and makes a separate dark-width experiment explicit. | Checked the English narration over 00:50–01:05 and the material's current `Surface` at 01:04. The original supplies one selected ramp-stop value at 00:24. |
| Names in the English transcript | The ASR misheard several node names in the cue at 00:18.28. The study note uses the visible titles `Principled BSDF`, `Shader to RGB` and `Color Ramp`. | Read each node header and the two socket pairs at 00:24. |
