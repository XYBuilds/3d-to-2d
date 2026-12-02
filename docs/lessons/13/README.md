# Lesson 13 · Build a tractor from a painted reference

Follow the tractor build from a proportion reference through the cab, body, wheels, and driver controls. Finish by fitting a tinted front windshield and checking that the steering wheel and scenery are visible through it.

**Source evidence.** B471 English original `13.mp4` is a visual demonstration. English ASR recovered one isolated word at 00:06.54–00:08.54, which establishes no instruction. The geometry, operator panels, material values and results below come from the visible frames.

**Two candidate methods.** For the vehicle blockout, compare the painted three-quarter view with the cab silhouette at 00:17, the paired front wheels at 02:30 and the larger rear wheel and tread at 04:50. The viewport’s orthographic direction does not turn the painted illustration into a side elevation. For a tinted windshield with a visible interior, compare the shader at 07:25 with the close inspection at 07:30. Assess each effect on a different model before adopting its values.

**Cross-lesson evidence.** At 04:50 of lesson 12 the same `Village_road.blend` shows the colored tractor and a separate pale cab. Lesson 13 shows the build in more detail. The training sequence does not establish a particular saved mesh as a prerequisite. Lessons 15–16 revisit the landscape for layer assembly and camera motion. [Task lookup and handoff evidence](../modeling-and-layered-shots.md)

Original frame at 452.850 s.

The final front three-quarter viewport shows the pale tractor beside the colored comparison tractor in the countryside. The tinted front pane leaves the steering wheel visible. The exterior plate, bent cab-side pipe, rear fender, and raised chevron tread read clearly in the assembled view.

## You will need

The demonstration uses Blender 3.5.1. The material controls below retain the names visible in 3.5.1. When using another version, find its corresponding transmission and transparency controls and verify the pane against a visible background.

Starting scene: You will need Blender to practice. The study note itself requires no additional files. The demonstration opens in the private Village_road.blend project, with the colored treaktor mesh already visible behind its edit cage in Front Orthographic. Exact reproduction requires that project and its treaktor.png image. The original countryside and colored comparison tractor also come from that scene. A distributed copy of this exact working project remains unverified. If you have access to them, open a working copy and check that the image resolves. Recommendation for a substitute scene. Start with an empty modeling area, import your own tractor image with a readable cab, hood, and wheel profile, and leave space beside it for the editable model. Choose the scale and proportions for that image. A recognizable backdrop will help you judge the windshield later.



## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Cab outline slides | Edge Slide Factor 0.545 at 20 s and Vertex Slide Factor 0.590 at 25 s. |
| Front-wheel end and lower profile | Inset Faces Thickness 0.08121 m and Depth 0 m at 120 s. Live Smooth proportional scale 0.6644 with Proportional size 0.02 at 130 s. |
| Wheel, axle, and fender Mirror | Axis Z and Merge 0.001 m on Cylinder, Cylinder.001, Cylinder.002, and Cylinder.003 at their respective checkpoints. Check the local axis and origin on a substitute model. |
| Hood Mirror and center edge | At 198.5 s, Axis X with Clipping and Merge enabled, Merge 0.134 m, and Edge Slide Factor 0.353. Test the merge distance at your own scale. |
| Rear-wheel extrusion | At 224 s, Extrude Region and Move shows Move Z −0.009692 m in Normal orientation. |
| Rear-tread selection and relief | Checker Deselect shows Deselected 1, Selected 1, and Offset 0 at 288.5 s. A live normal move shows 0.000835 m at 290 s. At 293.5 s, the last extrusion shows zero travel and a separate live scale shows 1.0276. |
| Rear-tread Bevel | At 300 s, Affect Edges, Width Type Offset, Width 0.0356 m, Segments 2, Shape 0.500. Check groove width and fender clearance on your own tire. |
| Pipe and steering rim primitives | At 325 s, Add Cylinder shows Vertices 32, Radius 0.001 m, and Depth 2 m. At 365 s, Add Torus shows Major Segments 12, Major Radius 1 m, and Minor Radius 0.14 m. The Minor Segments field shows 6 while being edited. These are creation readings. |
| Windshield material | Material.001 links Principled BSDF output BSDF to Material Output input Surface. Blend Mode is Alpha Blend at 440 s. At 445 s, the visible node has a blue-violet Base Color, Roughness 0.000, Alpha 0.297, Transmission 1.000, and IOR 1.450. |

