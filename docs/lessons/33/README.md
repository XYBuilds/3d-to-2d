# Lesson 33 · Draw a layered tractor in Grease Pencil

Practice Grease Pencil stroke placement, editing and drawing keys, then use those skills to draw a layered tractor and place it in a village camera composition.

**Candidate method · draw a flat prop for a 3D camera shot.** In B471 English original `33.mp4`, start with a blank Grease Pencil object, an editable drawing layer and a fixed view of the prop. At 04:35–04:53 the instructor shows a 3D tractor as a tracing reference, then chooses a flat drawing. At 05:36–06:22 separate the body and wheel layers, check `Use Lights` for each layer, and set Stroke and Fill colors independently. At 07:00 the toolbar shows a 78 px Pencil at Strength 1.000. Compare the two vehicles from the village camera at 17:37. These settings belong to the demonstration. Transfer to a second prop remains untested.

**To attach marks directly to geometry**, start with a visible mesh and a separate drawable Grease Pencil object. See 01:45–02:09 for Surface placement on a sphere and the effect of Offset. At 02:10–02:22 the target changes to an existing stroke. Compare their depth by orbiting before committing to a drawing plane.

**Source and handoff.** The model is identified in the narration as the earlier [modeling demonstration](../13/README.md). The closing camera shot returns to the [layered village](../15/README.md). The footage establishes the visual references and the placement of the new drawing. The exact tractor mesh revision and the intervening transfer operation remain unverified. No matching Chapter 5 tractor project was identified in the [local companion inventory](../../course-inventory.md). The later brush, animation and mesh-conversion lessons demonstrate separate drawings. Original English speech cues end at 07:42.06. The remaining drawing and placement observations come from the original images.

Original frame at 1058.170 s.

The saved village camera view shows a warm brown-and-blue tractor on the left and the selected charcoal Grease Pencil tractor on the right beside a curving road. The charcoal drawing has a framed blue windshield with bright diagonal reflections, paired white lamps with pale-yellow accents, a white 666 plate, a small visible front wheel and a large treaded rear wheel. The cover is the saved viewport state.

## You will need

Compatibility targets: Blender 4.1 / 5.1.2. The main drawing and placement workflow is shown in Blender 3.6.0. Separate Blender 5.0.1 inserts cover Color Management and the render-pass warning. Blender 4.1 and 5.1.2 remain untested. If following the lesson in either version, confirm the equivalent stroke placement, drawing plane, material, layer, modifier and render controls in your installation.

Starting scene: Begin in a Blender practice scene with Camera, Cube and Light. Use the 2D Animation workspace and create a blank Grease Pencil object for the placement and timing exercises. The introductory cyclist is a separate example. The green stroke-joining test comes from Traktor_grease_pencil.blend and can be repeated with two practice strokes on an editable drawing layer. The tractor portion requires a three-quarter tractor guide, a fixed drawing view and an editable Grease Pencil object. Matching the model-based tracing example requires a 3D tractor. Matching the custom brushes requires the original presets, materials and textures or suitable substitutes. The original tractor project, guide and custom assets are unavailable. The placement exercise requires Village_road.blend or an equivalent editable scene with a camera, a road, landscape elements and a second tractor. The original village project and painted artwork are unavailable. The study note can be used on its own.

## Parameter reference

| Setting | Value and evidence |
| --- | --- |
| Placement practice brush | Pencil with Black on GP_Layer, Radius 20 px and Strength 0.600 at 68.5 s. |
| Surface placement | Offset 0.127 at 114.5 s. Check the visible gap on your mesh. |
| Practice World Background | Hue 0.565, Saturation 0.891, Value 0.589, Alpha 1.000 and Strength 1.000 at 201.5 s. The lesson leaves the color to the learner. |
| Drawing keys and working frames | The practice loop key is at frame 14. The tractor setup uses frame 80 on GPencil.010, the body drawing resumes at frame 1 on GPencil.009, and the village edits are shown at frame 73. |
| Flat tractor drawing | Pencil, Radius 78 px, Strength 1.000, 3D Cursor stroke placement and Front (X-Z) drawing plane at 420 s. |
| Thickness above Noise | Thickness Factor 0.345, Uniform Thickness off and Custom Curve on at 1005 s. Only one curve point is readable. |
| Closing village transform | GPencil.009 Location X −0.35696 m, Y −2.5999 m, Z −0.37548 m. XYZ Euler Rotation X −0.018659°, Y 7.7773°, Z 0.40566°. Scale 0.064 on all axes at 1058.17 s. Fit placement to your own scene scale. |

## 1. Review the animation example and prepare viewport input (00:00–00:42)

1. Look at the cyclist example to see a finished use of Grease Pencil in animation.
2. Recommendation. Try drawing and orbiting with your pointing device. For a tablet setup, look under Preferences > Input for Emulate 3 Button Mouse and decide whether it suits your controls.

Original frame at 30.000 s.

