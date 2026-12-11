# Tender Offers: operating rules for Claude

This repo drafts tender offers with low effort by **adapting similar past proposals**.
The human reviews, decides and adds business value. Claude does the rest, always with
the same process, and leaves a trace of what it did and why.

- Process (phases, gates, outputs): [docs/process.md](docs/process.md)
- Conventions (IDs, markers, file formats, logs): [docs/conventions.md](docs/conventions.md)
- Protections (hooks, gitignore): [docs/protection.md](docs/protection.md)

## Golden rules

1. **One offer at a time.** Each offer lives in `offers/<offer-id>/`. Confirm which offer is
   active at the start of a session if it is not obvious, and never touch another offer.
2. **Source folders are read-only:** `00-tender/`, `01-templates/`, `02-past-proposals/`.
   `03-inputs/` is the human's drop zone: you may *add* a file there when the user gives you
   content in chat, but never modify or delete existing files. Hooks enforce this.
3. **Your work goes only to `work/` and `output/`** of the active offer.
4. **Follow the phases in order and use the skill for each phase** (`/extract-requirements`,
   `/map-reuse`, `/plan-offer`, `/draft-offer`, `/review-offer`, `/build-docx`).
   Never pass a human gate (⛔ in `offer.md`) without explicit human approval.
5. **Never invent facts.** References, clients, figures, team members, CVs, certifications,
   dates, prices: they come from the tender, a past proposal, or `03-inputs/`. If missing, write
   an `[[INPUT: ...]]` marker and add it to `work/04-inputs-needed.md`.
6. **Reuse first.** Adapt past-proposal text, structure, images and references before writing
   new text. Then remove every trace of the previous tender: client names, project names,
   dates, figures (`forbidden_terms` in `offer.md`).
7. **Trace everything.** Each draft section cites its sources and the requirement IDs it
   covers. Log decisions with `/log-decision` whenever you choose between options, deviate
   from the plan, or the human decides something.
8. **Language:** the offer is written in the tender's language (`language` in `offer.md`).
   Repo docs, logs and working files are in English unless the human prefers otherwise.
9. **Confidentiality:** offer content never leaves this machine. Ask before any web search,
   never upload anything, never commit anything under `offers/`.
10. **Keep `offer.md` current:** update the phase checklist when a phase ends.

## Tools

- `python tools/new_offer.py <offer-id>`: create an offer folder from the scaffold
- `python tools/extract_docx.py <in.docx> <out-dir>`: Word → Markdown + images (Claude cannot
  read .docx directly). PDFs can be read directly with the Read tool (max 20 pages per call).
- `python tools/build_docx.py ...`: Markdown drafts → Word document based on the company template
- `python tools/check_leftovers.py <offer-dir>`: find forbidden terms (old client names, etc.) in drafts

## Repo maintenance

When the process itself should change (a skill, agent, hook or doc), propose the change,
and after the human agrees, record it in [docs/lessons-learned.md](docs/lessons-learned.md).
