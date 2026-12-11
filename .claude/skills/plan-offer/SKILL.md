---
name: plan-offer
description: Phase 3. Build the section-by-section offer plan (structure, criteria, page budget, sources to reuse, adaptations) and the list of inputs/decisions needed from the human. Ends at a human approval gate.
---

# Plan offer (phase 3) ⛔

**Input:** `01-requirements.md`, `02-reuse-map.md`, `offer.md` notes.
**Output:** `work/03-offer-plan.md`, `work/04-inputs-needed.md`.

## Steps

1. **Structure.** If the tender mandates a structure or index for the technical proposal, follow it
   exactly, including its numbering and titles. Otherwise mirror the evaluation criteria order, so each
   evaluator finds each scored item easily. Then fill in with the main base's structure.
2. **Page budget.** Allocate pages per section in proportion to the points of the criteria it
   addresses, within the global page limit (if any). Leave ~10% margin.
3. **Per section** (`S-01`, `S-02`, …), fill the block in the template: purpose, criteria and
   points, requirement IDs, page budget, sources with reuse level (e.g. `P1 §3 adapt`),
   concrete adaptations ("replace ERP context with the client's CRM", "add GDPR paragraph, R-033"),
   inputs needed, and instructions specific enough for a drafter agent that has never seen the tender.
4. **Coverage check.** Every requirement of type `TEC`, `TEAM`, `DEL`, `EVA` (judgement), and every
   `FMT` constraint, maps to at least one section, or is explicitly out of scope with a reason. Fill the
   "Addressed in" column of the requirements matrix.
5. **Envelope separation.** Make sure no formula-criteria content (price, etc.) is planned inside a
   judgement-envelope document. Plan separate deliverables per envelope.
6. **Strategy.** Propose 2–4 win themes based on the criteria, the notes in `offer.md` and the
   strengths shown in past proposals. They must be threaded through the sections.
7. **Inputs and decisions.** Fill `04-inputs-needed.md`: inputs (`I-xx`), decisions (`D-xx`, with
   options and your recommendation first), checks (`C-xx`). Prioritise: what blocks drafting first.
8. ⛔ **Gate.** Present to the user: structure with pages and points, reuse base per section, win
   themes, and the top inputs and decisions. Ask for approval. **Do not draft until approved.**
   When approved: set plan status to `approved (date, by)`, tick the gate box, `phase: draft`, and
   log the approval and the decisions taken.
