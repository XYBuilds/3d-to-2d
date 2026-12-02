# Apply the confirmed transfer

Run from the same game project in the same Codex CLI session as the interview. Use the inspected source and installed adapter paths.

```sh
blender --factory-startup --disable-autoexec -b GameRock.blend --python-exit-code 1 -P .agents/skills/rough-shadow-boundary/transfer.py -- apply
```

The adapter derives the numeric settings and new project-relative destination from the artist's confirmed replies to this source-specific offer. The destination must be unused. The adapter stages a complete comparison beside it and then publishes the directory. The final blend has a blend-relative render path.

Open `Rock.blend` to inspect the editable shader. Compare `smooth.png` to `rough-before.png` to evaluate boundary texture. Compare `rough-before.png` to `rough-wide.png` to evaluate the isolated width change. For a wider shadow, confirm that the dark region grew. For unchanged width, verify the two rough images match. Confirm that the silhouette coincides and that framing, texture scale, geometry and lighting match. Read `settings.json` for actual scene values and the final recipe. Report any missing or failed check.
