---
id: {{OFFER_ID}}
title: ""                 # short name of the tender
client: ""                # contracting authority
tender_ref: ""            # file/expedient number
platform: ""              # where it is submitted (e.g., Plataforma de Contratación del Sector Público)
deadline: ""              # YYYY-MM-DD HH:MM (timezone)
language: ""              # language of the offer, e.g. es, en
budget: ""                # base budget (excl. VAT) and duration
lots: []                  # lots we bid for
owner: ""                 # human responsible for the offer
created: {{CREATED}}
phase: setup              # setup | requirements | reuse | plan | draft | review | build | submitted | closed
result: ""                # won | lost | withdrawn (+ score/feedback when known)
forbidden_terms: []       # names/terms from past proposals that must NOT appear (old client, old project...)
---

# {{OFFER_ID}}

## Documents

| Code | File | Description |
|---|---|---|
| T-ADM | 00-tender/... | Administrative specifications |
| T-TEC | 00-tender/... | Technical specifications |
| TPL1 | 01-templates/... | Company Word template |
| P1 | 02-past-proposals/... | Past proposal: <client, year, result> |

## Status

- [ ] 0. Set up: folder created, documents registered
- [ ] 1. Requirements extracted → `work/01-requirements.md`
- [ ] ⛔ Key data checked by human
- [ ] 2. Reuse map → `work/02-reuse-map.md`
- [ ] 3. Plan → `work/03-offer-plan.md`, `work/04-inputs-needed.md`
- [ ] ⛔ Plan approved by human
- [ ] 4. Drafts → `work/drafts/`
- [ ] 5. Review clean → `work/05-review.md`
- [ ] 6. Built → `output/`
- [ ] ⛔ Final human review done, submitted on: 
- [ ] 7. Closed, lessons learned recorded

## Notes

<!-- Anything the human wants Claude to know about this offer: strategy, client relationship,
     win themes, partners, things to avoid. -->
