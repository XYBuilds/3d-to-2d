"""Export an English note and compact process evidence from a completed private run."""

from b471_turn import bound_receipt

import argparse
import hashlib
import json
from pathlib import Path
import re


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def checked_turn(path, mapping):
    turn = read(path)
    argv = turn["argv"]
    config = argv[argv.index("-c") + 1]
    model = argv[argv.index("-m") + 1]
    if model != "gpt-6.2-sol" or config != 'model_reasoning_effort="high"':
        raise ValueError(f"unexpected model invocation in {path.name}")
    events = turn["events"]
    completed = [e["usage"] for e in events if e["type"] == "turn.completed"]
    started = [e["thread_id"] for e in events if e["type"] == "thread.started"]
    if (
        turn["exit"]
        or len(completed) != 1
        or len(started) != 1
        or any("rerout" in e["type"] for e in events)
    ):
        raise ValueError(f"unsuccessful model invocation in {path.name}")
    if digest(path.with_suffix(".prompt.txt")) != turn["prompt_sha256"]:
        raise ValueError(f"prompt digest differs in {path.name}")
    return {
        "stage": mapping.get(turn["stage"], turn["stage"]),
        "process_id": turn["pid"],
        "thread_id": started[0],
        "model_argv": ["-m", model, "-c", config],
        "attached_images": argv.count("--image"),
        "prompt_sha256": turn["prompt_sha256"],
        "usage": completed[0],
        "exit": turn["exit"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", required=True, type=Path)
    parser.add_argument("--transcript", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    args = parser.parse_args()
    run = args.run
    manifest = read(run / "tutorial_manifest.json")
    speech = read(args.transcript)
    if manifest["status"] != "complete":
        parser.error("a completed tutorial extraction is required")
    cache = (
        run.parent
        / ".video-tutorial-cache"
        / run.name
        / (manifest["source"]["sha256"][:20] + "-" + manifest["profile"])
    )
    transcript_record = read(cache / "transcript.json")
    # Both modes occur in the pilot series: the first pilot allowed the upstream ASR fallback.
    valid_keys = set()
    for provided_only in (True, False):
        key = {
            "provided": digest(args.transcript),
            "language": "en",
            "provided_only": provided_only,
            "platform": [],
        }
        serialized = json.dumps(key, sort_keys=True, separators=(",", ":")).encode(
            "utf-8"
        )
        valid_keys.add(hashlib.sha256(serialized).hexdigest())
    if transcript_record["key"] not in valid_keys:
        parser.error("ASR digest differs from the transcript used during extraction")
    accepted = transcript_record["value"]
    if accepted["status"] != manifest["transcript_status"] or accepted[
        "source"
    ] not in {"provided", "none"}:
        parser.error(
            "the accepted narration must be the supplied English ASR or explicitly unavailable"
        )
    if (
        manifest["source"]["sha256"] != speech["source_sha256"]
        or speech["language"] != "en"
    ):
        parser.error("ASR source or language mismatch")
    for field, name in [
        ("tutorial_sha256", "tutorial.md"),
        ("steps_sha256", "steps_verified.json"),
    ]:
        if digest(run / name) != manifest[field]:
            parser.error(f"{name} no longer matches the completed run")
    usage = manifest["model_usage"]
    if manifest["provider"] != "codex-cli" or manifest["model"] != "gpt-6.2-sol":
        parser.error("expected fresh, pinned Codex turns for this run")
    replay = run / "api_usage.jsonl"
    mapping = {}
    if replay.exists():
        entries = [
            json.loads(line)
            for line in replay.read_text(encoding="utf-8").splitlines()
            if line
        ]
        mapping = {e["logical_call_id"]: e["stage"] for e in entries}
    turn_dir = run / ".control" / "turns"
    files = sorted(turn_dir.glob("*.json"))
    bindings = sorted((run / ".control" / "accepted").glob("*.json"))
    if bindings:
        selected = [bound_receipt(b, cache / "responses", turn_dir) for b in bindings]
        replay_files = [p for p in files if read(p)["stage"] in mapping]
        files = sorted(selected + replay_files)
    elif usage["cache_hits"]:
        parser.error("resumed extraction has no run-local evidence bindings")
    turns = [checked_turn(f, mapping) for f in files]
    stages = [t["stage"] for t in turns]
    extracted = [s for s in stages if s not in mapping.values()]
    if len(extracted) != usage["reported_calls"] + usage["cache_hits"] or not {
        "outline-0",
        "review-0",
        "document",
        "rubric",
    } <= set(stages):
        parser.error("extraction telemetry is incomplete")
    plan = read(run / "launch_manifest.json")
    if not plan["extract_only"] and not {"codegen", "visual_review"} <= set(stages):
        parser.error("a full replay requires both generation and visual review turns")
    note = (run / "tutorial.md").read_text(encoding="utf-8")
    # A timestamp is portable. Source frames and learner input paths are private.
    note = re.sub(
        r"!\[[^\]]*\]\([^\n]*?/frame_(\d+)\.jpg\)",
        lambda m: f"Original frame at {int(m[1]) / 1000:.3f} s.",
        note,
    )
    note = re.sub(r"`tutorial_package/[^`]+?/input/([^`]+)`", r"`\1`", note)
    if "![" in note or "tutorial_package/" in note:
        parser.error("inspect and resolve remaining private package references")
    here = Path(__file__).parent
    first_prompt = files[0].with_suffix(".prompt.txt").read_text(encoding="utf-8")
    instruction = (here / "extraction-prompt.txt").read_text(encoding="utf-8").strip()
    if instruction not in first_prompt:
        parser.error(
            "the recorded extraction prompt differs from the project instruction"
        )
    speech_note_match = re.search(
        r'"speech_evidence":\s*("(?:[^"\\]|\\.)*")', first_prompt
    )
    speech_note = json.loads(speech_note_match[1]) if speech_note_match else ""
    if not accepted["segments"]:
        speech_note = (
            speech_note
            or "English ASR supplied no usable speech. The note relies on visual evidence."
        )
    if speech_note:
        note += "\n\nNarration evidence: " + speech_note
    evidence = {
        "source": manifest["source"],
        "original_filename": speech["source_name"],
        "upstream_revision": "1080b85faf561ba98fc1ad63238f4e9c00a32b6a",
        "extraction_instruction": instruction,
        "instruction_sha256_utf8": hashlib.sha256(
            instruction.encode("utf-8")
        ).hexdigest(),
        "speech_status": accepted["status"],
        "speech_note": speech_note,
        "accepted_speech_segments": len(accepted["segments"]),
        "first_accepted_start_s": accepted["segments"][0]["start_sec"]
        if accepted["segments"]
        else None,
        "last_accepted_end_s": accepted["segments"][-1]["end_sec"]
        if accepted["segments"]
        else None,
        "tutorial_sha256": manifest["tutorial_sha256"],
        "steps_sha256": manifest["steps_sha256"],
        "asr": {
            key: speech[key]
            for key in (
                "language",
                "task",
                "model",
                "model_revision",
                "model_sha256",
                "asr_version",
                "device",
                "compute_type",
                "beam_size",
                "vad_filter",
                "duration_sec",
                "created_utc",
                "asr_end_times_clipped_to_source_duration",
            )
            if key in speech
        },
        "asr_sha256": digest(args.transcript),
        "speech_segment_count": len(speech["segments"]),
        "profile": manifest["profile"],
        "extract_only": plan["extract_only"],
        "counts": manifest["counts"],
        "usage": usage,
        "turns": turns,
    }
    out = args.destination
    out.mkdir(parents=True, exist_ok=True)
    if any((out / name).exists() for name in ("README.md", "run.json")):
        parser.error("choose an empty destination to preserve reviewed notes")
    (out / "run.json").write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (out / "README.md").write_text(
        note.rstrip() + "\n\n[Run evidence](run.json)\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
