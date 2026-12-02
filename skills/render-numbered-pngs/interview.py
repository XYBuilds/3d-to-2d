"""Read only explicit choices following this offer in the current persistent Codex CLI chat."""
from datetime import datetime, timedelta
import json
import os
from pathlib import Path
import re
import uuid


def session_file():
    session = uuid.UUID(os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID", ""))
    day = datetime.fromtimestamp((session.int >> 80) / 1000).date()
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    for offset in (0, -1, 1):
        directory = (day + timedelta(days=offset)).strftime("%Y/%m/%d")
        path = next((home / "sessions" / directory).glob(f"rollout-*-{session}.jsonl"), None)
        if path:
            return path, str(session)
    raise ValueError("No readable rollout for the current interactive Codex CLI session")


def choices(offer, rows):
    accepted = {}
    shown = False
    by_id = {row["id"]: row for row in rows}
    try:
        path, session = session_file()
        stream = path.open(encoding="utf-8")
    except (ValueError, OSError, OverflowError):
        return {}, "Inspection only. Start a persistent interactive Codex CLI in the game project."
    identity = False
    with stream:
        for raw in stream:
            try:
                event = json.loads(raw)
            except ValueError:
                continue
            msg = event.get("payload", {})
            if event.get("type") == "session_meta":
                identity = msg.get("id") == session and Path(msg["cwd"]).resolve() == Path.cwd().resolve()
            if not identity or event.get("type") != "response_item" or msg.get("type") != "message":
                continue
            parts = msg.get("content", [])
            if msg.get("role") == "assistant" and msg.get("phase") == "final_answer":
                reply = "\n".join(p["text"] for p in parts if p.get("type") == "output_text")
                lines = {line.strip() for line in reply.splitlines()}
                if offer in lines and all(row["line"] in lines for row in rows):
                    shown = True
                elif re.search(r"(?m)^PNG-[a-f0-9]{16}\s*$", reply):
                    # A different complete proposal supersedes this one.
                    shown = False
                    accepted.clear()
            elif msg.get("role") == "user" and shown:
                reply = "\n".join(p["text"] for p in parts if p.get("type") == "input_text")
                clauses = [c.strip() for c in re.split(r"[;；\n]", reply) if c.strip()]
                parsed = [re.fullmatch(r"(?:Confirm|确认)\s+(P\d{2})(?:\s*[-–至]\s*(P\d{2}))?(?:\s*=\s*(.+))?", c, re.I) for c in clauses]
                if not parsed or any(m is None for m in parsed):
                    # A free-form correction may supersede a choice. Ask for explicit choices again.
                    accepted.clear()
                    continue
                for match in parsed:
                    start, end, replacement = match.groups()
                    start, end = start.upper(), (end or start).upper()
                    if start not in by_id or end not in by_id or start > end or (replacement and start != end):
                        accepted.clear()
                        break
                    for key, row in by_id.items():
                        if start <= key <= end:
                            if replacement:
                                accepted[key] = replacement.strip()
                            elif key not in accepted and row["value"] is not None:
                                accepted[key] = row["value"]
    return accepted, "Offer displayed" if shown else "Waiting for a complete offer in this chat"