## 1. Read the tractor silhouette in the starting view (00:00–00:11)

1. In Front Orthographic, locate the pale roof, blue cab posts, brown hood, and small front wheels on the colored tractor. Use the roof and posts to judge the first cab edits.
2. Recommendation. With a substitute image, frame it so you can compare the roof angle, post lean, hood height, and wheel sizes from a single view.

Original frame at 10.000 s.

The colored tractor and its edit cage in Front Orthographic.

The colored tractor is already in the scene. Its three-quarter appearance is visible in Front Orthographic, so read its proportions from the image and check depth independently as you model.

Expected result: You can locate the roof edge and both sides of the window outline before shaping the cab.

Recommendation. Zoom out enough to see the roof and wheel placement together, then zoom back in for the cab edits.

## 2. Duplicate and slide geometry around the cab opening (00:12–00:31)

1. Follow the narrow duplicate along the near blue cab corner. Use the oblique view to read the Edge Slide, then return to Front Orthographic for the Vertex Slide.
2. Fit the upper member to the roof outline and retain the lean of the opposite post. Recommendation. Use the window silhouette to set the slide distances on your own geometry.

Original frame at 25.000 s.

The pale upper member and leaning upright after the visible Vertex Slide.

The sequence establishes a roof-edge member and the post profile in front of the colored reference. The supplied views leave the complete selections and intermediate topology uncertain.

Expected result: The upper member spans the window, and the left upright leans inward toward its foot.

Recommendation. Compare the two upright profiles in Front Orthographic if the opening looks skewed after the oblique edit.

## 3. Move the editable cab beside the colored reference (00:32–00:53)

1. In Object Mode, work with the separate cab mesh treaktor.002 and move it clear of the colored tractor. Compare the opening with the reference from the front.
2. Recommendation. If your cab faces still belong to the starting mesh, separate the working faces into their own object. Use a plain viewport appearance if the reference texture makes the edit edges difficult to read.

Original frame at 50.000 s.

The isolated white cab sits beside the still-visible colored tractor.

The cab is separately selectable by 33 s. The separation command and the material change between the visible states are uncertain.

Expected result: Both versions are visible, with enough space to read the white cab opening on its own.

Recommendation. Move the cab only as far as needed to compare it with the reference at the same zoom.

## 4. Give the roof depth and align the four cab posts (00:54–01:13)

1. Inspect the cab mesh obliquely in Edit Mode. Fit the roof across the cab depth and check the spacing of all four descending posts.
2. Return to Front Orthographic and adjust the window profile while keeping the roof silhouette and leaning front post. Recommendation. If you built a single side, duplicate its profile across the cab width and fit a roof between the sides as a way to reach the visible shape.

Original frame at 65.000 s.

The oblique edit view shows the shallow roof in depth and all four posts.

The oblique view establishes the developed cab topology. The method for making the far side and any thickness or bevel settings remain uncertain.

Expected result: Four posts are distinguishable in the oblique view, and the openings remain clear under the segmented roof.

Recommendation. If the far posts disappear behind the near posts, orbit before adjusting their spacing.

## 5. Shape a separate cube into the hood volume (01:14–01:31)

1. Use a separate Cube below the cab and resize it against the reference hood.
2. In Edit Mode, shape the upper breaks and inspect the volume obliquely. Orient the hood with the visible global Z rotation as a reference. Recommendation. Set the final angle by fit against the cab and preserve a distinct end face for the recess.

Original frame at 85.000 s.

The hood block shows its depth, upper break, and edge division in Edit Mode.

The Cube moves from a simple volume to a faceted hood. The method for adding the visible division and the final confirmed rotation remain uncertain.

Expected result: The hood reads as a box with an upper break and a distinct nose face from an oblique view.

Recommendation. If the upper profile looks flat, check the height of the upper corners and the edge division against the brown reference hood.

## 6. Recess the hood nose and fit it ahead of the cab (01:32–01:47)

1. Leave a narrow border around the end and set the interior face back. The visible recess uses Extrude Region and Move in Normal orientation. Recommendation. Use Inset Faces to establish the border when starting from a plain end face, then choose the recess depth by sight.
2. Position the hood beneath and ahead of the cab. Orbit to check the border, the connecting walls, and the setback face.

Original frame at 105.000 s.

The recessed white hood sits below and forward of the separate white cab.

