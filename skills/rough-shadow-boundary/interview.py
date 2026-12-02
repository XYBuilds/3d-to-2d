"""Build the offer and read confirmations from this Codex CLI session only."""
from datetime import datetime, timedelta
import hashlib
import json
import os
from pathlib import Path
import re
import uuid


def proposal(scene):
    rows = []
    def add(name, value, source="project", key=None):
        rows.append({"id": f"P{len(rows)+1:02d}", "name": name, "value": value, "source": source, "key": key})

    add("Visual goal", "Apply a rough light–shadow boundary, then compare at the selected dark width", "method proposal")
    add("Input blend", scene["source"])
    add("Selected object", scene["object"])
    add("Material", scene["material"])
    add("Retain mesh geometry", scene["mesh"]["name"])
    add("Retain object transform", scene["mesh"]["matrix_world"])
    add("Frame", scene["frame"])
    add("Engine", scene["engine"])
    for key,value in scene["camera"].items():
        add(f"Camera {key}",value)
    for light in scene["lights"]:
        for key,value in light.items():
            add(f"{light['object']}: {key}",value,"project; proposed to retain")
    for key,value in scene["world"].items():
        add(f"World {key}",value,"project; proposed to retain")
    for group in ("render","display"):
        for key,value in scene[group].items():
            add(f"{group.title()} {key}",value)
    add("Texture coordinates", scene["texture"]["coordinates"])
    add("Mapping type", scene["texture"]["mapping_type"])
    for key,value in scene["texture"]["mapping"].items():
        add(f"Mapping {key}",value,"project; proposed to retain")
    add("Pigment Noise Texture Scale",scene["texture"]["pigment_scale"],"project; proposed to retain")
    add("Lighting ramp interpolation",scene["ramp"]["interpolation"])
    for label,(position,color) in zip(("Dark","Bright"),scene["ramp"]["stops"]):
        add(f"{label} stop original position",position)
        add(f"{label} stop color",color)
    add("Noise dimensions","3D","sphere at 00:38")
    add("Noise type","fBM","tested rock")
    add("Noise Normalize",True,"tested rock")
    add("Noise Lacunarity",2,"tested rock")
    add("Noise Scale",4.7,"sphere at 00:38","noise_scale")
    add("Noise Detail",15.0,"sphere at 00:38","noise_detail")
    add("Noise Roughness",0.5,"tested rock; sphere label clipped","noise_roughness")
    add("Noise Distortion",0,"sphere at 00:38","noise_distortion")
    add("Mix mode","Linear Light","sphere at 00:38")
    add("Clamp",False,"sphere at 00:38")
    add("Linear Light Fac",0.48,"tested rock","linear_light_fac")
    add("Voronoi dimensions","4D","sphere at 00:38")
    add("Voronoi feature","F1","sphere at 00:38")
    add("Voronoi distance","Minkowski","sphere at 00:38")
    add("Voronoi Normalize",False,"tested rock")
    add("Voronoi Detail",0,"tested rock")
    add("Voronoi W",-0.1,"sphere at 00:38","voronoi_w")
    add("Voronoi Scale",2.3,"sphere at 00:38","voronoi_scale")
    add("Voronoi Exponent",0.5,"sphere at 00:38","voronoi_exponent")
    add("Voronoi Randomness",1.0,"tested rock; sphere label clipped","voronoi_randomness")
    old=scene["ramp"]["stops"][1][0]
    add("Final bright stop",0.44 if old < 0.44 else round((old+1)/2,6),
        "tested rock" if old < 0.44 else "proposed trial position","bright_stop")
    for filename in ("smooth.png","rough-before.png","rough-wide.png","Rock.blend","settings.json"):
        add("Create output",filename,"method output")
    add("New project-relative output directory",None,"user must supply","destination")
    signature = hashlib.sha256(json.dumps([scene["source_sha256"],rows],sort_keys=True).encode()).hexdigest()[:16]
    return "ROCK-" + signature, rows


