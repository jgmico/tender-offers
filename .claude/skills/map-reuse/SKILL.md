---
name: map-reuse
description: Phase 2. Inventory the past proposals and the company template, and decide what can be reused (as-is, adapt, rewrite, drop) for the new tender. Use after requirements are extracted.
---

# Map reuse (phase 2)

**Input:** `02-past-proposals/*`, `01-templates/*`, `work/01-requirements.md`.
**Output:** `work/02-reuse-map.md`, `work/extracted/<CODE>/`.

## Steps

1. **Extract** every Word file:
   - Past proposals: `python tools/extract_docx.py <file> offers/<id>/work/extracted/P1`
   - Templates: `python tools/extract_docx.py <file> offers/<id>/work/extracted/TPL1 --styles`
   PDFs are read directly (no extraction; note that their images cannot be reused automatically, so
   ask the user for the Word version if reuse is important).
2. **Analyse each past proposal.** Run one `proposal-analyst` agent per past proposal (in parallel),
   giving it the extracted path, the proposal code and the path to `01-requirements.md`.
3. **Consolidate** into `02-reuse-map.md`:
   - Overview: overall fit of each past proposal, and which one is the **main base**.
   - Section inventory with level: **as-is / adapt / rewrite / drop**, mapped to requirement IDs and
     evaluation criteria.
   - Reusable assets: images/diagrams (with the `media/` path), references/case studies, CVs, tables.
     Note when an asset shows the old client's name or logo: it needs editing (`[[INPUT]]`).
   - Template: styles, fixed content, whether `{{CONTENT}}` placeholder exists (recommend the user add
     one paragraph with exactly `{{CONTENT}}` where the body should go, if missing).
   - Gaps: requirements no past proposal covers.
4. **Forbidden terms.** From the past proposals, collect the old client names, project names,
   acronyms, people and places that must not appear in the new offer. Propose additions to
   `forbidden_terms` in `offer.md` and add them after the user agrees (or add them and log it).
5. Tick phase 2 in `offer.md`, `phase: plan`, log the choice of main base in the decision log.
6. Suggest the next step: `/plan-offer`.
