# Rough shadow boundary on a game rock

The artist requested a wider shadow and a rough, painted boundary on the selected rock in Chinese. A fresh interactive Codex CLI session discovered the English `rough-shadow-boundary` skill by its description. The artist confirmed only part of its proposal, then changed the proposed bright-stop position from 0.44 to 0.46 and selected the output directory. The session used `gpt-6.2-astra` at `high` for each turn. [Chinese questions, replies and result](conversation.md) · [Runtime turn IDs, file inventories and tool calls](session.json)

![The same rock in three registered renders, first with a smooth boundary, then a rough boundary, then a larger dark area](comparison.png)

| Frame | Bright stop | Dark area of opaque pixels | Interior dark/light edges |
| --- | ---: | ---: | ---: |
| Original geometry normal | 0.32 | 48.241% | 712 |
| Added rough normal branch | 0.32 | 57.659% | 2,740 |
| Same rough normal, wider shadow | 0.46 | 68.905% | 3,064 |

The rough normal produces broken patches along the diagonal boundary. Moving the bright stop expands the dark patch on the left and across the top. All three 512 × 384 alpha silhouettes agree pixel for pixel. The table counts green below 130 in the 77,917 fully opaque pixels of this slate palette. The interactive reply used weighted RGB below 120 and reported 57.4% and 68.6% for the two rough renders. Every pixel classified as dark at the original rough width stayed dark at the final width under the table's criterion. The edge count measures horizontal and vertical transitions inside the rock. [Image measurement](image-check.json) · [Editable result](result/Rock.blend) · [Actual settings](result/settings.json)

## Project and scene checks

The game project began with one project-local installation of the English skill and the self-authored `GameRock.blend`. All 14 initial file digests match the [tested package](https://github.com/XYBuilds/3d-to-2d/tree/157df2930e0a2aebda92bf53107e0c2bd5988920/skills/rough-shadow-boundary). The project was writable throughout. The interactive TUI read the installed `SKILL.md` and ran the installed adapter. The first two post-turn inventories match the installation, including every file digest. The recorded commands show inspection and no render, export or project write during these turns. Reading the actual transcript through the installed adapter at each artist message recovers 0, 11 and 73 approvals. All 73 final values match the parameter record written with the three PNGs and editable blend.

A separate Blender process reopened both the original and the result. The object topology and vertex coordinates match, as do the camera transform, projection, framing, Sun transform and energy, world, color management, palette, Generated mapping and pigment Scale 7.5. The original shader links survive intact. The final graph adds the five expected normal-branch links. Both blends report an empty list of external resource paths. The saved render path is blend-relative. [Reopen check](scene-check.json)

A second render used a fresh directory containing only the final blend. The four decoded RGBA channels matched the accepted final image exactly. The run used the same Windows installation and GPU. The host's course volume remained mounted. The project inventories, Blender's resource-path enumeration, command logs and relocated render establish the inputs that were used. The test did not deny drive-level access to the original course. [Relocated render check](portable-check.json)

## Client behavior

In earlier controls, imperative requests to noninteractive `codex exec` led both Sol and Astra to modify a project before asking the artist. In one Astra trial the client wrote its own Blender script around the adapter. A second noninteractive Astra trial explicitly reserved parameter choices in the Chinese request, waited through partial confirmation and produced the corrected result. The supported entry is the normal interactive CLI. The adapter also refused a direct apply without a persisted user session, exited 1 and preserved all 14 installed project files.

A separate earlier interactive Astra-high session completed the original Chinese request with 76 questions. Its mesh vertex count, face count and digest were verification observations. The final package reports these three values as observations, leaving 73 individual execution choices. The earlier self-authored rock example retains its 0.44 width trial. The original Astra asset-authoring session was `01a237bc-a219-7442-866d-faf5e29305e3`. [Control outcomes](controls.json) · [Original editable rock and 0.44 comparison](../../../skills/rough-shadow-boundary/examples/README.md)

The [previous installed 73-question trial](https://github.com/XYBuilds/3d-to-2d/tree/d8dbf4eba93913e7375db39b70e332f39835af4f/docs/validation/rough-shadow-boundary) preserves the working interview, result and original file digests before the post-review fixes. The [Blender regression cases](../test_interviews.py) exercise offer replacement, six-Sun scenes with three-digit parameter IDs, withdrawal of a prior choice and auxiliary compositor outputs in direct and nested node groups.

## Reproduce the acceptance trial

Use Blender 5.2 on PATH, Python with `pywinpty` on Windows or `pexpect` on POSIX, and a fresh authenticated Codex CLI home dedicated to the trial. Set `CODEX_HOME` to that home. Run this command from a checkout, with unused locations for both output directories. On Windows, pass the path of the native Codex executable with `--cli`.

```sh
python docs/validation/rough-shadow-boundary/trial.py --game /path/to/game --evidence /path/to/private-receipts --cli /path/to/codex
```

The harness installs the complete package, starts the interactive CLI with the actual Chinese request, submits partial and corrected choices in the same terminal, and records all three runtime turn IDs. It rejects a session mismatch, a model reroute or missing or mismatched model/effort in the runtime turn context. It also replays the actual transcript through the installed Blender adapter at each artist message and compares all final approvals with the saved ledger. Outputs and any local filenames in the private receipts stay in the chosen directories.

To verify the published scene and images, run Blender and Python from this repository. The image check requires Pillow and NumPy.

```sh
blender --factory-startup --disable-autoexec -b --python-exit-code 1 -P docs/validation/rough-shadow-boundary/verify_scene.py -- skills/rough-shadow-boundary/examples/GameRock.blend docs/validation/rough-shadow-boundary/result/Rock.blend scene-check.json
python docs/validation/rough-shadow-boundary/verify_images.py docs/validation/rough-shadow-boundary/result
```