def current_rollout():
    session = os.environ.get("CODEX_THREAD_ID") or os.environ.get("CODEX_SESSION_ID", "")
    try:
        session = uuid.UUID(session)
    except ValueError:
        return None
    home = Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")
    root = home / "sessions"
    # The CLI places UUIDv7 rollouts in a local-date directory. Also handle UTC midnight crossings.
    day = datetime.fromtimestamp((session.int >> 80) / 1000).date()
    for offset in (0,-1,1):
        folder = root / (day+timedelta(days=offset)).strftime("%Y/%m/%d")
        match = next(folder.glob(f"rollout-*-{session}.jsonl"),None)
        if match:
            return match
    return None


def read_choices(message, rows, by_id, accepted):
    clauses = [c.strip() for c in re.split(r"[\n；;]", message) if c.strip()]
    for clause in clauses:
        match = re.fullmatch(r"(?:确认|Confirm)\s+(P\d+)(?:\s*[-–至]\s*(P\d+))?(?:\s*=\s*(.+))?", clause, re.I)
        if not match:
            return False
        start, end, replacement = match.groups()
        start, end = start.upper(), (end or start).upper()
        if start not in by_id or end not in by_id or (replacement and start != end):
            return False
        first, last = int(start[1:]), int(end[1:])
        if first > last:
            return False
        for row in rows[first - 1:last]:
            identifier = row["id"]
            value = accepted.get(identifier, row["value"])
            if replacement is not None:
                if row["key"] == "destination":
                    value = replacement.strip()
                    if not re.fullmatch(r"[\w./\\-]+", value):
                        try:
                            value = json.loads(value)
                        except ValueError:
                            return False
                        if not isinstance(value, str):
                            return False
                elif row["key"] is not None:
                    try:
                        value = float(replacement)
                    except ValueError:
                        return False
                elif replacement != str(row["value"]):
                    return False
            if value is not None:
                accepted[identifier] = value
    return bool(clauses)


def accepted_values(offer, rows):
    """Recognize displayed offers and explicit approval lines, only after an assistant final reply."""
    try:
        path = current_rollout()
        if not path:
            return {}, "Current persistent Codex CLI session unavailable"
        stream = path.open(encoding="utf-8")
    except (ValueError, OSError, OverflowError):
        return {}, "Current persistent Codex CLI session inaccessible"
    accepted = {}
    offered = False
    clarification = False
    by_id = {row["id"]:row for row in rows}
    with stream:
        for line in stream:
            try:
                event = json.loads(line)
            except ValueError:
                continue
            payload = event.get("payload",{})
            if event.get("type") == "session_meta" and Path(payload["cwd"]).resolve() != Path.cwd().resolve():
                return {}, "Session working directory differs from this project"
            if event.get("type") != "response_item" or payload.get("type") != "message":
                continue
            role = payload.get("role")
            if role == "assistant" and payload.get("phase") == "final_answer":
                reply = "\n".join(p.get("text","") for p in payload["content"] if p.get("type") == "output_text")
                codes = set(re.findall(r"(?<![A-Za-z0-9_-])ROCK-[a-f0-9]{16}(?![A-Za-z0-9_-])", reply))
                if codes and codes != {offer}:
                    offered = False
                    clarification = False
                    accepted.clear()
                elif codes and by_id.keys() <= set(re.findall(r"(?<![A-Za-z0-9_])P[0-9]+(?![A-Za-z0-9_])", reply)):
                    offered = True
                    clarification = False
                    accepted.clear()
                continue
            if role != "user" or not offered:
                continue
            message = "\n".join(p.get("text","") for p in payload["content"] if p.get("type") == "input_text")
            clarification = not read_choices(message, rows, by_id, accepted)
            if clarification:
                accepted.clear()
    if clarification:
        return {}, "Clarify the correction and ask the artist to confirm the choices again"
    return accepted, "Read current Codex CLI user replies" if offered else "Waiting for the first complete offer"
