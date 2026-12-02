# Lesson 30 · Windblown leaf cards and interactive grass

The first exercise in the B471 English original `30.mp4` emits textured leaf cards. The second grows grass from a ground mesh, gives it graphic light and shadow, and lets a moving sphere push it aside. The emitter and grass use separate particle systems and scenes.

**Starting state.** Prepare an emitter plane and a collection of alpha-textured leaf meshes. Use a local origin near each airborne leaf's center. For grass, start with a separate ground mesh, lights and access to the Hair particle system shown. Grass clumps to be instanced need an origin at their base. At 01:45 the leaf example's title bar reads `field_animation.blend`. The grass example at 03:39 and 08:00 reads `Grass.blend`. The latter is a distributed chapter companion.

## Follow the original

| Time | Operation and check |
| --- | --- |
| 00:25–01:38 | If a large shot is slow to simulate, work in a lighter scene and bring the tested emitter back to the shot. Set **Number**, emission frame range and **Lifetime**. Play from the beginning to watch particles appear before assigning leaf geometry. |
| 01:38–03:18 | Group several leaf cards and make the particle render type **Collection**. At 01:45 the cards are visible together. Set their origins to geometry, then change rotation, normal velocity and gravity influence. At 02:20 the caption gives **Normal 1.7**. Add Wind and Turbulence and point wind in the flight direction. Compare with the illustrated wind-farm shot at 03:16. |
| 03:20–04:27 | In the separate grass scene add a Hair system to the ground plane. Adjust count and strand length. The instructor suggests starting at or below 1000 hairs. Switch the curve shape to **Strip** and use **Simple** children. At 04:07 the instructor calls for display and render child counts of **7**. Check density at the actual field size. |
| 04:27–06:04 | Give the grass a light and a shadow reference. Feed brighter and darker versions of the ground color through a mix into emission. Use a shading branch with `Diffuse BSDF`, `Shader to RGB` and a constant `Color Ramp` for a sharp division. At 05:46 the field around Suzanne shows light grass and a hard-edged dark area. Animate wind variation with the narrated `#frame/100` on the turbulence Y location. |
| 06:04–07:49 | Create a vertex group and assign it to particle **Density**. Use Weight Paint to control where grass grows. Add a second particle system to instance other plants as objects. The narration at 07:16 uses 100 for the added clumps. Set their origin at the base, then inspect orientation, scale and scale randomness. |
| 07:50–08:36 | Enable **Hair Dynamics** and add **Collision** to the sphere. Move the sphere through the blades during playback. At 08:00 the sphere is beside the patch. At 08:21 it overlaps the grass and a darker, flattened region follows its path. Test again where the density weight fades out. |

### Vary leaf orientation, increase launch speed, and reduce gravity (02:20–02:40)

1. Enable Rotation and choose Velocity / Hair for Orientation Axis. Set the Rotation panel's Randomize to 1.000. Keep Phase and Randomize Phase at 0.000.
2. In Velocity, set Normal to 1.7 m/s and leave the separate Randomize at 0.000. In Field Weights, reduce Gravity from 1.000 to 0.217.
3. Replay and look for varied angles and a longer drift near the emitter.

### Use a Constant Color Ramp to switch between light and shadow (05:08–05:36)

1. Connect Mix Result to Emission Color and keep Emission connected to Material Output Surface. Add Normal, Diffuse BSDF, Shader to RGB, and Color Ramp as the lighting branch.
2. Connect Normal output on Normal to Diffuse BSDF Normal, Diffuse BSDF BSDF to Shader to RGB Shader, and Shader to RGB Color to Color Ramp Fac.
3. Set the Color Ramp interpolation to Constant. Use black at Pos 0.000 and white at Pos 0.556 for the demonstrated threshold. Connect Color Ramp Color to Mix Factor with shadow on A and light on B.
4. Inspect the lit and shaded grass under Suzanne. The shadow Value is 0.830 in the 05:20 view and is revisited later. Test the threshold and the two brightness values against your own texture and lighting.

**Companion check.** In `Grass.blend` the object `Grass` has two Hair systems, `Grass_1` and `Grass_2`. On `Grass`, the saved `Grass_1` uses 1000 path hairs and density group `Group`. The saved `Grass_2` renders 100 instances of `grass_8`. Hair Dynamics is enabled on both. The `Turbulence` object has the `frame/100` driver on Y location, and `Sphere` and `Sphere.001` both have Collision modifiers. In the separate system on `Plane` the taller layer uses 200 instances of `grass_4`. Match the emitter before comparing counts with the later footage. At 06:36 the original shows the density-painted area in the viewport. These are useful starting points for the hair exercise. A separate distributed `field_animation.blend` was not identified.

**Production decision.** The two candidates have different controls. For airborne leaves, choose leaf collection, lifetime, scale, gravity and force direction for the shot. For interactive grass, establish mesh scale, density group, clump pivots, dynamics and collision before evaluating appearance. The chapter's counts and velocity are example values. [Lesson 41](../41/README.md) scatters grass with Geometry Nodes and uses proximity and raycast fields to clear it around a collider.

[Chapter 4 task guide](../procedural-materials-and-effects.md) · [Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
