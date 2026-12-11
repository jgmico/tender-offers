"""PreToolUse hook (Bash/PowerShell): block destructive, leaking or git-unsafe commands.

Exit code 2 + stderr message = block the tool call and tell Claude why.
"""
import json
import os
import re
import subprocess
import sys

SRC = r"(00-tender|01-templates|02-past-proposals|03-inputs)"
DESTRUCTIVE = re.compile(
    r"(^|\s)(rm|rmdir|del|erase|mv|move|ren|rename|unlink|shred|truncate|"
    r"remove-item|move-item|rename-item|set-content|clear-content|add-content|out-file|ri|mi)(\s|$)")
REDIRECT_INTO_SRC = re.compile(r">>?\s*[\"']?[^\s\"']*" + SRC)
SED_INPLACE = re.compile(r"\bsed\s+(-\w*i|--in-place)")
RM_RF_OFFERS = re.compile(r"\b(rm\s+-\w*r\w*|remove-item\b.*-recurse)\b.*(\boffers\b|\s\.\s*$|\s\./?\s*$|\s/\s*$|~)")
GIT_ADD_FORCE = re.compile(r"\bgit\s+add\b.*\s(--force|-[a-zA-Z]*f[a-zA-Z]*)(\s|$)")
GIT_PUSH_FORCE = re.compile(r"\bgit\s+push\b.*(\s--force\b|\s--force-with-lease\b|\s-f(\s|$)|\s\+\S)")
GIT_COMMIT = re.compile(r"\bgit\s+commit\b")
UPLOAD = [
    re.compile(r"\bcurl\b.*(\s-t\s|--upload-file|\s-f\s|--form|\s-d\s|--data|-x\s*(post|put|patch))"),
    re.compile(r"\bwget\b.*--(post|body)"),
    re.compile(r"\b(invoke-webrequest|invoke-restmethod|iwr|irm)\b.*(-method\s+(post|put|patch)|-infile|-body)"),
    re.compile(r"\b(scp|sftp|ftp|rsync)\b"),
    re.compile(r"\bgh\s+gist\b"),
]


def block(msg: str) -> None:
    sys.stderr.write(f"BLOCKED by guard_shell hook: {msg}\n")
    sys.exit(2)


def staged_offer_files(cwd: str) -> list[str]:
    root = os.environ.get("CLAUDE_PROJECT_DIR") or cwd or "."
    try:
        out = subprocess.run(["git", "diff", "--cached", "--name-only"], cwd=root,
                             capture_output=True, text=True, timeout=10).stdout
    except Exception:
        return []
    return [f for f in out.splitlines() if f.startswith("offers/") and f != "offers/README.md"]


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    cmd = ((data.get("tool_input") or {}).get("command") or "")
    c = cmd.replace("\\", "/").lower()

    for seg in re.split(r"&&|\|\||;|\||\n", c):
        seg = seg.strip()
        if re.search(SRC, seg) and (DESTRUCTIVE.search(seg) or SED_INPLACE.search(seg)):
            block("This command would delete, move or modify files in a protected source folder "
                  "(00-tender, 01-templates, 02-past-proposals, 03-inputs). Ask the human to do it.")
        if REDIRECT_INTO_SRC.search(seg):
            block("Redirecting output into a protected source folder is not allowed. Write to work/.")
        if RM_RF_OFFERS.search(seg):
            block("Recursive delete of offers/ or the repo is not allowed.")
        # git checks per segment, case-sensitive flags (git commit -F != git add -f)
        raw_seg = seg
        orig = cmd.replace("\\", "/")
        idx = c.find(seg)
        if idx >= 0:
            raw_seg = orig[idx:idx + len(seg)]
        if GIT_ADD_FORCE.search(raw_seg):
            block("git add --force is not allowed: it could add confidential files ignored by .gitignore.")
        if GIT_PUSH_FORCE.search(raw_seg):
            block("Force push is not allowed.")

    if GIT_COMMIT.search(c):
        bad = staged_offer_files(data.get("cwd", ""))
        if bad:
            block("Confidential offer files are staged: " + ", ".join(bad[:5]) +
                  ". Unstage them with `git restore --staged <file>`.")
    for rx in UPLOAD:
        if rx.search(c):
            block("Uploading or sending data to external services is not allowed from this repo.")


if __name__ == "__main__":
    main()
