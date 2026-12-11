"""PreToolUse hook (Write/Edit/MultiEdit/NotebookEdit): protect source folders and secrets.

Exit code 2 + stderr message = block the tool call and tell Claude why.
"""
import json
import os
import re
import sys

READ_ONLY = re.compile(r"/offers/[^/]+/(00-tender|01-templates|02-past-proposals)(/|$)")
INPUTS = re.compile(r"/offers/[^/]+/03-inputs/")
SECRETS = re.compile(r"(^|/)\.env($|\.)|/secrets/|\.(pem|key)$")


def block(msg: str) -> None:
    sys.stderr.write(f"BLOCKED by guard_files hook: {msg}\n")
    sys.exit(2)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    raw = ti.get("file_path") or ti.get("notebook_path") or ""
    if not raw:
        return
    p = raw.replace("\\", "/").lower()
    if not p.startswith("/"):
        p = "/" + p

    if READ_ONLY.search(p):
        block(f"{raw} is in a read-only source folder (00-tender, 01-templates, 02-past-proposals). "
              "Write your work to the offer's work/ or output/ folder instead.")
    if INPUTS.search(p) and (tool != "Write" or os.path.exists(raw)):
        block(f"{raw}: 03-inputs/ is the human's drop zone. You may only create NEW files there, "
              "never modify existing ones. Put derived content in work/.")
    if SECRETS.search(p):
        block(f"{raw} looks like a secrets file.")
    if "/.git/" in p:
        block("Do not write inside .git/.")


if __name__ == "__main__":
    main()