A border and connecting walls make the recess readable in an oblique view. The earlier border-making operation and the exact normal travel are uncertain.

Expected result: The nose panel sits behind the rim, and the hood and cab are both legible from an oblique angle.

Recommendation. If the recess looks flat head-on, inspect it from the side and adjust the setback until the interior wall reads.

## 7. Place the first front wheel and inset its end (01:48–02:02)

1. Use a separate Cylinder next to the lower hood. Orient and size it as a short wheel, comparing its diameter and width to the small reference wheel.
2. In Edit Mode, use Inset Faces on the outer end to leave an annular band and a central face. Recommendation. Choose the thickness against your wheel so the outer band remains readable.

Original frame at 120.000 s.

The front-wheel end has an inset ring and center face beside the hood recess.

The inset defines a separate end profile. The original cylinder segment count, starting orientation, and any additional ring-forming edits are uncertain.

Expected result: The wheel is short along its axis, with a legible cap boundary and sidewall.

Recommendation. Orbit in Edit Mode and reduce the inset if it crowds the center face or leaves too little outer band.

## 8. Refine the lower front-wheel profile with proportional scaling (02:03–02:17)

1. In Front Orthographic wireframe, use vertex selection and narrow the selection to the bottom rows of the wheel.
2. Uniformly scale the selected rows with Smooth proportional editing. Watch the influence circle and the transition into the unselected rows, then inspect the result in solid shading.

Original frame at 130.000 s.

The lower wheel rows are selected during Smooth proportional scaling.

The localized selection lets the lower profile narrow while neighboring rows transition into it. The command used to reduce the selection is uncertain.

Expected result: The adjustment affects the bottom and neighboring rows while the upper wheel remains readable as a rounded profile.

Recommendation. Reduce the proportional influence if the upper part of the wheel changes more than intended.

## 9. Mirror the front wheel across the hood (02:18–02:30)

1. In Object Mode, add Mirror to Cylinder and inspect Axis. The first visible modifier state has X enabled and one distinguishable wheel silhouette.
2. Switch from X to Z as in the demonstration and check that a wheel appears across the hood. Recommendation. Test the origin and local axes on another model, then choose the axis that reflects across the tractor centerline.

Original frame at 150.000 s.

Only Z is enabled in Mirror and the two small wheels flank the hood.

The working axis depends on the object's local orientation. With Mirror Object empty, the selected wheel's own origin and axes govern the result. Its exact origin and rotation are uncertain.

Expected result: Two small wheels flank the lower hood while the cab opening and nose recess remain visible.

Recommendation. If the copy overlaps the source or appears above it, inspect the local axes and move the mirror plane to the tractor centerline before refining placement.

## 10. Fit a stepped front axle between the small wheels (02:30–02:54)

1. Check the wheel pair obliquely and from the front before fitting the axle under the nose.
2. Fit a separate crosswise axle with narrow ends and an enlarged center. Recommendation. Use successive diameter rings on a cylinder to reproduce the visible profile. Check one side's fit and mirror across the center for the opposite side.

Original frame at 170.000 s.

Cylinder.001 spans the front wheels beneath the hood.

Cylinder remains the wheel source, and Cylinder.001 is the separate axle. The visible shortcut history suggests an earlier extrusion. The axle starting mesh and extrusion distance are uncertain.

Expected result: The narrow ends reach both small wheels and the enlarged center sits below the hood centerline.

Recommendation. Check from the front and underneath if the axle appears to meet only one wheel.

## 11. Refine the hood shell and the lips of the recess (02:55–03:09)

1. Edit Cube from high and low three-quarter views. Adjust the hood mesh while retaining the narrow perimeter and the transition from the upper corners into the sides.
2. Inspect the lower sill and the surface next to the small wheel after moving the geometry.

Original frame at 185.000 s.

The lower angle exposes the recessed panel, center edge, and lower sill.

The edits refine the shell around the recess before the centerline adjustment. The Move panel identifies one axis reading while the full selection and remaining values are unclear.

Expected result: The inner panel stays behind a continuous lip and the shell clears the front wheel.

Recommendation. Check the rim from both high and low angles if the upper shoulders look even but the lower lip is difficult to read.

## 12. Align the hood center edge with Mirror and Edge Slide (03:10–03:20)