A cyclist and bicycle appear at two viewing scales in the introductory animation example.

The cyclist illustrates the tool's use before the lesson switches to a blank drawing exercise.

Expected result: You can draw a stroke and orbit comfortably in the 3D Viewport.

The Preferences frame shows Navigation and the Input tab. Use Input to check the checkbox yourself.

## 2. Create a blank Grease Pencil object and reveal its canvas (00:42–01:04)

1. In the 2D Animation workspace, remove Cube if it is present. In Object Mode, use Shift+A > Grease Pencil > Blank.
2. Select the blank object. Open Viewport Overlays, show the 3D Cursor and enable Canvas in the Grease Pencil section. Check Grid under Guides.

Original frame at 60.000 s.

GPencil is selected and the square Canvas is visible in the viewport.

The overlay gives you a reference for the local drawing plane before you make any marks.

Expected result: Camera, GPencil and Light are listed. GP_Layer and the square drawing grid are visible.

If the square is missing, select GPencil and check Canvas in the Grease Pencil section of Viewport Overlays.

## 3. Draw test strokes from several viewing angles (01:05–01:22)

1. Enter Draw Mode and use Pencil with Black on GP_Layer. Begin with Origin stroke placement and the View drawing plane.
2. Draw a slanted mark. Orbit and add loose loops and crossing lines, using the first mark as a reference.

Original frame at 75.000 s.

Curved and slanted strokes overlap on the view-facing canvas.

The existing marks give you something to compare as the view changes and the canvas continues to face the viewport.

Expected result: The marks project differently after orbiting and the canvas remains aligned to the view.

If the canvas stays at a fixed angle on screen, check the drawing-plane selector for View.

## 4. Compare cursor orientation with cursor placement (01:23–01:44)

1. Keep Stroke Placement on Origin. Use the drawing-plane selector to compare side and top alignment with Cursor. The caption names those alternatives and their exact dropdown labels remain unreadable.
2. With Cursor selected as the drawing plane, open View > 3D Cursor in the viewport sidebar. Change the cursor position and X rotation and watch the canvas tilt relative to the existing strokes.
3. Switch Stroke Placement to 3D Cursor while keeping Cursor as the drawing plane. Compare where the canvas is centered.

Original frame at 100.500 s.

With 3D Cursor placement and a Cursor drawing plane, the canvas centers on the displaced cursor.

The drawing-plane selector controls orientation. Switching Stroke Placement changes the anchor used for new strokes.

Expected result: With Origin placement, the tilted canvas still intersects the original sketch area. With 3D Cursor placement, it moves to the cursor while the existing marks stay put.

If the grid tilts but stays around the sketch, inspect the two adjacent selectors. Set placement to 3D Cursor for the displaced comparison.

## 5. Draw on a UV Sphere with Surface placement (01:45–02:09)

1. Add a mesh through Shift+A > Mesh > UV Sphere in Object Mode. Reselect GPencil and return to Draw Mode.
2. Choose Surface in Stroke Placement and draw over the sphere. Orbit to inspect the new marks. Recommendation. Test Offset on your mesh to find a useful separation from the surface.

Original frame at 114.500 s.

The Stroke Placement popover shows Surface selected and Offset set to 0.127.

The mesh gives new strokes a depth reference where the pen passes over its visible surface.

Expected result: The new marks follow the rounded surface when viewed from another angle.

If the placement is hard to judge, begin a short stroke well inside the sphere silhouette and orbit before adding more marks.

## 6. Start a stroke on existing linework (02:10–02:22)

1. Set Stroke Placement to Stroke. Start a new line on a visible point of an earlier Grease Pencil mark and draw away from it.
2. Orbit to inspect the apparent junction before testing point movement.

Original frame at 132.500 s.

The Draw Mode header shows Stroke placement beside the Cursor drawing plane.

Using an earlier stroke for placement gives the lines a visible meeting point. The following Edit Mode test reveals how that junction behaves.

Expected result: The new line appears to begin on the earlier line.

Pick an isolated section of the earlier stroke if nearby crossings make the start position ambiguous.

## 7. Compare an apparent junction with an Auto Merge junction (02:23–02:47)

1. Reproduce the green test with two overlapping stroke ends on an editable layer at the same drawing frame. With Auto Merge off, enter Edit Mode, select a junction point and move it slightly with G. Watch for a gap.
2. Return to Draw Mode and enable Auto Merge. Draw a fresh stroke so its end meets the existing end. Then return to Edit Mode and use G to test the new bend.

Original frame at 165.000 s.

The green stroke remains continuous through its bend during the second point-move test.

The demonstration switches to a green drawing in the private tractor project to make the two outcomes easy to see.

Expected result: The first point move separates the two round ends. In the joined example, the stroke remains continuous through the bend as points move.

Recommendation. Use a close view and test the joining distance on your own drawing. Draw a fresh junction after enabling Auto Merge.

