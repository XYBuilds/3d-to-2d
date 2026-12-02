"""Create a private, source-bound English ASR input for one B471 original."""

import argparse
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

MODEL = "Systran/faster-whisper-small.en"
REVISION = "d1d751a5f8271d482d14ca55d9e2deeebbae577f"
MODEL_SHA256 = "62b2a45b05ee59acb4a5341b33ee35e041395d378d418a18acfe4c9e768ee37a"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--video", type=Path, required=True)
    parser.add_argument("--model-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("choose a new output file to retain the previous ASR evidence")
    if digest(args.model_dir / "model.bin") != MODEL_SHA256:
        parser.error(f"expected the model weights for {MODEL} at {REVISION}")

    from faster_whisper import WhisperModel

    precision = "int8_float16" if args.device == "cuda" else "int8"
    model = WhisperModel(
        str(args.model_dir), device=args.device, compute_type=precision, cpu_threads=6
    )
    segments, info = model.transcribe(
        str(args.video), language="en", task="transcribe", vad_filter=True, beam_size=5
    )
    duration = round(info.duration, 3)
    rows, clipped = [], []
    for segment in segments:
        text = segment.text.strip()
        if not text:
            continue
        start, end = round(segment.start, 3), round(segment.end, 3)
        if end > duration:
            clipped.append({"segment_index": len(rows), "original_end_sec": end})
            end = duration
        if not 0 <= start < end <= duration:
            raise ValueError(
                f"invalid ASR interval {start}–{end} for a {duration} s source"
            )
        rows.append({"start_sec": start, "end_sec": end, "text": text})
    record = dict(
        source_name=args.video.name,
        source_sha256=digest(args.video),
        language="en",
        task="transcribe",
        model=MODEL,
        model_revision=REVISION,
        model_sha256=MODEL_SHA256,
        asr_version=version("faster-whisper"),
        device=args.device,
        compute_type=precision,
        beam_size=5,
        vad_filter=True,
        duration_sec=duration,
        created_utc=datetime.now(timezone.utc).isoformat(),
        segments=rows,
    )
    if clipped:
        record["asr_end_times_clipped_to_source_duration"] = clipped
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        "w", encoding="utf-8", dir=args.output.parent, delete=False
    ) as stream:
        temp = Path(stream.name)
        json.dump(record, stream, indent=2, ensure_ascii=False)
    try:
        args.output.hardlink_to(temp)
    finally:
        temp.unlink()


if __name__ == "__main__":
    main()
