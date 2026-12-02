"""Run the project-patched BlenderLore checkout with private output and English audio."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blenderlore", type=Path, required=True)
    parser.add_argument("--video", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--transcript",
        type=Path,
        required=True,
        help="English timed ASR from this original",
    )
    parser.add_argument(
        "--speech-note", default="", help="Observed limits of the original narration"
    )
    parser.add_argument("--blender", type=Path)
    parser.add_argument("--asset", type=Path)
    parser.add_argument("--extract-only", action="store_true")
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Resume an interrupted notes-only extraction in place",
    )
    args = parser.parse_args()
    if args.resume and (not args.extract_only or args.asset):
        parser.error(
            "--resume is supported for notes-only extraction without staged assets"
        )
    checkout = args.blenderlore.resolve()
    pinned = "1080b85faf561ba98fc1ad63238f4e9c00a32b6a"
    if (
        subprocess.check_output(
            ["git", "-C", checkout, "rev-parse", "HEAD"], text=True
        ).strip()
        != pinned
    ):
        parser.error("use the BlenderLore revision listed in README.md")
    here = Path(__file__).resolve().parent
    subprocess.run(
        ["git", "-C", checkout, "apply", "--reverse", "--check", here / "b471.patch"],
        check=True,
    )
    original = args.video.resolve(strict=True)
    if not original.stem.isdecimal() or original.parent.name == "朗读":
        parser.error("select the numbered B471 English original")
    transcript = args.transcript.resolve(strict=True)
    evidence = json.loads(transcript.read_text(encoding="utf-8"))
    with original.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if (
        evidence.get("source_sha256") != digest
        or evidence.get("language") != "en"
        or not isinstance(evidence.get("segments"), list)
    ):
        parser.error(
            "expected an English ASR result from the same original, with a segments list"
        )
    argv = [
        sys.executable,
        str(checkout / "run_codex.py"),
        "--video-file",
        str(original),
        "--title",
        f"B471 English original, lesson {original.stem}",
        "--output-dir",
        str(args.output.resolve()),
        "--model",
        "gpt-6.2-sol",
        "--asr-language",
        "en",
        "--transcript",
        str(transcript),
    ]
    if args.blender:
        argv.extend(["--blender", str(args.blender.resolve(strict=True))])
    if args.asset:
        argv.extend(["--asset", str(args.asset.resolve(strict=True))])
    if args.extract_only:
        argv.append("--extract-only")
    env = os.environ.copy()
    paths = [str(here)]
    if os.name == "nt":
        paths.append(str(here / "windows"))
    if env.get("PYTHONPATH"):
        paths.append(env["PYTHONPATH"])
    env.update(
        B471_SPEECH_NOTE=args.speech_note
        or (
            ""
            if evidence["segments"]
            else "English ASR found no timed speech. Use visual evidence and identify this limitation."
        ),
        B471_PROMPT=str(here / "extraction-prompt.txt"),
        B471_RESUME="1" if args.resume else "",
        B471_PATCH_SHA256=hashlib.sha256(
            (here / "b471.patch").read_bytes()
        ).hexdigest(),
        B471_PROMPT_SHA256=hashlib.sha256(
            (here / "extraction-prompt.txt").read_bytes()
        ).hexdigest(),
        B471_VIDEO_SHA256=digest,
        B471_ASR_SHA256=hashlib.sha256(transcript.read_bytes()).hexdigest(),
        PYTHONPATH=os.pathsep.join(paths),
        PYTHONUTF8="1",
        PYTHONDONTWRITEBYTECODE="1",
    )
    if os.name == "nt":
        sys.path.insert(0, str(here / "windows"))
    import fcntl

    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with (output.parent / ("." + output.name + ".b471.lock")).open("a+b") as lock:
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error("this run directory is already in use")
        if args.resume:
            # BlenderLore recreates this empty staging directory on each launch.
            # An extraction-only run has no staged assets to remove.
            staged = output / "linked_source"
            manifest = output / "launch_manifest.json"
            if staged.is_dir() and manifest.is_file() and not (output / "tutorial_manifest.json").exists():
                previous = json.loads(manifest.read_text(encoding="utf-8"))
                inputs = previous.get("b471_inputs", {})
                if previous.get("extract_only") and inputs and all(env.get(k) == v for k, v in inputs.items()):
                    if staged.is_symlink() or any(staged.iterdir()):
                        parser.error("the prior notes-only staging directory contains an unexpected input")
                    staged.rmdir()
        return subprocess.call(argv, env=env)


if __name__ == "__main__":
    raise SystemExit(main())