## 8. Reset the 3D Cursor and inspect a new cursor alignment (02:48–03:08)

1. Return to the practice scene with Origin placement and the Cursor drawing plane. Press Shift+S in the viewport and choose Cursor to World Origin. Check the sidebar.
2. If your drawing needs a different origin relationship, consider the options discussed in the lesson. Move the Grease Pencil object to the cursor, use Geometry to Origin, or create a fresh object. The demonstration leaves the object-level choice open.
3. Recommendation. If you place the cursor again with Surface Project and View orientation, inspect the reoriented grid before drawing.

Original frame at 180.000 s.

The sidebar confirms zero Location and Rotation values after the reset.

The Snap operation resets the cursor. The later view shows how moving and orienting the cursor again changes the canvas reference.

Expected result: Immediately after the reset all six Location and Rotation fields read zero.

Confirm you chose Cursor to World Origin in the Snap pie, then read the cursor fields in the viewport sidebar.

## 9. Set the view transform and tune the practice scene color (03:09–03:31)

1. Follow the Blender 5.0.1 insert and select Standard under Color Management > View Transform.
2. In World Properties, adjust the Background Color under Surface. Use the cyan example as a reference if you want a similar backdrop.
3. Recommendation. Tune the light color and strength against your marks. The lesson discusses their effect and the exact Light settings remain unknown.

Original frame at 201.500 s.

The World Background color picker shows the cyan example and Background Strength 1.000.

The background and lighting affect how the practice marks read. The color-management insert gives the target transform in a separate scene.

Expected result: The test marks are legible against the chosen background, and Standard is selected if you follow the insert.

The insert's initial transform is partly obscured and appears to be AgX. Use the stated target, Standard, as the setting to verify.

## 10. Set the first drawing key and check its exposure (03:32–04:05)

1. Set the playhead to the intended starting frame before adding the Grease Pencil object for this timing test. The narration uses 0 and 40 as examples of possible starting frames.
2. For the visible loop exercise, place a drawing key at frame 14. Scrub from frame 12 to frame 14 and check GP_Layer in the Grease Pencil Dope Sheet.

Original frame at 239.500 s.

At frame 14 the playhead aligns with the GP_Layer key and the loop is clearly visible.

The layer's key identifies the drawing's start. A faint earlier outline is visible in this example and its source is unconfirmed.

Expected result: The intended start frame aligns with the drawing key. The example loop is faint at frame 12 and dark at frame 14.

Use the visible key at 14 to resolve the subtitle's conflicting mention of 40. If your key is misplaced, move it to the intended start frame and scrub again.

## 11. Check Auto Keying before adding a second loop (04:05–04:21)

1. Find the Auto Keying circle in the playback controls and turn it off if you want to avoid incidental keys during this drawing pass.
2. Draw a smaller loop down and to the right of the first. Recommendation. Compare the layer's Dope Sheet keys before and after drawing and scrub to check both exposures.

Original frame at 255.000 s.

The two loops appear in the main view at frame 14. A separate inset illustrates Auto Keying off at frame 1.

The insert illustrates the control. The recorded key changes for the main drawing remain unresolved.

Expected result: Both loops are visible and the Dope Sheet shows the exposures you intend.

Read the main playhead and the inset separately when comparing your result with the screenshot.

## 12. Choose the flat tractor workflow and establish a guide (04:22–04:48)

1. Compare the tractors in the painted landscape. Identify their cab, hood, glazing and wheel proportions.
2. If you want to trace over the surfaces, use a 3D tractor guide. The close example shows existing editable strokes around the roof. Its projection settings are unconfirmed.
3. For the flat exercise, follow the instructor's choice and keep a clear three-quarter tractor silhouette in the camera view. Use your own guide if the demonstration asset is unavailable.

Original frame at 285.000 s.

The pale 3D tractor has editable Grease Pencil linework around its roof and cab.

The guide provides proportions for drawing the same main forms in a fixed view.

Expected result: The windshield angle, hood edges, rear fender and wheel positions are readable before you draw.

Recommendation. Choose a guide angle that shows both the front grille and the side of the tractor.

## 13. Add the tractor drawing object and locate the drawing tools (04:49–05:28)

1. Add a blank Grease Pencil object in the tractor scene, enter Draw Mode and keep the guide in Camera Perspective. Set 3D Cursor placement and the Front (X-Z) drawing plane for the demonstrated setup.
2. Find freehand, fill, erase and shape tools in the left toolbar. Check the brush and material selectors, Radius, Strength and color controls. Open the Tool sidebar for the brush preview and advanced settings.
3. Recommendation. Use an available brush and material if the custom spray preset is unavailable. Test stroke size and strength on a sample mark.

Original frame at 320.000 s.

The Draw Mode toolbar and Tool sidebar show the spray brush and material controls.

The blank object is the drawing surface. The brush controls determine how a mark is applied, while material and color controls determine its appearance.

