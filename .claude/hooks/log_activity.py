"""PostToolUse hook: append an audit line to offers/<id>/work/logs/activity.log.

Logs file writes/edits inside an offer, and subagent runs whose prompt mentions an offer folder.
Never blocks: any error is swallowed.
"""
import datetime
import json
import os
import re
import sys
from pathlib import Path

OFFER_RE = re.compile(r"(.*?[/\\]offers[/\\])([^/\\]+)[/\\](.+)", re.I)
OFFER_IN_TEXT = re.compile(r"offers[/\\]([0-9]{4}-[0-9]{2}-[a-z0-9-]+)", re.I)


def append(offer_dir: Path, line: str) -> None:
    log = offer_dir / "work" / "logs" / "activity.log"
    if not offer_dir.is_dir():
        return
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    ts = datetime.datetime.now().isoformat(timespec="seconds")
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".")

    path = ti.get("file_path") or ti.get("notebook_path")
    if path:
        m = OFFER_RE.match(path)
        if m:
            offer_dir = Path(m.group(1) + m.group(2))
            if not offer_dir.is_absolute():
                offer_dir = root / offer_dir
            rel = m.group(3).replace("\\", "/")
            if rel != "work/logs/activity.log":
                append(offer_dir, f"{ts}\t{tool}\t{rel}")
        return

    if tool in ("Agent", "Task"):
        text = f"{ti.get('prompt', '')} {ti.get('description', '')}"
        m = OFFER_IN_TEXT.search(text)
        if m:
            agent = ti.get("subagent_type") or "general"
            desc = (ti.get("description") or "").replace("\t", " ")
            append(root / "offers" / m.group(1), f"{ts}\tagent:{agent}\t{desc}")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
