---
name: new-offer
description: Phase 0. Create a new tender offer folder from the scaffold and register its basic data and documents. Use when the user starts a new offer/tender/bid.
---

# New offer (phase 0)

1. **Get the offer id.** Ask for it if not given. Format `YYYY-MM-client-short-topic`, where `MM` is the current month (see
   `docs/conventions.md`). Propose one from what the user said.
2. **Create the folder:** `python tools/new_offer.py <offer-id>`.
3. **Tell the user what to drop where**, then wait until they confirm the files are in place:
   - `00-tender/`: all tender documents (administrative specs, technical specs, annexes, Q&A)
   - `01-templates/`: company Word template(s)
   - `02-past-proposals/`: the similar past proposal(s) to reuse (Word preferred over PDF)
   - `03-inputs/`: anything already known to be needed (CVs, references, images); can be filled later
4. **Register the documents.** List every file in the 4 folders and fill the `Documents` table in
   `offer.md` with a code per file (`T-ADM`, `T-TEC`, `T-ANX1`, `TPL1`, `P1`, `IN-...`). For past
   proposals, ask the user for client, year and result (won/lost) if not obvious from the file name.
5. **Fill the front matter** with what you know (title, client, tender ref, deadline, language).
   Leave unknowns empty; phase 1 will fill them from the tender. Ask the user for:
   - the **owner** of the offer
   - **forbidden_terms**: names of the past proposals' clients/projects that must not appear.
     Propose candidates from the past proposals' file names; refine them in phase 2.
   - any **notes**: strategy, win themes, relationship with the client, partners.
6. Set `phase: requirements`, tick the set-up box in the status list, and log D-002 in
   `work/decision-log.md` listing the documents registered.
7. Suggest the next step: `/extract-requirements`.
