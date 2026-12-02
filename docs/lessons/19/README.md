# Lesson 19 · Light a stylized vehicle and make its headlights glow

**Original and starting point.** B471 English `19.mp4` uses a van, a receiving ground plane and existing vehicle materials. At 01:20 in `append_test.blend`, `Texture Coordinate` → `Mapping` drives the `Vector` input of the environment image `HDR_110_Tunnel_Env.hdr`. Its `Color` feeds `Background` → `World Output` / `Surface`. The visible `Strength` is 1.770. The earlier spoken 1.2–1.5 range at 00:45–00:55 describes the instructor's usual adjustment.

**Candidate method.** Compare the world light with a local spotlight (02:00) and the lamp texture at 02:25. Two side-window triangles receive a separate emissive material at 02:45. At 03:00 the headlamps glow on the textured van. A light brightens the ground, while the headlight material and the compositing example control how the lamps themselves appear. At 03:07 the instructor calls for `Glare` in `Bloom` mode. Treat the world image, lamp material and light settings as inputs to choose for the target shot. The van mapped in [lesson 18](../18/README.md) at 04:24 and lit here at 01:20 appears in the same named `append_test.blend` project. The exact save revision remains unverified. [Method evidence and handoffs](../materials-projection-and-paint.md)

Use an editable van and ground plane to compare solid and image-based World lighting, four light types, a Cycles Spot image projection, face-level emission, and viewport glow.

Original frame at 185.000 s.

The cover shows the textured blue van from a front three-quarter angle with warm white headlamps and amber lamps. It captures the lamp appearance before the compositor controls are shown. The closing viewport shows a similar warm halo with Viewport Shading → Compositor set to Always. The visible compositor example uses Streaks, and the English narration calls for Bloom. The closing viewport leaves the Glare mode outside the frame.

## You will need

The original Eevee lighting, legacy Bloom, and window-material examples show Blender 3.6.0. The Cycles projector and closing compositor examples show Blender 4.5.2 LTS. Recommendation. In your version, check the light shadow controls, the Principled BSDF Emission controls, light shader node support in Cycles, and the compositor output and viewport controls before following the corresponding segment. Enable Node Wrangler to use the narrated Ctrl+T shortcut, or use the manual node connections in step 5.

Starting scene: You can read this study note without any additional files. To follow the exercises, open a working copy of an editable scene with a textured subject and a ground plane. The lesson begins in append_test.blend with an already textured blue van, lit front lamps, a pale plane, a Sun, and a solid-color World active in the rendered Shading viewport. The local-light exercise cuts to a separate van project. The Cycles projector insert and the closing Eevee compositor views also use separate project states, so carry over only the setup described at each transition. Matching the demonstration requires the original van projects (distribution unverified) or an equivalent editable van with its UVs, textures, and lamp materials, the local environment image HDR_110_Tunnel_Env.hdr, and the projector image emotions_face.psd. HDR_110_Tunnel_Bg.jpg is the panorama preview shown in the lesson. The closing lamp exercise uses the van's existing emit.jpg lamp map. Recommendation. For practice, use a comparable mesh with selectable faces, a local equirectangular HDRI, a recognizable projector image, and either a UV-matched lamp emission map or dedicated emissive lamp faces.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Initial solid World comparisons | Cool blue-gray, Strength 3.590, with unreadable color channels. Green HSV uses Hue 0.438, Saturation 0.649, Value 0.469, Alpha 1.000 and Strength 3.590. Dim neutral HSV uses Hue 0.000, Saturation 0.000, Value 0.051, Alpha 1.000 and Strength 1.000. |
| Cool World and tunnel HDRI | Solid World Strength moves from 2.200 to 1.770. HDR_110_Tunnel_Env.hdr uses Linear and Equirectangular with Background Strength 1.770. Mapping uses Point, zero Location and Rotation, and Scale 1.000 on all axes. |
| Point placement | The recorded offsets are live move deltas. The settled position, output, and radius are unspecified. |
| Sun in Blender 3.6.0 | Strength 1.000, Angle 0.526°, Shadow enabled with Bias 1.000, and Contact Shadows enabled with Distance 0.2 m, Bias 0.030, and Thickness 0.2 m. |
| Plain Spot in Blender 3.6.0 | Power 10 W, Radius 0.41 m, Spot Shape Size 45° and Blend 0.150. Shadow enabled and Contact Shadows unchecked. |
| Cycles Spot projector | emotions_face.psd. Emission Strength starts at 1.000 and reaches 4.300 in the projection view. |
| Area in Blender 3.6.0 | Power 10 W, Shape Square, Size 1 m. Shadow enabled and Contact Shadows unchecked. |
| Two-window material | Slot 2 Material uses a white-looking Emission swatch and Emission Strength 5.800 after assignment. The caption calls for black Base Color. The visible swatch is light. |
| Glow and viewport | Eevee Bloom is checked in Blender 3.6.0. The Blender 4.5.2 LTS compositor snapshot shows Glare set to Streaks at Medium quality. The narration calls for Bloom. The closing viewport uses Compositor → Always and Render Pass → Combined. |

