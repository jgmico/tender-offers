---
name: draft-offer
description: Phase 4. Draft the offer sections from the approved plan by reusing and adapting past proposals, one Markdown file per section. Also use to re-draft specific sections after review findings or new inputs.
---

# Draft offer (phase 4)

**Precondition:** `03-offer-plan.md` status is `approved`. If not, stop and run `/plan-offer`.
**Output:** `work/drafts/NN-slug.md`, updated `04-inputs-needed.md` and plan statuses.

## Steps

1. **Decide the scope**: all sections (first draft) or only those affected (review findings, new
   files in `03-inputs/`, a human decision). Say which and why in one line.
2. **Check new inputs.** List `03-inputs/`; register new files in `offer.md` (`IN-...` codes) and close
   the matching items in `04-inputs-needed.md`.
3. **Draft.** Launch one `section-drafter` agent per section, **in parallel** in batches of up to 4.
   Give each agent:
   - offer folder path and section id (`S-03`)
   - the draft file path to write
   - a reminder of the win themes and the language
   Sections that depend on another one (e.g. an executive summary) are drafted **last**, by you,
   from the other drafts.
4. **Consolidate.** After the agents finish:
   - read each draft's report (markers added, sources used, concerns)
   - add the new `[[INPUT]]`/`[[DECISION]]`/`[[CHECK]]` items to `04-inputs-needed.md`
   - make cross-section terms consistent (team names, phases, deliverable names, tool names)
   - set section status `drafted` in the plan
5. **Log** in the decision log any deviation from the plan reported by the drafters.
6. Tick phase 4 in `offer.md` (first time), `phase: review`, and suggest `/review-offer`.
   Tell the user the open inputs and decisions that block quality the most (top 5).
