# Offer process

Every offer goes through the same phases. Each phase has a skill, defined inputs and outputs,
and a status entry in `offer.md`. ⛔ marks a **human gate**: Claude stops and waits for explicit
approval, which is recorded in `work/decision-log.md`.

The process is tuned for **simple offers with a similar past proposal available**. The goal is a
solid offer with minimal effort. The human's time goes to decisions and business value, not typing.

```
 0 Set up ─► 1 Requirements ─► 2 Reuse map ─► 3 Plan ⛔ ─► 4 Draft ◄─► 5 Review ─► 6 Build ⛔ ─► 7 Close
                   ⛔ key data                     │                 ▲
                                                   └─ 04-inputs-needed ─┘ (human provides inputs anytime)
```

## 0. Set up: `/new-offer`

- **In:** offer id, basic facts from the human.
- **Do:** create `offers/<id>/` from `templates/offer-scaffold/`, fill the `offer.md` front matter,
  register the documents the human dropped in (with short codes, see conventions).
- **Out:** `offer.md`.

## 1. Requirements: `/extract-requirements`

- **In:** `00-tender/*`.
- **Do:** read every tender document fully. Extract **key data** (object, client, budget, duration,
  deadline and channel, lots, envelopes and what goes in each, page/format limits, evaluation
  criteria and weights, solvency requirements, exclusion risks) and a **requirements matrix**
  with one row per requirement and its exact source.
- **Out:** `work/01-requirements.md`.
- ⛔ **Gate (light):** the human checks the key data (deadline, envelopes, criteria, exclusion risks).
  Mistakes here are the most expensive.

## 2. Reuse map: `/map-reuse`

- **In:** `02-past-proposals/*`, `01-templates/*`, the requirements matrix.
- **Do:** extract the Word files to Markdown, inventory each past proposal (structure, sections,
  images, references, CVs, methodology), and rate how well each part fits the new tender:
  *reuse as-is / adapt / rewrite / drop*. Inventory the template's styles.
- **Out:** `work/02-reuse-map.md`, `work/extracted/*`.

## 3. Plan: `/plan-offer` ⛔

- **In:** requirements, reuse map.
- **Do:** propose the offer structure, which must follow the tender's mandated structure and evaluation
  criteria. For each section: requirements covered, evaluation criterion and weight, page budget,
  sources to reuse, adaptations needed, missing inputs. List everything the human must provide
  or decide.
- **Out:** `work/03-offer-plan.md`, `work/04-inputs-needed.md`.
- ⛔ **Gate:** the human approves the plan (and answers the open decisions). No drafting before.

## 4. Draft: `/draft-offer`

- **In:** approved plan, sources, `03-inputs/`.
- **Do:** draft each section in `work/drafts/NN-slug.md` with the `section-drafter` agent (in parallel
  when sections are independent). Reuse and adapt; cite sources; mark gaps with `[[INPUT: ...]]`.
- **Out:** `work/drafts/*.md`, updated `04-inputs-needed.md`.

## 5. Review: `/review-offer`

- **In:** drafts, requirements matrix, plan.
- **Do:** run the `compliance-reviewer` agent and `tools/check_leftovers.py`. Check coverage of every
  requirement, alignment with evaluation criteria, format limits, leftovers from old proposals,
  unsupported claims, internal consistency and exclusion risks.
- **Out:** `work/05-review.md`, updated status column in the requirements matrix.
- Loop **4 ↔ 5** until there are no blocking findings. Human inputs arriving in `03-inputs/` trigger
  a re-draft of the affected sections only.

## 6. Build: `/build-docx` ⛔

- **In:** drafts, company template.
- **Do:** assemble the drafts into the company Word template with `tools/build_docx.py`. Remaining
  `[[...]]` markers are highlighted in yellow so they are easy to find in Word.
- **Out:** `output/<envelope>/<id>_<envelope>_vN.docx` (folders in [conventions.md](conventions.md#output-files)).
- ⛔ **Gate:** the human does the final review in Word (layout, final touches, signature,
  annexes) and decides when it is ready to submit. Edits made in Word are **not** synced back:
  after this point Word is the master. Log it.

## 7. Close (ask Claude: "close the offer")

- Set the phase to `closed` in `offer.md`; record the submission date and anything the human reports.
- Write what went well or badly and what to change in the process into
  [lessons-learned.md](lessons-learned.md), then propose improvements to skills, agents or hooks.
- Later, record the result (won/lost, score, feedback) in `offer.md`: it tells us which past
  proposals are worth reusing.

## Human-in-the-loop summary

| When | What the human does |
|---|---|
| Set up | Drops tender docs, template and past proposals; gives basic facts |
| After phase 1 | Checks key data (deadline, envelopes, criteria, exclusion risks) |
| After phase 3 | Approves the plan; answers decisions; starts providing inputs |
| Phases 4–5 | Drops inputs in `03-inputs/`, answers `[[DECISION]]` items |
| After phase 6 | Final review in Word, submission |
| Close | Reports outcome; agrees on process improvements |
