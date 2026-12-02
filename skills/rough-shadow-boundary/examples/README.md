# Talus rock

Open [GameRock.blend](GameRock.blend) for the source. Talus is a self-authored deformed icosphere with clipped facets, a procedural slate pigment, an orthographic camera and a single Sun. Open [Rock.blend](Rock.blend) for the editable transferred material. Neither scene references a course asset.

| Image | Isolated change |
| --- | --- |
| [Smooth source](smooth.png) | Original surface normal and 0.32 bright stop |
| [Rough boundary](rough-before.png) | Added normal branch, same bright stop |
| [Wider dark side](rough-wide.png) | Same normal branch, only the bright stop moves to 0.44 |

At 512 × 384, the dark fraction of fully opaque pixels (green channel below 130 of 255) measures 48.2%, 57.7% and 66.1% respectively. The noise breakup is visible on the diagonal division between light slate and shadow. See [the complete settings](settings.json) for the palette, scale, framing, lighting, and final recipe.

The [original Astra 0.44 settings record](https://github.com/XYBuilds/3d-to-2d/blob/d8dbf4eba93913e7375db39b70e332f39835af4f/skills/rough-shadow-boundary/examples/settings.json) has SHA-256 `df1cc032851b935b29f31a13f20d59cfa02510765f51f09c8bbe2a22c9e52af5`. The bundled copy adds the skill name, lesson number and source-note link to that record.
