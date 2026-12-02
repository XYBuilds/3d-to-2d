"""Store local per-process evidence next to the run. Prompts can contain private course material."""

import hashlib
import json
import os
import subprocess
import time
from pathlib import Path


def run_turn(argv, *, stage, **kwargs):
    root = Path(os.environ["VIDEO2BLENDER_OUTPUT_ROOT"]) / ".control" / "turns"
    root.mkdir(parents=True, exist_ok=True)
    prefix = f"{time.time_ns()}-{os.getpid()}"
    prompt = kwargs["input"].encode("utf-8")
    (root / (prefix + ".prompt.txt")).write_bytes(prompt)
    process = subprocess.Popen(
        argv,
        **{k: v for k, v in kwargs.items() if k not in {"input", "timeout", "check"}},
        stdin=subprocess.PIPE,
    )
    try:
        stdout, stderr = process.communicate(kwargs["input"], timeout=kwargs["timeout"])
    except subprocess.TimeoutExpired:
        process.kill()
        process.communicate()
        raise
    events = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") in {
            "thread.started",
            "turn.completed",
            "turn.failed",
            "model.rerouted",
            "model.reroute",
            "model_reroute",
        }:
            events.append(event)
    receipt = {
        "stage": stage,
        "pid": process.pid,
        "argv": argv,
        "prompt_sha256": hashlib.sha256(prompt).hexdigest(),
        "exit": process.returncode,
        "events": events,
    }
    os.environ["B471_TURN_RECEIPT"] = prefix + ".json"
    (root / (prefix + ".json")).write_text(
        json.dumps(receipt, indent=2), encoding="utf-8"
    )
    (root / (prefix + ".stderr.txt")).write_text(stderr, encoding="utf-8")
    return subprocess.CompletedProcess(argv, process.returncode, stdout, stderr)


def bind_response(stage, response):
    """Link exactly the validated cached response to the process that returned it."""
    control = Path(os.environ["VIDEO2BLENDER_OUTPUT_ROOT"]) / ".control"
    receipt_name = os.environ["B471_TURN_RECEIPT"]
    record = {
        "response": response.name,
        "response_sha256": hashlib.sha256(response.read_bytes()).hexdigest(),
        "receipt": receipt_name,
        "receipt_sha256": hashlib.sha256(
            (control / "turns" / receipt_name).read_bytes()
        ).hexdigest(),
    }
    directory = control / "accepted"
    directory.mkdir(exist_ok=True)
    temp = directory / (stage + ".tmp")
    temp.write_text(json.dumps(record), encoding="utf-8")
    temp.replace(directory / (stage + ".json"))


def bound_receipt(binding, responses, turns):
    record = json.loads(binding.read_text(encoding="utf-8"))
    for folder, field in [(responses, "response"), (turns, "receipt")]:
        filename = record[field]
        if Path(filename).name != filename or not filename.endswith(".json"):
            raise ValueError(f"unexpected filename in {binding.name}")
        if (
            hashlib.sha256((folder / filename).read_bytes()).hexdigest()
            != record[field + "_sha256"]
        ):
            raise ValueError(f"changed {field} for {binding.name}")
    return turns / record["receipt"]


def can_resume(stage, response):
    control = Path(os.environ["VIDEO2BLENDER_OUTPUT_ROOT"]) / ".control"
    binding = control / "accepted" / (stage + ".json")
    if not binding.exists() or not response.exists():
        return False
    record = json.loads(binding.read_text(encoding="utf-8"))
    if record["response"] != response.name:
        return False
    bound_receipt(binding, response.parent, control / "turns")
    return True