Expected result: The pale tractor remains framed and the active Grease Pencil object is ready for marks on GP_Layer.

Use tooltips for unlabeled icons and check the active layer and material before drawing.

## 14. Name the three starter layers and check Use Lights (05:29–06:00)

1. Find Material Properties for stroke and fill settings and Object Data Properties for the layer list. The Tool sidebar still displays the current brush settings during the introduction.
2. In Object Data Properties, create or rename the three starter layers so the visible order is base, base_2 and wheels.
3. To follow the instructor's intended flat color setup, clear Use Lights on each layer that should ignore scene lighting. Verify the checkbox per layer.

Original frame at 360.000 s.

The named layers appear in Object Data Properties, with Use Lights still checked on base in this sample.

Layer names keep the body and wheels editable in separate passes. Use Lights is configured per layer.

Expected result: The three named layers appear in order. Each layer intended for unlit colors has Use Lights cleared in your scene.

If the palette changes with scene lighting, inspect the particular layer carrying those strokes. The recorded checkbox change on this starter object is unconfirmed.

## 15. Set independent Stroke and Fill colors (06:00–06:22)

1. In Material Properties, prepare separate materials for the main color, secondary color, wheels and rims.
2. Under Surface, enable Stroke and Fill on a test material and change their Base Color fields independently. Try the dark-blue outline and lighter-blue interior from the wheels sample.

Original frame at 378.500 s.

The wheels material pairs a dark-blue Stroke with a light-blue Solid Fill.

The Grease Pencil Stroke and Fill controls shown here set the outline and interior. The visible Shader Editor connection is Principled BSDF output BSDF to Material Output input Surface.

Expected result: A test shape has a distinct dark outline and lighter interior, and either component can be switched independently.

If the interior is missing, check Fill on the active material. The sample's numeric fill color is unreadable.

## 16. Test image textures on the outline and interior (06:23–06:41)

1. Set Stroke Style to Texture and load a stroke image. Keep Fill Solid for the first comparison, then try Fill Style set to Texture on the same test shape.
2. Recommendation. Supply your own image if Sketch.jpg is unavailable. Compare Blend and UV Factor at the viewing scale planned for your drawing.

Original frame at 398.500 s.

The zoomed sample shows a flecked outline and a patterned blue fill.

The test separates the effect of a stroke image from the effect of a fill image before the lesson resumes the tractor body.

Expected result: The texture changes are visible separately along the edge and across the interior.

Start with a large outlined sample if the texture is too fine to see. The watermark obscures the demonstrated fill filename.

## 17. Block in the two-tone front panel and confirm the active drawing controls (06:42–07:04)

1. The drawing footage resumes on GPencil.009 at frame 1. Sketch a rounded dark front surround on Base with Base_cloor. Add a lighter gray inner shape on Base_2 with Base_color_2.
2. Right-click in Draw Mode to check Radius, Strength, Active Layer and Active Material. Use the fixed camera view to judge whether the two shapes align.
3. Recommendation. Use the visible toolbar values to set the brush. Verify F and Shift+F against your keymap if you want the radial controls discussed in the lesson.

Original frame at 420.000 s.

The two-tone panel is visible with the right-click brush, layer and material controls open.

The body footage uses a separate Grease Pencil object from the sample-material exercise. The dark outer form and gray insert establish the nose before adding depth or linework.

Expected result: A lighter gray insert fits inside a compact dark surround beside the pale guide.

If a stroke lands on the wrong layer or uses the wrong color, check Active Layer, Active Material and the drawing frame before replacing it.

## 18. Extend the hood and reshape its contour in Edit Mode (07:05–07:16)

1. Build a rounded hood top and receding side around the front insert, using the guide to judge proportions.
2. In Edit Mode, select an outline point. Use O to enable Proportional Editing if needed, then move with G so adjacent points follow the contour.

Original frame at 427.000 s.

An upper contour point is selected with Proportional Editing active on the built-out hood.

Moving neighboring points together helps preserve a smooth curve where the front surround transitions into the side.

Expected result: The filled nose has a rounded top, visible side and aligned gray inset.

Recommendation. Reduce the influence if the adjustment pulls the fitted edge away from the insert. The exact displacement and influence are unconfirmed.

## 19. Verify Grease Pencil render occlusion with the Depth pass (07:17–07:42)

1. In the separate Blender 5.0.1 test setup, find View Layer Properties > Passes > Data. Keep Combined enabled and enable Depth.
2. Recommendation. Render a test with a Grease Pencil stroke passing behind an opaque sphere or other mesh. Check the pass labels in the Blender version you are using.

Original frame at 445.000 s.

The Render Result warns that Grease Pencil requires the Combined and Depth passes.

The insert shows the missing-pass state and demonstrates the problem to look for when strokes appear over an object that should obscure them.

Expected result: The mesh hides the portion of the test stroke behind it. A corrected render remains unverified in the recording.

If the warning persists, check that Combined and Depth are enabled on the view layer you are rendering.

