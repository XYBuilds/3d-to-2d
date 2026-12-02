# Talus rock

Open [GameRock.blend](GameRock.blend) for the source. Talus is a self-authored deformed icosphere with clipped facets, a procedural slate pigment, an orthographic camera and a single Sun. Open [Rock.blend](Rock.blend) for the editable transferred material. Neither scene references a course asset.

| Image | Isolated change |
| --- | --- |
| [Smooth source](smooth.png) | Original surface normal and 0.32 bright stop |
| [Rough boundary](rough-before.png) | Added normal branch, same bright stop |
| [Wider dark side](rough-wide.png) | Same normal branch, only the bright stop moves to 0.44 |

At 512 × 384, the dark fraction of fully opaque pixels (green channel below 130 of 255) measures 48.2%, 57.7% and 66.1% respectively. The noise breakup is visible on the diagonal division between light slate and shadow. See [the complete settings](settings.json) for the palette, scale, framing, lighting, and final recipe.
