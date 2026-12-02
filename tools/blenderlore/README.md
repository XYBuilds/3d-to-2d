# B471 English lesson runs

This project uses the visual extraction workflow in [BlenderLore](https://github.com/FreedomIntelligence/BlenderLore/tree/1080b85faf561ba98fc1ad63238f4e9c00a32b6a). The project patch passes `-m gpt-6.2-sol -c model_reasoning_effort="high"` to the Codex processes for tutorial extraction, replay code generation and visual review. Each turn stores its process arguments, exit status, thread ID, prompt and reported usage in the private run directory. These records identify the requested CLI configuration. The provider does not attest to its internal runtime configuration in the usage event.

The patch modifies upstream extraction, prompt rendering, replay transport and recovery for B471. Its upstream portions are distributed under the [BlenderLore Apache 2.0 license](LICENSE-BlenderLore.txt).

## Prepare the checkout

Use Python 3.11 or newer, Git, an authenticated Codex CLI, FFmpeg and FFprobe on PATH. Full replay also needs Blender. Clone a dedicated checkout and install its Python requirements in your chosen project environment. From this repository:

```sh
git clone https://github.com/FreedomIntelligence/BlenderLore.git ../BlenderLore-b471
git -C ../BlenderLore-b471 checkout --detach 1080b85faf561ba98fc1ad63238f4e9c00a32b6a
git -C ../BlenderLore-b471 apply --check ../3d-to-2d/tools/blenderlore/b471.patch
git -C ../BlenderLore-b471 apply ../3d-to-2d/tools/blenderlore/b471.patch
python -m pip install -r ../BlenderLore-b471/requirements.txt
```

The commands assume this repository's checkout is named `3d-to-2d`. Use an absolute patch path for another layout. On Windows, place the native `codex.exe` directory first on PATH. The launcher sets UTF-8 and supplies byte-range locking on Windows for the upstream replay ledger.

## Supply the original and its narration

In an environment with faster-whisper and the Hugging Face CLI installed, download the pinned model into your private workspace and transcribe one original. For CUDA, add `--device cuda` with the required CUDA runtime available. CPU mode uses int8. Cues ending after the audio duration are clipped to that duration and their original end times are recorded.

```sh
hf download Systran/faster-whisper-small.en --revision d1d751a5f8271d482d14ca55d9e2deeebbae577f --local-dir /private/small.en
python tools/blenderlore/transcribe.py --model-dir /private/small.en --video /private/B471/25.mp4 --output /private/asr/25.json
```


Use the numbered file directly inside the B471 English course folder. Prepare timed speech recognition from that file with the explicit language `en` and transcription mode. The pilot used faster-whisper with `Systran/faster-whisper-small.en`. The run evidence records its revision, decoding options and digest. Save the private UTF-8 transcript JSON in this form. An ASR result with no usable speech can carry an empty `segments` list. For sparsely narrated demonstrations, pass `--speech-note` with the observed extent of reliable speech. The extractor receives this note along with the individual timed cues.

```json
{
  "source_name": "25.mp4",
  "source_sha256": "<SHA-256 of the original file>",
  "model": "Systran/faster-whisper-small.en",
  "language": "en",
  "task": "transcribe",
  "segments": [{"start_sec": 0.0, "end_sec": 2.0, "text": "<English narration>"}]
}
```

## Run a lesson

Choose a fresh output path outside the BlenderLore checkout. Use a new basename as well, since BlenderLore places its cache under the sibling `.video-tutorial-cache/<basename>`. The project checks that the transcript identifies the same original. BlenderLore combines the timed narration with contact sheets and returns to full frames before drafting the English document. [Extraction instruction](extraction-prompt.txt)

```sh
python tools/blenderlore/run.py --blenderlore ../BlenderLore-b471 --video "/private/B471/25.mp4" --transcript "/private/asr/25.json" --output "/private/runs/lesson25" --blender "/path/to/blender" --asset "/private/start.blend"
```

If a notes-only run was interrupted, repeat its command with `--resume` and the same output directory. The entry point checks the launch inputs and patch, and accepts earlier responses whose exact bytes and successful Codex process receipts still match within that run. Each new run starts with fresh model calls. A full replay needs a fresh output directory.

The pilot uses the project's own neutral sphere fixture. Retrieve `prototype/lesson25/start.blend` from project Git commit `96cf0f2` to match that input. Its SHA-256 is `641ee83212d6e24df750d5805b5d890750ec81fa40f52248b914c7eabe13ca9e`. Other lessons can use `--extract-only` and omit `--asset` and `--blender` for source notes.

## Publish and check evidence

```sh
python tools/blenderlore/publish.py --run "/private/runs/lesson25" --transcript "/private/asr/25.json" --destination "/private/export/25"
```

Publish the resulting `README.md` and `run.json` together under `docs/lessons/NN/` after checking the content against the original. The exporter checks the original and transcript identity, completed tutorial hashes, run-local extraction calls, the model and effort arguments on each process, and the actual English ASR status, including a visual-only run when ASR yielded no usable speech. A full replay also requires generation and visual review receipts. Use a fresh export directory to protect reviewed notes.

The private run retains the complete prompts under `.control/turns/`, including the actual narration and attached-frame list, and the original illustrated package. The SHA-256 in each public turn identifies its exact private prompt. Keep private source frames, raw transcripts and third-party course assets on the maintainer's machine.