## 1. Compare cool, green, and dim neutral World lighting (00:00–00:15)

1. In the rendered Shading viewport, find World Properties → Surface → Background. Compare the starting cool blue-gray Color with the green Color at the same Strength of 3.590.
2. Use the green picker values for the second view. Set Hue to 0.438, Saturation to 0.649, Value to 0.469, and Alpha to 1.000 in HSV.
3. For the dim neutral comparison, set Hue and Saturation to 0.000, Value to 0.051, Alpha to 1.000, and Strength to 1.000.

Original frame at 10.000 s.

A green World colors the van and ground while Background Strength reads 3.590.

The cool and green views compare World Color at the same displayed Strength. Both Color and Strength change for the dim neutral view.

Expected result: The van and ground take on a green cast in the second view. The neutral view is much dimmer, with the front lamps and bright window shapes still visible.

Recommendation. Keep the view fixed and change one control at a time if you want to judge Color and Strength separately on your scene.

## 2. Read a panorama as a lighting environment (00:15–00:49)

1. Inspect HDR_110_Tunnel_Bg.jpg. Use its bright openings and dark interior to predict where the matching HDRI might light the subject.
2. Use the narration's Google Maps analogy to imagine looking around from one fixed point in a seamless panorama. The narration describes making or downloading an HDRI.
3. Review the outdoor HDR 041 Path (free) example. Recommendation. For your own scene, choose a local equirectangular HDRI with bright regions and colors suited to the subject.

Original frame at 20.000 s.

The tunnel preview shows bright openings and darker areas in the panorama.

The preview JPEG illustrates the surroundings. The matching .hdr file supplies the lighting image for the World graph later in the lesson.

Expected result: You can identify the bright regions in the panorama and distinguish the preview JPEG from the HDR file used in Blender.

Recommendation. When choosing an environment image, check the format and projection before loading it into Environment Texture.

## 3. Return to a muted cool World and adjust its Strength (00:49–01:02)

1. In append_test.blend, use a muted cool blue-gray solid World Color. Match the swatch by eye because the exact channels are unreadable.
2. Compare the displayed Strength of 2.200 with the later value of 1.770. Keep 1.770 for the upcoming HDRI comparison. The caption offers 1.2 and 1.5 as suggested adjustments.
3. Recommendation. On another asset, choose Strength while watching the subject, ground, and shadow in Rendered view.

Original frame at 62.000 s.

The muted cool World lights the van and plane at Strength 1.770.

This gives you a solid-color reference before replacing the Background Color input with an environment image.

Expected result: The body and pale ground show a cool cast and a visible shadow. World Properties displays Strength 1.770.

Recommendation. If the subject is dim after a change, adjust Strength with the same Color and viewpoint so you can judge the effect.

## 4. Open the World shader graph (01:02–01:10)

1. In the lower Shader Editor, open the shader-type selector and switch from Object to World.
2. Find Background and World Output. Keep the Background output on Background connected to the Surface input on World Output.

Original frame at 69.000 s.

The World Shader Editor shows Background connected to World Output at Strength 1.770.

The World context exposes the environment shader while the existing solid Background continues to light the scene.

Expected result: The editor header reads World, the Background link reaches Surface, and the viewport keeps its cool solid background.

Recommendation. If material nodes are still visible, check the shader-type selector in the Shader Editor header.

## 5. Build the Environment Texture coordinate branch (01:10–01:15)

