# Protection

Three layers keep offer content safe and stop Claude from doing things we don't want.
They are **guardrails, not a sandbox**: they stop mistakes, not a determined user.

## 1. Git: `.gitignore`

Everything under `offers/` (except `offers/README.md`) is ignored, along with secrets and Office
temp files. Only the process (skills, agents, hooks, docs, tools, scaffold) is versioned.

## 2. Hooks: `.claude/settings.json` + `.claude/hooks/`

| Hook | Event | What it does |
|---|---|---|
| `guard_files.py` | PreToolUse on Write/Edit/MultiEdit/NotebookEdit | **Blocks** writes to `00-tender/`, `01-templates/`, `02-past-proposals/`. In `03-inputs/` it allows creating new files but blocks modifying existing ones. Blocks writes to `.env`/secrets and to `.git/`. |
| `guard_shell.py` | PreToolUse on Bash/PowerShell | **Blocks**: deleting/moving/overwriting files in the source folders; `git add -f`/`--force`; `git push --force`; `git commit` when anything under `offers/` is staged; uploads (`curl -T/-F/-d`, `Invoke-WebRequest/RestMethod -Method Post/Put`, `scp`, `gh gist`); `rm -rf` of `offers/` or the repo. |
| `log_activity.py` | PostToolUse on Write/Edit/MultiEdit | Appends a line to `offers/<id>/work/logs/activity.log` for every file written inside an offer. |

A blocked action returns a message to Claude explaining why. If you need to do something that is
blocked, do it yourself outside Claude, or change the hook (and record why in lessons-learned).

Test the hooks: `python tools/test_hooks.py`.

## 3. Permissions: `.claude/settings.json`

- `WebFetch` and `WebSearch` always **ask** first, so offer details are not leaked into queries by accident.
- `git push` always asks.
- Reading `.env` / secrets is denied.

Personal overrides go in `.claude/settings.local.json` (git-ignored).

## What is NOT protected

- A Python script run by Claude could still write anywhere. Claude is instructed not to, and
  `tools/` scripts only write to `work/` and `output/`.
- Content you paste in chat is sent to the model as usual (that's how Claude works). Check your company
  policy on using Claude with tender documents.
- Backups: `offers/` is not in git, so back it up via your company storage.
