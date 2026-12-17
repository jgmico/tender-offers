# tender-offers

A Claude Code workspace for drafting **simple tender offers with low effort** by adapting
similar past proposals. The process is the same every time and traceable. A human stays in the loop to
review, decide and add business value.

## How it works

```
offers/<offer-id>/
├── offer.md               ← metadata + phase checklist (start here)
├── 00-tender/             ← tender specs (administrative, technical, annexes)      [read-only]
├── 01-templates/          ← company Word template(s)                               [read-only]
├── 02-past-proposals/     ← similar past offers to reuse                           [read-only]
├── 03-inputs/             ← new inputs during the process: CVs, references, images  [human drop zone]
├── work/
│   ├── 01-requirements.md ← requirements matrix + key tender data
│   ├── 02-reuse-map.md    ← what can be reused from each past proposal
│   ├── 03-offer-plan.md   ← section-by-section plan               ⛔ human approves
│   ├── 04-inputs-needed.md← what the human must provide or decide
│   ├── 05-review.md       ← compliance review findings
│   ├── decision-log.md    ← every decision, who made it and why
│   ├── drafts/            ← one Markdown file per section
│   ├── extracted/         ← Markdown/images extracted from Word files
│   └── logs/activity.log  ← automatic log of every file Claude writes
└── output/                ← final documents                       ⛔ human final review
    ├── technical/         ← technical offer (older versions in previous/)
    ├── financial/         ← financial offer
    └── admin/             ← forms and declarations
```

| Phase | Command | Result |
|---|---|---|
| 0. Set up | `/new-offer` | offer folder + `offer.md` |
| 1. Requirements | `/extract-requirements` | `work/01-requirements.md` |
| 2. Reuse | `/map-reuse` | `work/02-reuse-map.md` |
| 3. Plan ⛔ | `/plan-offer` | `work/03-offer-plan.md`, `work/04-inputs-needed.md` |
| 4. Draft | `/draft-offer` | `work/drafts/*.md` |
| 5. Review | `/review-offer` | `work/05-review.md` (loop 4↔5 until clean) |
| 6. Build ⛔ | `/build-docx` | `output/<envelope>/*.docx` |
| 7. Close | (ask Claude) | lessons learned |

Details: [docs/process.md](docs/process.md).

## Quick start

1. Open this folder in VS Code with Claude Code.
2. Run `/new-offer` and give the offer an id, e.g. `2026-12-acme-data-platform`.
3. Drop the files into `00-tender/`, `01-templates/` and `02-past-proposals/`.
4. Run `/extract-requirements` and continue phase by phase.

## Confidentiality

`offers/` is git-ignored: only the process (skills, agents, hooks, docs, tools) is versioned.
Hooks stop Claude from modifying source files, force-adding offer files to git, or
uploading content. See [docs/protection.md](docs/protection.md).

## Requirements

- Python 3.10+ with `python-docx` (`pip install python-docx`)