## 20. Draw the engine-side and grille details (07:42–08:14)

1. Return to the tractor at frame 1. In Draw Mode, use Pencil with Details as the layer and material. Outline the side inset and add an elongated upper mark, curved forms and circular fittings.
2. Add nested borders, small circles and a lower inset on the front. Keep the broad two-tone hood shape readable.

Original frame at 480.000 s.

The hood shows a nested front recess and repeated mechanical contours on its side.

A separate stroke-only detail pass gives the front and receding surfaces different readable patterns.

Expected result: The side panel and front grille remain distinct. The marks follow the apparent direction of each surface.

Recommendation. Keep the major panel outlines clear before adding the shorter hatches and fittings.

## 21. Build a separate small wheel and check that it selects as a group (08:15–09:04)

1. Use the Draw Mode layer and material controls to select wheels and Wheels. Draw an upright black tire beside the hood, then add curved tread marks and an inner rim line.
2. Add a light wheel face and dark hub marks by reference to the later wheel view. Switch to Edit Mode with Ctrl + Tab and check that the wheel's strokes can be selected together independently of the hood.

Original frame at 525.000 s.

The pop-up confirms wheels and Wheels, with the tread and inner arc visible above it.

Keeping this small wheel separate makes it easier to select and fit beneath the hood after the body and cab are established.

Expected result: The dark tire, light face, tread and hub form a recognizable wheel and can be selected as an independent set of strokes.

If a wheel detail cannot be selected with the rest, confirm its layer and selection state before fitting the wheel. The exact intervening move and undo sequence remains unconfirmed.

## 22. Build the windshield surround and open cab frame (09:04–09:27)

1. Use the guide to fit a tapered blue front pane inside a broad dark surround at the back of the hood.
2. Extend the cab backward with an upper side rail and slanted rear upright. Keep the side opening clear for the interior. Use the dark Solid Stroke and Fill treatment of Base_cloor as a reference for the frame.

Original frame at 565.000 s.

The upper rail and rear upright frame the open side beside the blue front pane.

The visible front pane establishes the cab angle. The rail and upright carry that perspective back to the future rear fender.

Expected result: The cab frame joins the hood cleanly and the rear upright reaches toward the fender position while leaving an open side.

Recommendation. Compare the roof and post angles against the guide. The original pane's individual layer assignments and construction gestures remain unresolved.

## 23. Fit the rear fender beneath the cab upright (09:28–09:37)

1. On BAse_3, use Base_color_2 to shape a curved fender over the intended rear wheel opening.
2. Check Use Lights on the fender layer, then adjust the fender points in Edit Mode with G. Align its forward edge to the hood and leave room for the large tire.

Original frame at 574.000 s.

The gray fender has editable outline points and a live move with Use Lights unchecked.

The fender establishes both the rear wheel arch and the lower connection to the cab frame.

Expected result: The gray fender reads as a distinct shape with an open inner arch large enough for the rear wheel.

Recommendation. If the same fill appears much darker than expected, compare the layer's Use Lights states. Judge position by the guide and use your own move distance.

## 24. Fit the rear tire and inspect its light wheel face (09:38–10:07)

1. Draw a large black tire under the fender using Wheels on the wheels layer. Inspect the overlap in an alternate view and return to Camera Perspective.
2. In Edit Mode, use the material visibility eyes to isolate the light Tire_1 faces. Fit the large oval to the rear tire, then restore the materials and check the assembled silhouette in Object Mode.

Original frame at 600.000 s.

With selected material visibility eyes closed, the light wheel-face ovals are easy to inspect.

Temporarily hiding the dark body, tire and linework materials makes the outline of each light oval easier to evaluate.

Expected result: The fender overlaps the tire's upper edge and the light rear oval fits inside the exposed black tire once visibility is restored.

Check the material visibility eyes if parts of the body or tire are missing during the final inspection.

## 25. Mount the near-side front wheel and mark the rear hub (10:08–10:27)

1. Use the later view as a reference for a dark center and four surrounding marks on the pale rear wheel face.
2. Box-select the detached small wheel's strokes together in Edit Mode and move them with G to the lower near side of the hood. Check the fit against the guide.

Original frame at 615.000 s.

The small wheel is selected during placement, and the five rear-hub marks are visible.

The wheel assembly makes the relative scale of the front and rear tires clear. The readout records a live move in the original scene.

Expected result: The small wheel sits under the side panel, and one dark center and four smaller marks read on the light rear hub.

If only part of the wheel moves, restore the previous position and reselect the tire, face and detail strokes as a set.

## 26. Refine the lower nose and the rear corner of the cab roof (10:28–10:38)

1. On Base_2 with Base_cloor, refine the dark lower grille edge and the short body connector ahead of the rear wheel.
2. Use a proportional G move near the rear roof corner to smooth the transition into the rear upright.

Original frame at 635.000 s.