1. Work on the center edge of Cube in Edge Select with the X-axis Mirror visible. Use Edge Slide to adjust the edge and inspect how the reflected sides meet.
2. Return to Object Mode and check the complete recess in Front Orthographic. Compare the hood position with the two small wheels.

Original frame at 200.000 s.

The X-mirrored hood reads as a continuous recessed nose in Front Orthographic.

The shaded checkpoint shows a continuous nose across the centerline. The frames leave any manual weld or modifier application uncertain.

Expected result: The recess reads as one panel inside its border, with no visible opening along the centerline.

Recommendation. Test Merge against the seam at your working scale. Inspect nearby details for accidental merging before accepting the result.

## 13. Extend the lower body into an open cab compartment (03:21–03:35)

1. In Edit Mode on Cube, extend the body behind the hood. Follow the visible extrusion and scaling sequence as the walls take shape.
2. Orbit above the cab to check the wall rims, interior surfaces, and clearance around the posts. Recommendation. Extend from a rear-side edge on a substitute mesh and choose wall height and thickness by fit.

Original frame at 215.000 s.

The compartment under the cab has an open top, a rim, and visible interior faces.

The body now reaches under the cab and surrounds an open cavity. The full edge selection, number of operations, and final wall thickness are uncertain.

Expected result: Side and rear walls surround the driver compartment and leave room outboard for the rear wheels.

Recommendation. Orbit above the shell before adjusting the rim if its inner and outer edges overlap in projection.

## 14. Block out the larger mirrored rear wheels (03:36–03:50)

1. Fit a large circular blank beside the rear compartment. Establish its width with an extrusion in Normal orientation and keep the outer face broad at this stage.
2. Use the Mirror result to check the opposite side and compare the front and rear wheel proportions. Recommendation. Start from a separate circular blank on a substitute model and set its track to clear the compartment.

Original frame at 224.000 s.

Cylinder.002 is active during the normal extrusion of the rear-wheel blank.

Cylinder.002 is established as the separate rear-wheel object by 224 s. The earlier frames leave the blank's origin and any duplication or separation uncertain.

Expected result: The rear wheels are visibly larger than the front wheels, with room above the shoulders for fenders.

Recommendation. Check from above if either rear wheel intersects the side wall or sits too far outward relative to the body.

## 15. Fit and bevel the segmented rear fenders (03:51–04:10)

1. Fit a segmented fender strip over one rear wheel. Shape the front return toward the body and check the opposite fender through Mirror.
2. Bevel the exposed edges. Refine the front outer corner with Vertex Select, Box Select, and Move, then orbit around the two wheel arches.

Original frame at 250.000 s.

The front return's outer corner is selected during a small fender adjustment.

The fenders form a separate mirrored mesh. The initial fender construction, segment count, thickness, and bevel settings are uncertain.

Expected result: A visible gap follows the tire shoulder under each fender, and both front returns sit near the body.

Recommendation. Adjust the strip over the closest tire shoulder before refining the corners if the clearance pinches anywhere around the arch.

## 16. Shape the rear wheel shoulder and recessed dish (04:11–04:25)

1. Work on Cylinder.002 from a near-side-on view. Keep a raised shoulder around a broad recessed dish and a small center face for the hub.
2. Use Dissolve Edges where excess edges interrupt the wheel surface. Recommendation. On a plain substitute blank, use concentric rings to create the shoulder and dish before deciding which edges to dissolve.

Original frame at 260.000 s.

The wheel dish shows radial edges, a small center face, and an encircling shoulder band.

The frames establish the recess and a dissolve operation, with uncertainty about how the rings were formed and which edges were dissolved.

Expected result: The dish sits inside the raised perimeter and reads as a recessed surface below the fender.

Recommendation. Inspect the shaded dish for the kind of narrow slit visible at the intermediate checkpoint. Check the surrounding faces and edges before continuing to the hub.

## 17. Check the rear-wheel fit and inspect the underside (04:26–04:31)

1. Orbit below the tractor with Cylinder.002 active. Compare the rear-wheel clearance around the body and fenders after the visible scale edit.
2. Switch to Face Select and inspect the broad inboard rear-wheel face. Use the same viewpoint to check the stepped front axle and both small-wheel connections.

Original frame at 270.000 s.

The underside shows the selected inboard rear-wheel face and the front axle across the small wheels.

The visible scale belongs to an edit on Cylinder.002. The exact selection is uncertain. The front axle is exposed here for inspection.

