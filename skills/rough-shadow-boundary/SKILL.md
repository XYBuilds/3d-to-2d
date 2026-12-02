---
name: rough-shadow-boundary
description: Inspect a Blender game asset and ask for its material settings before roughening the light–shadow boundary or widening its dark region. Use for painterly rock shading that preserves texture scale, camera and lights.
---

# Rough shadow boundary

## Present the offer

A visual request starts a material interview. Execution requires values chosen by the artist in **subsequent chat replies**. The adapter reads those choices directly from the current persisted Codex CLI session. Its first deliverable is the complete offer.

1. Read [the source notes](method.md). Locate Blender and the game project's own blend. From the project root, run the installed adapter. It prints questions to stdout without saving files.

   ```sh
   blender --factory-startup --disable-autoexec -b GameRock.blend --python-exit-code 1 -P .agents/skills/rough-shadow-boundary/transfer.py -- inspect
   ```

2. Return the **offer code** (`ROCK-…`) and **every ID exactly once** in your final answer. Use the user's language. Give each row its own ID, name, concrete proposal, provenance and individually answerable question, e.g. “P07 保留 1,280 个面吗？” A vector or matrix is one value. A compact table may put the question in the row's final column. Identify which proposals match the user's stated goal or instructions. If the request specifies a different value, ask the artist to confirm that value with the replacement syntax below. For roughness alone, offer the original bright-stop position as the replacement so the width stays fixed. Report mesh counts and digest as observations. Present the actual numbers, including matrices. Ask the user to supply the missing destination. If inspection reports an incompatible scene or unavailable session, explain the condition. The supported runtime and prerequisites are in [the installation notes](README.md).
3. Show the reply syntax in the user's language. One line `确认 P01-P04` or `Confirm P01-P04` confirms those displayed items. A single ID also works. For an adjustable number or the missing destination, use `确认 Pxx=0.46` or `确认 Pxx=art/talus`, replacing the placeholder with the actual ID. Separate choices with newlines or semicolons. Each clause is a final choice. **End the turn here** for the artist's reply. The destination and numeric choices must come from the artist's messages.

## Continue the interview

Run `inspect` again after a reply. Ask for the outstanding IDs it reports. A free-form correction clears previous approvals. Clarify the intended change and ask the artist to reconfirm the displayed choices. For a destination containing spaces or punctuation, use a JSON-quoted path such as `确认 P73="art/rock studies"`. Keep edits, temporary plans, previews, renders and exports outside the interview. Until all missing IDs are resolved, the adapter cannot apply the material. Do not implement a parallel path around it.

When every ID is approved, follow [the execution instructions](execute.md). Report the user's final values and inspect the editable and rendered results.