The lower nose has a rounded dark lip and a proportional influence circle is visible at the rear roof corner.

The lower body edits clarify the front edge and side connection. The roof edit follows the established cab perspective.

Expected result: The grille lip is rounded and the roof rail meets the slanted upright cleanly.

Recommendation. Choose an influence radius that moves the corner without dragging nearby shapes out of alignment. The screenshot records an active move.

## 27. Add an interior silhouette and a bent rear projection (10:39–11:06)

1. Use the back layer for a tall tapered dark shape inside the cab. Leave open space above and around it.
2. Add a short bent silhouette rising behind the rear post and turning rearward above the fender.

Original frame at 660.000 s.

A dark interior silhouette and a bent rear projection are visible in the assembled cab.

The two silhouettes separate interior detail from a small external feature without filling the whole cab opening.

Expected result: The tall form is readable through the side opening and the bent silhouette is visible above the fender.

Recommendation. Leave a small visual gap around both shapes wherever their outlines would otherwise merge with a cab post.

## 28. Fit the translucent front windshield (11:07–11:36)

1. Use Windows with a Solid blue Fill and Stroke off. Recommendation. Set fill alpha by eye so the pane reads as glass and the interior is still visible.
2. Zoom in on the pane in Edit Mode and use B to box-select boundary points near the upper-right corner. Use G to fit the glass within the dark surround.

Original frame at 690.000 s.

A box selection crosses upper windshield points and Windows shows a translucent blue Fill swatch.

The solid Grease Pencil fill supplies the pane's color and transparency. Moving its edge points lets it follow the tapered frame.

Expected result: The paler windshield fits inside the surround and interior forms can still be read through it.

If the glass hides too much of the interior, adjust the Fill Base Color alpha. The exact alpha and committed point positions remain unconfirmed.

## 29. Check the interior through the glass and compare a second small-wheel placement (11:37–11:57)

1. Inspect the curved detail and tall interior form through the lower windshield. Keep the fitted pane clear enough to read them.
2. Study the second small-wheel move in Camera Perspective. If testing a second wheel on your asset, select its tire, tread and hub together and assess the overlap with the grille before confirming the move.
3. Review the later camera silhouette with the mounted near-side front wheel and rear tire. The sampled frames leave the final disposition of the extra wheel open.

Original frame at 705.400 s.

A selected second wheel is moving across the grille and the mounted near-side wheel remains visible.

This is a placement trial. The later view establishes the visible silhouette to carry into the finish passes.

Expected result: The lower grille is readable in the later view and both mounted near-side wheels remain legible.

Recommendation. Undo or reposition a trial wheel if it hides the grille in the camera view. The original undo target is unconfirmed.

## 30. Add the cab mirror and prepare a shadow layer (11:58–12:08)

1. Use the cab silhouette to place a small dark mirror just outside the left windshield post, with a short mount joining the frame.
2. Prepare a separate layer for the coming shadow fills. Use the next step's Shadows name for that pass.

Original frame at 720.000 s.

The dark mirror projects outside the left post while the layer name is being edited.

The small rectangle reads as part of the tractor silhouette, and the separate layer makes the shadow shapes easy to adjust later.

Expected result: The mirror is distinct from the glass and its short mount still meets the post.

Recommendation. Judge the size after pulling back to the whole tractor. The original mirror drawing gesture is unconfirmed.

## 31. Build the engine, grille, cab and fender shadows (12:09–12:39)

1. Use Pencil on Shadows with shadow set to a dark Solid Fill and Stroke disabled. Build a broad side shadow below the hood edge.
2. Continue along the upper and left inside edges of the grille recess, around the cab frame and over parts of the rear fender. Keep the main gray surfaces readable.

Original frame at 750.000 s.

Separate dark shapes define the grille recess, engine side, cab frame and fender.

The shadows describe which surfaces turn away or sit inside a recess while preserving the panel linework.

Expected result: The engine side reads darker than the hood and a tapered dark band defines the grille's inner return.

Recommendation. Adjust the fill alpha against your base colors. The swatch shows transparency and the numeric alpha is unreadable.

## 32. Compare both tractors at camera scale (12:40–12:51)

1. Zoom and pan the camera viewport until the guide and working tractor fit inside the visible camera border.
2. Compare cab and hood shape, the rear fender and wheel proportions, then return to the working close-up.

Original frame at 765.000 s.

The faded guide and shaded tractor fit side by side within the blue camera border.

A wider view reveals silhouette and proportion changes that can be hard to see in a detail close-up.

Expected result: Both tractors fit in the camera view and the working tractor's major forms read together.

Use viewport navigation for this comparison. The recording establishes the change in viewport framing and leaves camera property changes unconfirmed.

## 33. Refine the rear tread, hub and fender linework (12:52–13:47)

1. Return to a close view. On Details, inspect how thin strokes read over the shaded grille, fender and wheel.
2. Use details_2 above Shadows with Pencil and the Details material for the continuing pass. Repeat curved angled tread marks around the exposed left and lower tire arc. Add finer hub and fender marks, then pan toward the nose.