Expected result: The selected inboard face is distinct from the chassis, and the front axle shows a stepped center and narrower ends.

Recommendation. If the underside view is crowded, confirm the active object before selecting the inboard face.

## 18. Form a compact rear hub and inspect the isolated wheels (04:32–04:45)

1. Work around the wheel center with Move and Scale. On the outside, extrude and scale the center into a tapered hub. Use the shorter cap in the later view as the fit target.
2. Press Numpad / to enter Local View. Orbit around the pair to check the transition from the stepped cap into the radial dish and around the shoulder.

Original frame at 284.500 s.

Local View isolates the rear wheels and shows the compact stepped hub.

The long taper is an intermediate state. The extrusion distance and the edits that shorten it to the compact cap remain uncertain.

Expected result: The hub projects slightly from the dish, with clear center rings and unbroken shoulder bands.

Recommendation. Shorten a hub that projects far beyond the disk and compare its slope from the side before beginning tread work.

## 19. Select alternating chevrons and raise the rear tread (04:46–04:51)

1. Return to the assembled view and orbit underneath. Work on the diagonals in the tread band where the two halves meet to form Vs.
2. Use Checker Deselect to alternate chevrons, then test an extrusion with E and inspect the relief on both rear wheels.
3. Recommendation. On a substitute tire, lay out the diagonal faces so the two halves meet along the center of the band. Check the alternation at the seam and adjust the starting selection or Offset if a V breaks.

Original frame at 290.000 s.

The underside shows live extrusion relief on the selected chevrons and the opposite tire.

Checker Deselect alternates faces in an already diagonal band. The original diagonal topology, starting selection, and confirmed extrusion distance are uncertain.

Expected result: Whole raised Vs repeat around the tire, with unselected grooves between them and the radial dish outside the selection.

Recommendation. If the alternating selection splits a V, correct the selection around the seam before extruding.

## 20. Scale the selected tread faces into distinct lugs (04:52–04:56)

1. Examine the selected faces obliquely. The later checkpoint shows a zero-travel extrusion in the last-operation panel and a separate live uniform scale. Use the visible relief and groove width to judge the scale.
2. Recommendation. Test your pivot and scale on the selected chevrons while watching their center joins and the clearance beneath the fender.

Original frame at 293.500 s.

The selected cheek-to-cheek chevrons are scaled while the dish and fender remain in view.

The still frame leaves the pivot, confirmed scale, and relationship to the earlier normal extrusion uncertain.

Expected result: Raised lugs remain distinct against the tire casing, with grooves that stay open.

Recommendation. Undo the scale test if it tears apart the two halves of a V or closes a groove, then adjust the pivot or reduce the scale.

## 21. Bevel the chevron edges and check fender clearance (04:57–05:01)

1. In Edit Mode, bevel the exposed lug edges. Use the visible Bevel settings as a reference and inspect the narrow bevel strips and the grooves close up.
2. Orbit toward the wheel face and along the upper shoulder to check the gap under the fender and the shape of the dish and hub.

Original frame at 300.000 s.

The highlighted chevrons show narrow bevel strips and the main Bevel settings.

The bevel softens the selected tread edges. The later close-up gives the miter settings and shows the clearance beneath the fender.

Expected result: Each chevron still has a distinct groove beside it, and the upper shoulder is visibly clear of the fender.

Recommendation. On your tire, reduce Width if the chevron tips overlap or the groove narrows too far.

## 22. Select the outer front-wheel geometry and check the side profile (05:01–05:19)

1. Use Box Select on the outer strip of the near front wheel in the wireframe orthographic view. Check that Cylinder is active and verify its Mirror axis.
2. Return to Object Mode and orbit into a side view. Check the small front wheel under the hood and the large rear wheel under the fender.

Original frame at 310.000 s.

The near front wheel has an outer strip selected in the wireframe edit view.

The side-view outline identifies the wheel edited in wireframe. The relationship between the displayed Move values and the selected strip is uncertain, and the history includes a canceled move.

Expected result: The correct front-wheel object is active and the side view makes both wheel placements readable.

Recommendation. Verify the active wheel from the side before applying a move to a strip selected in wireframe.

## 23. Place a cylinder primitive for the cab-side pipe (05:20–05:27)

1. Frame the tractor from above and in front in Material Preview. Add a cylinder next to the cab and rear fender.
2. Recommendation. Treat the displayed primitive settings as starting readings. Choose a location and working size that fit your cab.

