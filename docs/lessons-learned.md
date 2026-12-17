# Lessons learned and process changes

Append-only. One entry per offer closed and per change to the process (skills, agents, hooks, docs).
Don't include confidential tender details. Describe the lesson, not the client.

```markdown
## 2026-12-11 · <offer-id or "process"> · <short title>
- **What happened:**
- **Lesson:**
- **Change made:** (file(s) changed, or "none")
```

---

## 2026-12-11 · process · Repo created
- **What happened:** Initial version of the repo: phases 0–7, 8 skills, 4 agents, 3 hooks.
- **Lesson:** First real offer is the test case; expect to tune skills and `build_docx.py` to the real
  company template.
- **Change made:** initial scaffold.

## 2026-12-14 · process · Offer id uses the month, not a sequence number
- **What happened:** On the first offer the human asked for the id to start with the year and month
  (`2026-12-...`) instead of a sequence number (`2026-01-...`).
- **Lesson:** The month the offer starts is more meaningful than a counter and needs no lookup of
  previous offers.
- **Change made:** offer id format is now `YYYY-MM-client-short-topic` in `docs/conventions.md`,
  `.claude/skills/new-offer/SKILL.md`, `README.md`, `offers/README.md` and `tools/new_offer.py`.

## 2026-12-17 · process · Outputs in subfolders
- **What happened:** On the first offer, technical, financial and administrative documents and several
  versions were mixed in `output/`. The human asked for subfolders.
- **Lesson:** One folder per envelope, with only the current version in view, makes the valid file obvious.
- **Change made:** `output/technical/`, `output/financial/` and `output/admin/`, with replaced versions in
  `previous/`: `templates/offer-scaffold/output/`, `docs/conventions.md`, `docs/process.md`, `README.md`,
  `.claude/skills/build-docx/SKILL.md` and the usage text of `tools/build_docx.py`.