Original frame at 810.000 s.

Repeated tread follows the rear tire, with finer marks on the wheel face and fender.

Vary the density and weight of the marks to distinguish rubber, the pale hub and the gray fender.

Expected result: The tread reads within the black tire, the center ring stays distinct and the pale wheel face remains readable.

Recommendation. Inspect the wheel at camera scale and simplify marks that compete with the hub or fender boundary.

## 34. Paint the white body and windshield reflections (13:48–14:04)

1. Use Pencil on a top layer named light. Set Material.010 to a white Solid Fill with Stroke disabled and clear Use Lights on light.
2. Add short marks to the hood and grille lip. Shape two white diagonals inside the windshield, with one broad reflection and one narrower accent. Add small bright grille points and a curved highlight along the fender arch.

Original frame at 840.000 s.

Two bright windshield diagonals sit above the blue pane, with white accents on the body and fender.

Separate filled shapes let bright accents sit over the translucent glass and the shaded body.

Expected result: Blue glass and interior detail remain visible next to the white reflections. The fender accent follows the wheel opening.

Recommendation. Narrow a highlight if it hides a grille border or too much of the cab interior.

## 35. Extend the edge highlights and paint a white front plate (14:05–14:21)

1. Continue on light with Material.010. Add short broken accents around the nose and along the fender. Add small bright marks on the roof corners, mirror, windshield post and bent rear projection.
2. At the base of the recessed grille, draw a compact horizontal white plate with rounded corners.

Original frame at 850.000 s.

The front close-up shows broken edge highlights and the blank white plate at the bottom of the grille.

The broken edge marks describe the body contours while leaving large gray areas visible. The white plate creates a ground for the lettering pass.

Expected result: The plate sits at the lower grille edge and reads as a separate shape from the surrounding highlights.

Recommendation. Leave a small margin around the plate for its lettering and border.

## 36. Letter and outline the plate and reinforce the side seam (14:22–14:41)

1. Write three pale-gray sixes within the white plate. Keep the number legible and leave room for a dark border.
2. Switch to Pencil and the dark stroke-only Material.011 on details_2. Trace the plate edge and reinforce the curved upper seam of the engine-side panel below the hood.

Original frame at 881.500 s.

The white 666 plate has a dark border and the engine-side seam is stronger.

The border separates the plate from the grille, and the continuous seam clarifies the edge of the shadowed engine panel. The material used to draw the digits is unresolved.

Expected result: The plate reads 666 at the working scale and the reinforced seam follows the existing side boundary.

Recommendation. Keep the dark plate border thin enough to leave space around each digit.

## 37. Finish the dark contours and reveal the whole tractor (14:41–15:14)

1. Continue the Pencil pass on details_2 with Material.011. Refine the opening above the grille and the engine-side shapes.
2. Widen the camera viewport until the roof, grille, plate and both visible wheels fit together.

Original frame at 900.000 s.

The wider view makes the finished nose, 666 plate and dark engine-side contours easier to compare with the pale guide.

The wide view restores the proportions and makes the two upper grille shoulders easy to locate for the lamp pass.

Expected result: The upper grille shoulders are visible and the plate and engine contours remain readable after pulling back.

Recommendation. Leave both lamp mounting areas clear when finishing the grille surround.

## 38. Add cool reflection fills to the charcoal bodywork (15:15–15:45)

1. Use Pencil on GP_Layer with reflecs set to a dark blue translucent Solid Fill and Stroke disabled.
2. Draw narrow blue-violet shapes across the hood top and side, cab header and rear rim. Extend the treatment to the front inset and side recess while preserving the white highlights.

Original frame at 930.000 s.

Blue-violet reflection bands appear on the hood, cab header and rear rim.

These darker reflections add color to the charcoal body below the brightest strokes. Choose fill color and opacity to suit your asset.

Expected result: The reflections remain visible in Object Mode and the grille shoulders are still open for the lamps.

Recommendation. Reduce fill coverage or alpha where the cool bands flatten the grille or obscure a white highlight. Exact color channels and alpha are unreadable.

## 39. Build, shade and finish the two round headlights (15:45–16:30)

1. Create a top layer named fara. With Pencil and Base_color_2, establish a rounded gray housing at the image-left grille shoulder. Fit a smaller white face inside it.
2. Place a second lamp at the opposite shoulder. Add dark rim and cap shapes using shadow as a reference for the fill treatment.
3. Add small pale-yellow shapes inside both white faces. Recommendation. Choose their size and color by checking the lamps at whole-tractor scale.

Original frame at 990.000 s.

The finished lamp pair has white faces, pale-yellow details and shaded rims.

Each lamp is built from a gray housing, white face and smaller accents. The second lamp's construction method and the precise materials for the white and yellow fills remain unresolved.