Original frame at 325.000 s.

The newly added Cylinder.004 appears as a tall, thin line beside the working tractor.

Cylinder.004 is the starting primitive of the bent pipe. The displayed settings describe the primitive at creation.

Expected result: The selected cylinder is visible beside the cab, ready to shorten and reshape.

Recommendation. Zoom in on the cab and fender to check the base location before adjusting the pipe height.

## 24. Extrude the bent pipe stem and flare its tip (05:27–05:36)

1. Shape the primitive into a short upright lower stem. Extend the upper sections outward in successive segments, then widen the end into a faceted flare.
2. Check the base against the fender and the tip against the nearest cab upright.

Original frame at 330.000 s.

The pipe has a narrow stem, angled sections, and a wider faceted tip.

The displayed extrusion and scale are checkpoints. The number of extrusion passes, the bend angles, and the transition from the initial cylinder to the faceted tip are uncertain.

Expected result: The lower stem stands upright, the next sections angle outward, and the tip is wider than the stem and clear of the cab.

Recommendation. Adjust the upper segments from a side view if the tip overlaps the cab post.

## 25. Recess the six-sided pipe mouth (05:36–05:47)

1. Form a polygonal lip with a recessed opening. Recommendation. Inset the tip face and extrude inward to reproduce the visible lip and inner walls.
2. Orbit toward the end of the pipe and check the opening close up.

Original frame at 345.000 s.

The end view reveals the six-sided pipe lip and recessed inner walls.

The end view establishes the lip and recess. The recess depth and whether it continues through the pipe are uncertain.

Expected result: Six outer sides frame a visible inner perimeter and recessed walls.

Recommendation. Increase the inset or depth by sight if the lip and interior are difficult to distinguish at the working zoom.

## 26. Fit the driver's seat inside the cab (05:47–06:02)

1. Fit a broad lower seat area and tall slab-like backrest into the driver compartment. Use the visible profile to lean the backrest toward the rear.
2. Keep the seat within the cab supports and leave space ahead of it for the steering wheel.

Original frame at 360.000 s.

The reclined backrest sits between the cab supports and rear fenders.

Cube is active in this view. The seat silhouette is visible, while the seat-base topology, backrest angle, and relationship to the floor mesh remain uncertain.

Expected result: The backrest reads through the cab opening, clears the roof, and leaves room ahead for the controls.

Recommendation. Adjust the backrest lean from a side view if it crowds the rear supports or pushes the seat too far forward.

## 27. Scale the steering rim and fit its central hub (06:02–06:12)

1. Add a torus for the rim and scale it down into the driver compartment. Use the visible cab opening and the seat to set the fitted diameter.
2. Center a shallow polygonal hub within the ring, leaving open space for spokes. Recommendation. Use a shallow polygonal disc for the hub on a substitute model.

Original frame at 370.000 s.

The scaled torus surrounds a shallow center disc with a gap for spokes.

The torus radii are creation settings, and the Minor Segments field is still being edited in the visible panel. The hub's creation command and dimensions are uncertain.

Expected result: A faceted rim surrounds a centered hub, with a clear gap between them.

Recommendation. View the wheel nearly along its axis to center the hub before building spokes.

## 28. Span the steering wheel with four spokes (06:12–06:22)

1. Fit four evenly spaced spokes across the gap from the hub to the rim, leaving four open sections.
2. Use Local View to inspect where the spokes meet the rim and hub. Recommendation. If building the spokes as simple mesh pieces, check each junction from above and from an oblique angle.

Original frame at 380.000 s.

Local View shows the complete four-spoke wheel and its open sections.

The isolated view establishes the spoke layout and the rim's appearance. The exact joining method, bevel settings, and any modifier order remain uncertain.

Expected result: Four spokes visibly connect the central hub to the faceted rim without closing the openings.

Recommendation. Adjust spoke length from above if there is a visible gap at either end.

## 29. Tilt the steering wheel into the driving position (06:22–06:27)

1. Place the wheel ahead of the seat near the hood end of the cab and tilt it into the driving position.
2. Check the rim from the side and through the front opening. Recommendation. Set the final tilt by fit so the wheel clears the posts and remains readable through the future pane.

Original frame at 385.000 s.

The steering wheel is tilted ahead of the backrest beside the front cab upright.

The Trackball readings are approximate values from an active rotation. The final confirmed orientation and any steering-column construction remain uncertain.

