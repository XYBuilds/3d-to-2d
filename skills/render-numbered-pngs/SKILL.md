---
name: render-numbered-pngs
description: Export a Blender camera animation as ordered PNG frames for a game or image sequence. Use for transparent sprites, an opaque render pass, or a sequence with a specified frame range, size or playback rate.
---

# Render numbered PNGs

Start in the artist's game project with its own saved camera scene. Read [the method](method.md) for applicability and the RGB/RGBA distinction. Use the installed adapter in a persistent interactive Codex CLI. The artist's later chat replies supply every execution choice.

1. Identify the requested blend. From the game root, run the read-only interview below. Use the installed script path and selected project file. For each explicit execution value in the artist's request, append `--request key=value` to **all** invocations, even when it equals the project value. Use `--request channels=RGBA --request transparent_film=true` for a requested transparent background. An explicit stem goes in `prefix`. Run a preliminary `inspect` if necessary to see the field names. Keep the command identical across turns except for the action.

   ```sh
   blender --factory-startup --disable-autoexec -b "MyAnimation.blend" --python-exit-code 1 -P .agents/skills/render-numbered-pngs/export.py -- inspect
   ```

2. Ask the artist whether to retain or change **each** proposed row. Use their language for the question and explanation. Put the offer code on its own line, followed by **all the question strings exactly as printed**, one per line in one plain code block. Copy the decoded strings (ordinary quote marks, no JSON string escapes, indices or bullets). These lines bind the question, concrete value and provenance to this scene. Explain the source scene, engine, available camera, relevant subjects and color transform as observations. Ask for any missing value. An initial request or an example supplies a proposal and still needs confirmation. If inspection reports an incompatible shot, report the actual reason.

3. End the turn and wait. Show the reply grammar outside the offer block. `Confirm P01-P04` accepts each listed proposal in that range. `Confirm P10=75` replaces and confirms one value. Supply text without quote marks, booleans as `true` or `false`, and a project-relative output directory such as `art/sprites`. Separate clauses by semicolons or newlines. Chinese `确认` also works. Blend, scene, engine and products identify this input and method. To choose another source or engine, inspect the corresponding saved project or scene and present its new offer. Camera and output controls accept replacements.

4. Explain whether the saved PNG follows scene color management or uses an image output override. Ask the artist to confirm each effective color setting. To change a retained color setting, have the artist update the saved source and present its new offer. On each reply, run the same `inspect`. Relay outstanding IDs or errors and wait while any remain. A free-form correction needs clarification using the supported reply grammar. Keep the project and installed package read-only through the interview. The only execution path is this adapter's `export` action after all values are explicit.

5. With every ID accepted and no errors, repeat the same command with `export` in place of `inspect`. Report the actual filenames and count, decoded size, channels and bit depth, alpha extrema when relevant, and the playback rate in `settings.json`. Reopen the delivered `scene.blend` and check its camera, range and relative output pattern. Inspect the first, middle and last poses in chronological order. [Example comparisons](examples/README.md)