Expected result: Both lamps read clearly at tractor scale and keep a white area around the yellow detail.

If the accents obscure the white disk, reduce their size and check that the dark rim still separates the housing from the hood.

## 40. Inspect Thickness above Noise and compare the headlight line weights (16:30–16:52)

1. Inspect the visible stack on GPencil.009 with Thickness above Noise. Use the recorded factor and Custom Curve state as reference points for matching line weight.
2. Recommendation. Compare the lamp rims and body contours at close and wide scales. Adjust your curve against the drawing since only one recorded point is readable.

Original frame at 1005.000 s.

The lamp close-up shows the visible Thickness and Noise settings alongside the stroke treatment.

The stack order and readable fields can be reproduced as references. The upper Noise fields, remaining curve coordinates and full shader graph are outside the visible area.

Expected result: The weight of the rims remains visible and the yellow and white fills remain distinct.

Use the Grease Pencil material views for the lamp colors. The cropped Shader Editor only establishes the visible sockets and readouts.

## 41. Inspect the completed tractor against transparency (16:53–17:06)

1. Widen the camera viewport and inspect the Eevee rendered preview with Film > Transparent enabled.
2. Check the outline, open side of the cab, windshield, plate and lamp faces against the checkerboard.

Original frame at 1013.000 s.

The dark tractor and pale comparison tractor appear against the transparency checkerboard.

The checkerboard makes gaps and edges easier to see before placing the finished illustration into another scene.

Expected result: The checkerboard is visible in the background and through the open cab side, and the principal tractor details remain readable.

Check the render engine, viewport shading and Film > Transparent if your preview still shows the World background.

## 42. Bring the finished drawing into the village camera view (17:07–17:14)

1. Open a working copy of the village scene or use an equivalent scene with a road, painted landscape, camera and second tractor. Make the finished editable Grease Pencil object available in it. Recommendation. For separate local files, one option is File > Append and selecting the drawing object from the saved tractor file.
2. Fit the drawing to the ground and scenery in Camera Perspective. Choose the relevant selection and pivot in your own scene before adjusting its scale.

Original frame at 1027.000 s.

In Village_road.blend the charcoal tractor is visible among the gray scenery during a uniform scale operation.

The recording jumps to the destination file with the drawing already present. The transfer command and exact selection for the live scale remain unresolved.

Expected result: The tractor is readable in the village camera view and available for local Grease Pencil edits.

Check which item is active before copying scale values. Cylinder.004 is the active item in the screenshot.

## 43. Fit the right lamp detail and refine the lower nose in the village scene (17:15–17:29)

1. At frame 73, zoom in on GPencil.009 with fara active. Select the affected points near the image-right lamp and move them to align the yellow detail with its white face.
2. Widen the camera view to compare both tractors in the painted landscape. Use a local proportional move with Smooth falloff around the lower grille and plate. Choose its radius and displacement for your drawing.

Original frame at 1043.000 s.

Both tractors are visible in the colored scene during a proportional edit around the lower nose.

The lamp close-up records the accents offset during an active move. In the later wide view the yellow is back over the white face and a new adjustment is underway around the nose.

Expected result: The lamp face and rim remain clear, and the plate, grille edge and small wheel read together at scene scale.

Recommendation. Reduce the influence radius if unrelated strokes shift. Treat both readouts as live demonstration values.

## 44. Review camera playback and save the roadside composition (17:30–17:38)

1. Switch to Object Mode and play the scene in the camera viewport. Inspect silhouette separation and the lower camera border as the framing changes.
2. Stop playback and check the side-by-side camera view. Place the charcoal tractor to the right of the warm tractor so both read separately near the road bend. Save the village project.
3. Recommendation. Use the closing transform as an original-scene reference and choose equivalent placement for your own camera and scene scale.

Original frame at 1055.000 s.

During playback the charcoal front wheel crosses the lower camera border. The opening image shows the later saved arrangement.

The playback samples expose clipping that is easy to miss outside the camera border. The closing frame establishes the saved placement and leaves the intervening adjustments and animation channels unresolved.

Expected result: In the saved view the warm tractor reads on the left and the charcoal tractor reads on the right, with its cab, two lamps and differently sized wheels visible.

If the warm tractor is hard to distinguish in playback or a wheel crosses the camera border, check their spacing and framing before saving your chosen comparison view.

## Finishing the lesson

Save a working copy of the tractor drawing with its body, glass, wheels, shadows, highlights and lamps still editable. In the village file, review playback and inspect the stopped camera view before saving the composition. Compare the closing view with the cover and check the lower camera border for clipping. Source attribution is B471 English original, lesson 33. The later drawing and scene edits are documented from the visible Blender frames.

Source: B471 English original, lesson 33 (local original)


Narration evidence: English ASR returned cues through 462.06 s of 1058.25 s. Use visible evidence to cover the remaining demonstration.

[Run evidence](run.json)

[Find related production tasks and verified skills](../../production-tasks.md)
