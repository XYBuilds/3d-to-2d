# Blender methods for 2D game art

Use the [course index](docs/course-inventory.md) to find a B471 English original by visual goal or lesson number. The index pairs each lesson with its local source filename, duration and associated exercises. Linked lesson notes give original-video timestamps and extraction receipts. Each released method below also has an editable, independently made example.

## Choose a production method

| Visual goal | Installable skill | Source and independent result |
| --- | --- | --- |
| Break up the light–shadow boundary on an opaque game rock, or widen its dark side at a fixed texture scale | [Rough shadow boundary](skills/rough-shadow-boundary/README.md) | [Lesson 25 graph and values](docs/lessons/25/README.md) · [Same-camera comparison and Chinese collaborator trial](docs/validation/rough-shadow-boundary/README.md) |
| Export an animated camera shot as numbered PNGs with a baked or transparent background | [Render numbered PNGs](skills/render-numbered-pngs/README.md) | [Lesson 44 output settings](docs/lessons/44/README.md) · [Koi and moth sequences](skills/render-numbered-pngs/examples/README.md) · [Installed export trial](docs/validation/render-numbered-pngs/README.md) |

## Use a method in your project

Copy the complete skill directory from `skills/` into `.agents/skills/` in the game project. Open a fresh interactive Codex CLI session in that project and describe the intended image in your language, or invoke the skill by name. For example, ask “给选中的岩石加宽暗部，保留现有灯光和纹理尺度。”

The skill inspects the scene and proposes values for confirmation. Choose which project settings to retain, supply missing values, and confirm the final choices before execution. Each package documents its supported Blender setup, tested client and expected outputs. Its examples use project-relative resources.

## Study and reproduce a lesson

Choose a [production task](docs/production-tasks.md) to find the relevant original lessons, prerequisites and transfer status across all seven chapters.

The [foundation and bounce exercises](docs/lessons/chapter-01.md) distinguish basic controls from animation techniques. The [modeling and layered-camera guide](docs/lessons/modeling-and-layered-shots.md) traces which project state carries from one original to the next. Candidate methods in the notes identify operations that still need an independent transfer trial.

Maintainers can rerun the [BlenderLore English extraction workflow](tools/blenderlore/README.md) with their local originals. The individual lesson receipts identify the source hashes and the actual Sol-high extraction turns. The [lesson 25 Astra review](docs/lessons/25/astra-review.md) separately checks the revised English note against the original frames.