1. With the pointer over the World Shader Editor, use Shift+A → Texture → Environment Texture.
2. Add Texture Coordinate and Mapping. Connect Texture Coordinate Generated to Mapping Vector, then Mapping Vector to Environment Texture Vector. Recommendation. Use Node Wrangler's narrated Ctrl+T shortcut with Environment Texture selected, or make the same links manually.
3. Use Point for the Mapping type. Leave Location at 0 m, Rotation at 0°, and Scale at 1.000 on all three axes. Use Linear and Equirectangular on Environment Texture.

Original frame at 75.000 s.

Texture Coordinate and Mapping feed the empty Environment Texture while the solid Background remains active.

Mapping gives you a place to adjust the panorama's orientation when you test a different image or scene.

Expected result: The vector links are visible and the view stays cool blue-gray while Environment Texture Color is disconnected.

Recommendation. If the shortcut produces a different connection, use the visible Generated and Vector sockets to match the branch manually.

## 6. Load the tunnel HDRI into the World (01:15–01:21)

1. Connect Environment Texture Color to Background Color. Keep Background connected to World Output Surface and Strength at 1.770.
2. Use Open on Environment Texture and load HDR_110_Tunnel_Env.hdr.
3. Recommendation. For a different panorama, test Mapping Rotation around Z and revisit Background Strength after choosing the orientation.

Original frame at 80.000 s.

The loaded tunnel image feeds Background Color, with the van and pale plane visible against a dark surround.

Once the image supplies Background Color, the panorama drives the World lighting. The bright magenta state in the preceding frame occurs while the connected texture is still empty.

Expected result: The temporary magenta appearance clears. The filename and complete World node chain are visible, and the surround becomes dark.

Recommendation. If the view stays magenta, check whether the file is assigned and accessible from the project.

## 7. Add a Point light in the separate van project (01:21–01:31)

1. Open the separate van project for the light-object exercises, or use a working scene with a comparable subject and floor. The demonstration begins this comparison with a dim van, pale ground, and a checkerboard surround.
2. In the 3D Viewport, use Shift+A → Light → Point. Place the light near the subject where you can see its effect on both the body and ground.
3. Recommendation. Choose a color, output level, and radius for your scene scale. The demonstration leaves these values and the initial absolute position unspecified.

Original frame at 90.000 s.

The selected Point creates a bright hotspot near the van roof and lights the adjacent ground.

The concentrated response provides a reference for the next move. The visual comparison starts in a different project state from the tunnel World example.

Expected result: Point is active and a localized highlight and ground illumination appear near the van.

Recommendation. If you see little change, move Point closer to the subject or raise its output while watching the rendered view.

## 8. Move Point and watch the illumination shift (01:31–01:34)

1. Move the selected Point while watching the roof highlight, the lit ground, and the shadow.
2. Use the displayed movement as a visual reference. At 92 seconds the live offset is Dx -0.1498 m, Dy -0.06826 m, Dz 0.08818 m, with a total of 0.1867 m. Choose the settled position for your own scene.

Original frame at 92.000 s.

Point moves while the roof highlight and ground illumination shift.

The overlay measures the current drag. The source leaves the settled location unspecified.

Expected result: The hotspot moves on the van and the strongest illumination shifts on the ground.

Recommendation. Keep the viewpoint fixed and use a small move if you want to see the lighting change clearly.

## 9. Orient Sun for directional highlights and shadows (01:35–01:47)

1. In Add → Light, locate Sun below Point. For a practice scene, add Sun if needed, select it, and orient it while watching which way the van's shadow falls.
2. Use the Blender 3.6.0 Light properties as a reference. Sun shows Strength 1.000 and Angle 0.526°. Shadow and Contact Shadows are checked. Contact Shadows shows Distance 0.2 m, Bias 0.030, and Thickness 0.2 m.
3. Recommendation. Choose a direction for your own scene by checking the full shadow on the plane and the contact area near the tires. Look for the corresponding shadow controls in your Blender version.

Original frame at 105.000 s.

The selected Sun shows its light and shadow controls beside the directional ground shadow.

The transition shows Point and Sun together while Point is moving. The next view selects Sun and Point is absent from the visible Outliner entries. Its later state is unresolved. The Sun guide also changes direction before the final shadow comparison, so the independent effect of Contact Shadows is unresolved.

Expected result: The van has directional highlights and a defined shadow across the receiving plane. Sun is selected so you can inspect its controls.

Recommendation. If the shadow falls in the wrong direction, rotate Sun while observing the plane. Exact Sun rotation is unspecified.