Expected result: The rim is visibly inclined ahead of the seat, with the bent pipe farther back beside the fender.

Recommendation. Recheck the wheel from the front if the side view fits but the rim is hidden behind a post.

## 30. Shape the exterior plate and its short mount (06:28–06:57)

1. Shape a tall narrow plate beside an outer front upright. Fit a short mid-height connector and retain the visible surface divisions while checking the profile.
2. Orbit to the front and inspect the projection and softened corners. Recommendation. Adjust the mount length so the plate clears the opening and leaves the wheel and seat visible.

Original frame at 415.000 s.

A tall divided exterior plate stands to the left of the cab opening in the forward view.

The location and profile suggest a side-mirror housing. The active object changes during this section, and the exact separation method, any opposite-side copy, and reflective material are uncertain.

Expected result: A single visible plate projects beside the front upright on a narrow mid-height mount.

Recommendation. View the mount from the side and the front to check that both ends meet their adjoining parts.

## 31. Fit the front windshield and open Shading (06:57–07:17)

1. Switch to Shading with the cab visible above the Shader Editor. Fit a front pane with tapered sides and a shallow peak along the upper edge.
2. Select the pane separately before adding its material. Recommendation. Use the opening perimeter to construct a separate pane and check its fit against the uprights and roof edge.

Original frame at 435.000 s.

The pale treaktor.003 pane is selected and follows the front opening.

The earlier modifier menu is open on the cab. The later pane is separately selectable, with uncertainty about its creation method, thickness, and any other glazing.

Expected result: The pale pane follows the front opening and leaves the surrounding cab frame readable.

Recommendation. Align the upper peak and side tapers in a near-head-on view before assigning the material.

## 32. Shade the windshield so the interior stays visible (07:17–07:27)

1. Create the pane material with Use Nodes. Link the BSDF output of Principled BSDF directly to Surface on Material Output.
2. Follow the two visible Blender 3.5.1 states. At 440 s, Blend Mode is Alpha Blend, with Transmission 1.000, Roughness 0.500, and Alpha 1.000. By 445 s, Base Color has a blue-violet swatch, Roughness is 0.000, and Alpha is 0.297. Transmission remains 1.000.
3. Recommendation. Choose your tint by sight because the source shows a swatch with no numeric color readout. Test the alpha and blending controls against a recognizable background and check that the steering wheel remains readable.

Original frame at 445.000 s.

The visible BSDF-to-Surface link and material settings accompany the see-through pane.

The earlier Alpha Blend setting and later lower Alpha are consistent with the visible transparency. The order of adjustments between the two frames is uncertain, and Blend Mode is outside the later view.

Expected result: The pane carries a slight tint while leaving the steering wheel and scenery visible.

Recommendation. If the pane still looks opaque, check whether the active viewport shows materials, confirm the BSDF-to-Surface link, and test the applicable blending control with a contrasting backdrop.

## 33. Check the windshield close up and the assembled tractor in context (07:27–07:32)

1. Inspect the windshield nearly head-on in Edit Mode. Compare its selected perimeter with the cab opening and check the steering wheel, seat, and landscape through the tint.
2. Return to Object Mode and pull back to a front three-quarter view. Look at the cab additions, rear fenders and tread, and the small front wheels together with the hood.

Original frame at 450.000 s.

The selected windshield outline follows the cab opening, with the interior visible through the tint.

The close view exposes the pane fit, and the wide view shows how the cab details and running gear read together beside the colored comparison tractor.

Expected result: The pane follows the opening without hiding the steering wheel and seat, and the assemblies remain distinct at the wider viewing distance.

Recommendation. Adjust the pane perimeter from the close view if an edge slips outside the frame, then recheck the tint and overall silhouette from farther back.

## Finishing the lesson

Check the assembled tractor from the front and from a low three-quarter angle. Look for a continuous hood recess, an axle spanning the small wheels, clear gaps under the rear fenders, and a windshield that follows the cab opening while leaving the interior legible. Recommendation. Save a working copy with the mirrored parts and windshield material still editable. Source credit goes to B471 English original, lesson 13. The supplied source record has no public URL.

Source: B471 English original, lesson 13 (local original)


Narration evidence: English ASR detected just one isolated word at 6.54–8.54 s in 452.95 s. It does not establish any spoken instruction. Base the lesson on visible operations.

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
