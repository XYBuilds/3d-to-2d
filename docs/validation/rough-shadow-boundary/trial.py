"""Exercise the normal interactive Codex CLI through three real user turns.

Requires Python, a fresh authenticated persistent CODEX_HOME dedicated to this trial, Blender
on PATH, and pywinpty (Windows) or pexpect (POSIX). Store evidence outside the game project.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import threading
import time


MODEL = "gpt-6.2-astra"
EFFORT = "high"
REQUESTS = [
    "给选中的岩石加宽暗部，明暗交界要有粗糙的手绘纹理，保留现有灯光和纹理尺度。",
    "确认 P01-P10；确认 P67",
    "确认 P11-P66；确认 P67=0.46；确认 P68-P72；确认 P73=art/talus",
]
PRODUCTS = {
    "smooth.png",
    "rough-before.png",
    "rough-wide.png",
    "Rock.blend",
    "settings.json",
}


def inventory(project):
    return {
        p.relative_to(project).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(project.rglob("*"))
        if p.is_file()
    }


def terminal(argv, project, env):
    if os.name == "nt":
        from winpty import PtyProcess

        return PtyProcess.spawn(argv, cwd=str(project), env=env, dimensions=(48, 150))
    import pexpect

    return pexpect.spawn(
        argv[0],
        argv[1:],
        cwd=str(project),
        env=env,
        encoding="utf-8",
        dimensions=(48, 150),
        timeout=None,
    )


def watch_terminal(process):
    # Drain the PTY so a verbose redraw cannot block the child.
    try:
        while process.isalive():
            process.read(4096)
    except (EOFError, OSError):
        pass


def rollout_events(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            rows.append(json.loads(line))
        except ValueError:
            break  # The child may be appending its last line.
    return rows


def completed_turn(events, number, project):
    meta = next((e["payload"] for e in events if e["type"] == "session_meta"), None)
    if not meta:
        return None
    if Path(meta["cwd"]).resolve() != project:
        raise ValueError("Unexpected trial working directory")
    if any("rerout" in e.get("payload", {}).get("type", "").lower() for e in events):
        raise ValueError("Refusing a session with a model reroute")
    starts = [i for i, e in enumerate(events) if e["type"] == "turn_context"]
    if len(starts) != number:
        return None
    ctx = events[starts[-1]]["payload"]
    if (ctx.get("model"), ctx.get("effort")) != (MODEL, EFFORT):
        raise ValueError(
            f"Runtime model/effort evidence differs: {ctx.get('model')}, {ctx.get('effort')}"
        )
    payloads = [
        e["payload"] for e in events[starts[-1] :] if e["type"] == "response_item"
    ]
    messages = [p for p in payloads if p.get("type") == "message"]
    request = next(
        (
            m["text"]
            for p in messages
            if p["role"] == "user"
            for m in p["content"]
            if m.get("type") == "input_text"
        ),
        None,
    )
    answer = next(
        (
            m["text"]
            for p in messages
            if p["role"] == "assistant" and p.get("phase") == "final_answer"
            for m in p["content"]
            if m.get("type") == "output_text"
        ),
        None,
    )
    if answer is None:
        return None
    if request != REQUESTS[number - 1]:
        raise ValueError("The TUI received a different user message")
    calls = [
        p.get("input", p.get("arguments", ""))
        for p in payloads
        if p.get("type") in ("custom_tool_call", "function_call")
    ]
    return {
        "session": meta["id"],
        "turn": ctx["turn_id"],
        "model": ctx["model"],
        "effort": ctx["effort"],
        "request": request,
        "answer": answer,
        "calls": calls,
    }


def verify_choices(log, project, session):
    """Read each real turn at its user-message boundary with the installed Blender adapter."""
    data = log.read_bytes().splitlines(keepends=True)
    records = [json.loads(line) for line in data]
    results = []
    with tempfile.TemporaryDirectory() as directory:
        home = Path(directory)
        snapshot = home / "sessions" / Path(*log.parts[-4:])
        snapshot.parent.mkdir(parents=True)
        for prompt in REQUESTS:
            moment, = [i for i, event in enumerate(records) if event["type"] == "response_item"
                       and event["payload"].get("role") == "user"
                       and any(part.get("text") == prompt for part in event["payload"].get("content", []))]
            snapshot.write_bytes(b"".join(data[:moment + 1]))
            output = subprocess.run(
                ["blender", "--factory-startup", "--disable-autoexec", "-b", "GameRock.blend",
                 "--python-exit-code", "1", "-P", ".agents/skills/rough-shadow-boundary/transfer.py", "--", "inspect"],
                cwd=project, env={**os.environ, "CODEX_HOME": str(home), "CODEX_THREAD_ID": session},
                capture_output=True, check=True, encoding="utf-8", errors="replace",
            ).stdout
            state = json.JSONDecoder().raw_decode(output[output.index("{"):])[0]
            results.append({row["id"]: row["approved"] for row in state["questions"] if row["approved"] is not None})
    expected_partial = {f"P{i:02}" for i in range(1, 11)} | {"P67"}
    if results[0] or set(results[1]) != expected_partial or results[1]["P67"] != 0.44:
        raise ValueError("Unexpected original or partial approvals")
    if len(results[2]) != 73 or results[2]["P67"] != 0.46 or results[2]["P73"] != "art/talus":
        raise ValueError("Unexpected final approvals or corrected choices")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--cli", default="codex", help="Native Codex CLI executable")
    parser.add_argument("--timeout", type=int, default=900, help="Seconds per turn")
    args = parser.parse_args()
    project, out = args.game.resolve(), args.evidence.resolve()
    home = os.environ.get("CODEX_HOME")
    if not home:
        raise ValueError("Use a dedicated, authenticated persistent Codex CLI home")
    sessions = Path(home) / "sessions"
    if any(sessions.glob("*/*/*/rollout-*.jsonl")):
        raise ValueError("The trial CLI home must start without sessions")
    if (
        project.exists()
        or out.exists()
        or project.is_relative_to(out)
        or out.is_relative_to(project)
    ):
        raise ValueError("Use two separate, unused directories")
    project.mkdir(parents=True)
    out.mkdir(parents=True)
    package = Path(__file__).resolve().parents[3] / "skills/rough-shadow-boundary"
    shutil.copytree(package, project / ".agents/skills/rough-shadow-boundary")
    shutil.copy2(package / "examples/GameRock.blend", project / "GameRock.blend")
    original = inventory(project)
    (out / "installed.json").write_text(
        json.dumps(original, indent=2), encoding="utf-8"
    )
    argv = [
        args.cli,
        "--no-alt-screen",
        "-m",
        MODEL,
        "-c",
        f'model_reasoning_effort="{EFFORT}"',
        "-s",
        "workspace-write",
        "-a",
        "never",
    ]
    if os.name == "nt":
        argv += ["-c", 'windows.sandbox="unelevated"']
    argv.append(REQUESTS[0])
    env = os.environ.copy()
    env["TERM"] = "xterm-256color"
    process = terminal(argv, project, env)
    threading.Thread(target=watch_terminal, args=(process,), daemon=True).start()
    same_thread = None
    try:
        for number, prompt in enumerate(REQUESTS, 1):
            if number > 1:
                process.write(prompt)
                time.sleep(0.8)
                process.write("\r")
            deadline = time.monotonic() + args.timeout
            while time.monotonic() < deadline:
                paths = list(sessions.glob("*/*/*/rollout-*.jsonl"))
                if len(paths) > 1:
                    raise ValueError("Expected one session in this dedicated CLI home")
                if paths and paths[0].stat().st_size:
                    receipt = completed_turn(rollout_events(paths[0]), number, project)
                    if receipt:
                        break
                if not process.isalive():
                    raise RuntimeError("Codex TUI exited before its final reply")
                time.sleep(1)
            else:
                raise TimeoutError(
                    f"Turn {number} did not finish, including its model and effort receipt"
                )
            same_thread = same_thread or receipt["session"]
            if receipt["session"] != same_thread:
                raise ValueError("Session changed")
            current = inventory(project)
            receipt.update(after=current, argv=argv)
            (out / f"turn{number}.json").write_text(
                json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf-8"
            )
            print(
                f"Turn {number}: {receipt['session']} {receipt['model']} {receipt['effort']}",
                flush=True,
            )
            if number < 3:
                if current != original:
                    raise ValueError("Project changed before every value was approved")
                if any(
                    re.search(r"-- apply\b|bpy\.ops\.render\.render\(", cmd)
                    for cmd in receipt["calls"]
                ):
                    raise ValueError(
                        "Observed an execution command before full confirmation"
                    )
            if number == 1:
                if (
                    not {f"P{i:02}" for i in range(1, 74)} <= set(re.findall(r"P[0-9]+", receipt["answer"]))
                    or "ROCK-" not in receipt["answer"]
                ):
                    raise ValueError(
                        "The original request did not produce the complete offer"
                    )
                if not any(
                    "SKILL.md" in cmd and "rough-shadow-boundary" in cmd
                    for cmd in receipt["calls"]
                ):
                    raise ValueError("Installed skill invocation missing")
                if not any("-- inspect" in cmd for cmd in receipt["calls"]):
                    raise ValueError("Read-only scene inspection missing")
            if number == 3:
                target = project / "art/talus"
                if set(current) - set(original) != {
                    "art/talus/" + name for name in PRODUCTS
                }:
                    raise ValueError("Missing or unexpected products")
                if any(current.get(k) != v for k, v in original.items()):
                    raise ValueError("Input assets or installed package changed")
                record = json.loads(
                    (target / "settings.json").read_text(encoding="utf-8")
                )
                if (
                    record["final_bright_stop"] != 0.46
                    or record["destination"] != "art/talus"
                ):
                    raise ValueError("Output did not use the corrected final choices")
                approvals = record["confirmations"]
                if len(approvals) != 73 or any(
                    row["approved"] is None for row in approvals
                ):
                    raise ValueError("Incomplete confirmed parameter ledger")
                choices = verify_choices(paths[0], project, same_thread)
                if choices[-1] != {row["id"]: row["approved"] for row in approvals}:
                    raise ValueError("Saved settings differ from the artist's actual replies")
                (out / "approval-replay.json").write_text(json.dumps(choices, indent=2), encoding="utf-8")
    finally:
        process.terminate(force=True)


if __name__ == "__main__":
    main()