## 10. Aim a Spot light and shape its footprint (01:47–01:59)

1. Use Add → Light → Spot. Aim the cone at the ground near the front of the Sun-lit van.
2. Use Radius, then Spot Shape → Size and Blend to compare emitter size, cone coverage, and edge transition. The shown Spot uses Radius 0.41 m, Size 45°, and Blend 0.150 at Power 10 W.
3. Recommendation. Choose the light location and aim for your own floor area. The exact transforms are unspecified.

Original frame at 115.000 s.

A selected Spot creates an oval pool in front of the van, with Spot Shape controls visible.

A plain pool is the reference for the image projection in the next example.

Expected result: A distinct pool appears on the floor with a visible edge transition.

Recommendation. If the pool misses the plane, adjust the Spot's aim before tuning Size and Blend.

## 11. Project an image through the Spot in Cycles (01:59–02:16)

1. Continue in the Blender 4.5.2 LTS Cycles setup with a Spot aimed at a plane. Select Spot, open the Shader Editor in Object context for the light, enable Use Nodes, and add Image Texture. Load emotions_face.psd if you have the original, or choose a recognizable substitute.
2. Connect Image Texture Color to Emission Color. Keep Emission connected from its Emission output to Light Output Surface. Leave the image's Vector input unconnected to match the visible graph.
3. Raise Emission Strength from the initial 1.000 toward the shown 4.300 and inspect the plane from above. Recommendation. Tune the aim and brightness for your image and scene.

Original frame at 135.000 s.

A yellow face appears on the plane beside the van, with the Spot shader at Emission Strength 4.300.

The image modulates the light through Emission Color. The clip shows an in-progress move, and the settled light transform remains unspecified.

Expected result: The former plain pool contains a recognizable image wherever the Spot reaches the receiving plane.

Recommendation. If the pool stays plain, check the Cycles engine, the active Spot shader, and the Color link. If the image is clipped, check the aim and placement.

## 12. Compare illumination from a square Area light (02:16–02:23)

1. Return to the Blender 3.6.0 light comparison with the van and plane. Add an Area light and aim its emitting side at the subject and ground.
2. Use Shape Square, Size 1 m, and Power 10 W as the displayed reference. Choose placement and output for your own scene scale.

Original frame at 140.000 s.

The square Area is selected while Spot, Spot.001, and Sun remain listed in the scene.

The visible result combines multiple lights. The Area's exact transform and its isolated contribution are unspecified.

Expected result: You can inspect light on the van and plane with the square emitter in place.

Recommendation. Toggle or isolate Area while keeping the view fixed to judge its individual contribution.

## 13. Inspect the lamp map and create a material for selected faces (02:23–02:38)

1. Inspect the existing van shader. In the close-up, emit.jpg Color feeds the Principled BSDF socket labeled Emission. The round headlamps and amber lamps show where the lamp map contributes.
2. For the separate window exercise in append_test.blend, select the editable Plane.018 mesh. Enter Edit Mode, keep zuk.001 in Slot 1, add Slot 2, and use New to create Material. Use Principled BSDF with BSDF connected to Material Output Surface.
3. Set a bright Emission color. Use the white-looking swatch and Emission Strength 1.000 as the initial references. To follow the narration, set Base Color to black. The visible material snapshot shows a light Base Color swatch.

Original frame at 155.000 s.

The new Slot 2 material has a Principled BSDF, a white-looking Emission swatch, and Emission Strength 1.000.

The extra material lets you assign emission to selected window faces while keeping the van's existing material on the rest of the mesh.

Expected result: Slot 2 contains a new node-based material and the original material is still in Slot 1. The new Principled BSDF feeds Material Output Surface.

Recommendation. Check the active slot before editing the new shader. Inspect Base Color explicitly if you are following the narrated black setting.

## 14. Assign the emissive material to two window triangles (02:38–02:48)

1. In Edit Mode, use face selection to pick the lower triangles of two neighboring side windows. On a substitute mesh, choose two comparable faces.
2. Activate Slot 2 Material and click Assign. Use Emission Strength 5.800 as the reference for this exercise.
3. Return to Object Mode to inspect the assignment.

Original frame at 165.000 s.

Two lower window triangles glow, with Slot 2 Material active at Emission Strength 5.800.

Assign applies the active material slot to the selected faces. The 160-second view has Slot 1 active, so its Emission Strength 1.000 belongs to zuk.001.

