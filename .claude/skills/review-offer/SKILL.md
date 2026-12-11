---
name: review-offer
description: Phase 5. Review the drafts against the requirements, evaluation criteria and format rules; detect leftovers from past proposals, unsupported claims and inconsistencies. Use after drafting, and before building the Word document.
---

# Review offer (phase 5)

**Input:** drafts, `01-requirements.md`, `03-offer-plan.md`, `offer.md`.
**Output:** a new round in `work/05-review.md`; status column updated in `01-requirements.md`.

## Steps

1. **Automatic checks:** `python tools/check_leftovers.py offers/<id>`. Any leftover is 🔴.
   If `forbidden_terms` is empty, stop and fill it first (see `/map-reuse` step 4).
2. **Compliance review:** run the `compliance-reviewer` agent with the offer path and round number.
   It is read-only except for appending its findings to `05-review.md`.
3. **Page estimate:** estimate pages per section (≈ 450–500 words per page of body text with the
   template, plus images and tables) vs the plan budget and the tender's limits.
4. **Update the requirements matrix** status column (`✅ / 🟡 / ⬜`) from the reviewer's coverage table.
5. **Triage** the findings into: fix now (Claude can, no human input), needs human (input/decision →
   add to `04-inputs-needed.md`), won't fix (log the reason).
6. **Fix** the "fix now" items by re-drafting the affected sections (`/draft-offer` for those sections,
   or direct edits for small fixes), then re-run steps 1–2 as a new round. Stop after the round has no 🔴
   or after 3 rounds; then report to the user.
7. Tick phase 5 when there are no 🔴 findings left except those waiting for human input, `phase: build`.
