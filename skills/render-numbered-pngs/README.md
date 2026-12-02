# Render a Blender animation to numbered game frames

Copy this entire directory into `.agents/skills/render-numbered-pngs/` in the destination project. Start a fresh persistent interactive Codex CLI (`codex`) in that project with Blender on the executable search path. Ask “Export my moth animation as transparent numbered PNGs for the game, at 24 fps” or name `$render-numbered-pngs`. Select your project's own saved scene. For a trial, copy [the moth](examples/moth/moth.blend) to the game root first. All package resources needed for operation are included.

Follow [the interview](SKILL.md) in the same chat through the final choices. The adapter reads displayed proposals and explicit artist replies in the current CLI rollout. A read-only inspection can also run outside that client. Execution requires a persistent CLI session with its UUIDv7 rollout and assistant final-answer phases available (tested with Codex CLI 0.172.0 and Blender 5.2.0 LTS). Open the resulting PNGs, editable scene and settings together in the new project-relative directory.

[Method and source times](method.md) · [Editable koi and moth, before/after frames and measurements](examples/README.md)
