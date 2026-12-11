---
name: extract-requirements
description: Phase 1. Read all tender documents and build the key data summary and the requirements matrix with exact sources. Use after /new-offer, or when tender documents change (e.g. clarifications published).
---

# Extract requirements (phase 1)

**Input:** `offers/<id>/00-tender/*`, `offer.md`. **Output:** `offers/<id>/work/01-requirements.md`.

## Steps

1. **Prepare readable versions.** PDFs: read directly (Read tool, max 20 pages per call; go through
   every page). `.docx`: `python tools/extract_docx.py <file> offers/<id>/work/extracted/<CODE>`.
   Excel annexes: open with Python (`openpyxl` if installed) or ask the user for a PDF.
2. **Extract per document.** For documents over ~30 pages, or when there are 3+ documents,
   run one `requirements-extractor` agent per document **in parallel**, giving each: the offer
   path, the document path and code, and the output format below. Otherwise do it yourself.
   Every row needs an exact source (`T-TEC §4.2 p.11`).
3. **Merge** the rows into `01-requirements.md`: dedupe (same requirement in two documents → one row,
   both sources), assign `R-001...` in document order (admin first, then technical), set status `⬜`.
4. **Key data and evaluation criteria first.** Fill the key data table and the evaluation criteria
   table completely: these drive the plan. For each criterion note whether it is **value judgement**
   (goes in the technical proposal) or **formula** (price and other automatic criteria) and which envelope.
5. **Exclusion risks.** List explicitly anything that would exclude the offer: formula-criteria info
   (price, discounts, extra hours…) appearing in the judgement envelope, page/format limits,
   mandatory documents, signature requirements, minimum scores to pass a threshold.
6. **Ambiguities.** Contradictions between documents or unclear points go to "Open questions" (`Q-01`…),
   with your interpretation. Note any deadline for clarification questions.
7. **Update `offer.md`:** front matter (title, client, ref, deadline, language, budget, lots, platform),
   tick the phase-1 box, `phase: reuse`.
8. **Log** the main interpretations in `decision-log.md` (decided by: Claude, pending human check).
9. ⛔ **Gate (light):** show the user a short summary: deadline, envelopes and their contents, criteria
   with points, exclusion risks, open questions. Ask them to confirm or correct. Record the
   confirmation in the decision log and tick the gate box.

## Quality bar

- No requirement without a source. No source you did not read.
- Quote mandatory wording ("deberá", "se valorará", "must", "shall") faithfully, in the tender's
  language, and summarise in a few words when long.
- Coverage over elegance: a missed requirement costs more than a redundant row.