Expected result: Two distinct triangles brighten and the surrounding glass and body retain their existing textures.

Recommendation. If a whole window brightens, review the face selection and active slot before assigning again.

## 15. Enable Eevee Bloom in Blender 3.6.0 (02:48–02:52)

1. In the window exercise, use Eevee in Blender 3.6.0. Under Render Properties, enable Bloom.
2. Inspect the bright window triangles with the face material still at Emission Strength 5.800.

Original frame at 170.000 s.

Eevee Bloom is checked in Blender 3.6.0 while the two emissive window triangles are visible.

This is the original Eevee render setting demonstrated on the window material. The lesson later shows a compositor setup in Blender 4.5.2 LTS.

Expected result: Bloom is visibly checked and both emissive triangles remain bright in the rendered view.

Recommendation. If your version has a different Eevee interface, use the later compositor exercise as the next reference for glow.

## 16. Inspect the mapped headlamps and amber lamps (02:52–03:06)

1. Return to the textured van project in Blender 4.5.2 LTS. Select Plane.018 and inspect zuk. Follow emit.jpg Color into Color within the Principled BSDF Emission section.
2. Compare the near-frontal and front three-quarter views. Look for bright headlamp cores, smaller amber lamps, readable painted panels, and a soft glow around the headlamps.
3. Recommendation. On another mesh, tune emission by watching the lamp cores and nearby body detail together. The small Strength field in the original zuk view is too soft to use as an exact target.

Original frame at 180.000 s.

The near-frontal view shows two bright white headlamp cores, two lower amber lamps, and diffuse headlamp glow.

The closing van has an existing image-driven lamp material. The separate window faces were an exercise in material assignment.

Expected result: The two round headlamps and lower amber lamps are distinct, and the textured grille and body remain readable.

Recommendation. If the wrong regions brighten on a substitute van, check the UV alignment and the connection from the lamp map to Emission Color.

## 17. Route the scene through Glare in the Compositor (03:06–03:12)

1. In the Blender 4.5.2 LTS Compositing workspace, enable Use Nodes. Connect Render Layers Image to Glare Image.
2. Route Glare Image to Composite Image. To match the visible Viewer branch, route the same Image output through a reroute to both Composite Image and Viewer Image.
3. Choose Bloom to follow the English narration. Use the Streaks values only if you want to reproduce the visible compositor snapshot. Recommendation. Tune the controls for the selected mode while watching the lamp glow.

Original frame at 190.000 s.

Render Layers feeds Glare in Streaks mode, and the processed Image branches to Composite and Viewer.

The compositor processes the rendered image after the lamp material creates the bright areas. The narration calls for Bloom and the visible dropdown reads Streaks. The captioned Bloom selection cannot be confirmed from the reviewed frames.

Expected result: Glare's processed Image reaches Composite and Viewer. If following the narrated exercise, select Bloom before evaluating the halo.

Recommendation. If the graph has no visible effect, confirm that Composite receives Glare's Image output and enable the viewport compositor in the next step.

## 18. Show the compositor in the rendered viewport (03:12–03:13)

1. Return to the rendered 3D Viewport and open the Viewport Shading popover.
2. Under Compositor, choose Always. Keep Scene Lights and Scene World checked and Render Pass set to Combined for the shown comparison.
3. Inspect the headlamps and amber lamps from a front three-quarter view.

Original frame at 193.490 s.

Viewport Shading shows Compositor set to Always beside the warm headlamp bloom visible on the van.

The final view confirms that the viewport compositor is enabled. Its popover leaves the Glare mode outside the frame.

Expected result: Always is selected and the warm headlamp cores and halos are distinct, with the amber lamps still readable.

Recommendation. If the effect is missing, check Rendered shading, the Compositor setting, and the Glare connection. Inspect the mode in the Compositor if you are following the narrated Bloom setup.

## Finishing the lesson

Review the exercises in order. The World supplies the scene-wide environment, Point, Sun, Spot, and Area demonstrate different illumination patterns, and the Cycles Spot projects an image onto a receiving plane. The two-window exercise assigns emission to selected faces, while the textured van uses a lamp map and the compositor processes the resulting image. Recommendation. Save a working copy of each setup you want to revisit and keep its external image files available. Source attribution is B471 English original, lesson 19.

Source: B471 English original, lesson 19 (local original)

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
