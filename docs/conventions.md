# Conventions

## Offer id

`YYYY-MM-client-short-topic`, lowercase, hyphens. `MM` is the month the offer starts (not a sequence number). Example: `2026-12-acme-data-platform`.

## Document codes

Every source document gets a short code, registered in `offer.md` (`documents` table), and used
in every citation:

| Prefix | Meaning | Examples |
|---|---|---|
| `T-` | Tender document | `T-ADM` (administrative specs / PCAP), `T-TEC` (technical specs / PPT), `T-ANX1` (annex 1) |
| `P-` | Past proposal | `P1`, `P2` |
| `TPL-` | Company template | `TPL1` |
| `IN-` | Input from `03-inputs/` | `IN-cv-maria`, `IN-ref-ministry-2024` |

## Citations

A **source location** is `<code> §<section> p.<page>`, e.g. `T-TEC §4.2 p.11`, `P1 §3.1`.

In drafts, each paragraph or block that comes from a source carries an HTML comment (removed at
build time):

```markdown
<!-- src: P1 §3.1 (adapted) | req: R-012, R-013 -->
```

## Requirement IDs

`R-001`, `R-002`, ... in order of appearance. Never renumber; if a requirement is dropped, keep the
row with status `n/a` and a reason.

Requirement **types**:

| Type | Meaning |
|---|---|
| `ADM` | Administrative / documentation to submit |
| `SOL` | Solvency, experience, certifications to prove |
| `TEC` | Technical requirement of the service/product |
| `TEAM` | Team composition, profiles, dedication |
| `DEL` | Deliverables, milestones, schedule |
| `FMT` | Format: page limits, font, structure, file type, language |
| `EVA` | Evaluation criterion (value judgement or formula) with its points |
| `EXC` | Exclusion risk (e.g., price info in the technical envelope) |

Requirement **status** (column in the matrix): `⬜ open` · `🟡 partial` · `✅ covered` · `n/a`.

## Markers in drafts

| Marker | Meaning | Who resolves |
|---|---|---|
| `[[INPUT: ...]]` | Missing information (CV, figure, reference, image) | Human, via `03-inputs/` or chat |
| `[[DECISION: ...]]` | A choice the human must make | Human |
| `[[CHECK: ...]]` | Claude is not sure; verify | Human or reviewer |

Every marker also appears in `work/04-inputs-needed.md` with an id (`I-01`, `D-01`, `C-01`).
Markers left at build time are highlighted in yellow in Word.

## Draft files

`work/drafts/NN-slug.md`, where `NN` is the section order from the plan (`01-introduction.md`,
`02-methodology.md`, …). One file per top-level section. Each starts with a header comment:

```markdown
<!-- section: 2 Methodology | plan: S-02 | criteria: EVA R-040 (25 pts) | budget: 6 pages | status: draft v1 -->
# 2. Methodology
```

Headings use Markdown `#` levels, which map to Word `Heading 1..4`. Images: `![Caption](relative/path.png)`,
paths relative to the offer folder (e.g. `work/extracted/P1/media/image3.png`, `03-inputs/org-chart.png`).

## Decision log: `work/decision-log.md`

Append-only. Never edit past entries; supersede them with a new entry.

```markdown
### D-007 · 2026-12-11 · Phase 3 · Plan
- **Decision:** Reuse P1 methodology (agile, 4 phases) and drop P1's DevOps section.
- **Why:** T-TEC §3 asks for an iterative approach; no DevOps scope in this tender.
- **Options considered:** P2 waterfall methodology; writing a new one.
- **Decided by:** human (<name>) | Claude (auto, low impact)
- **Refs:** R-021, R-040, P1 §4
```

What to log: human gate approvals, choices between alternatives, deviations from the plan,
requirement interpretations, anything you would need to explain later.

## Activity log: `work/logs/activity.log`

Written automatically by a hook on every file Claude creates or edits inside the offer. Do not edit it.

## Output files

`output/<folder>/<offer-id>_<part>_v<N>.docx`, e.g.
`output/technical/2026-12-acme-data-platform_technical_v1.docx`. Never overwrite: increase `N`.

| Folder | Content |
|---|---|
| `output/technical/` | technical offer, current version only |
| `output/financial/` | financial offer, current version only |
| `output/admin/` | forms, declarations and other administrative documents |

When a new version is built, move the one it replaces to `previous/` inside the same folder (create it if
missing). If the tender asks for other envelopes, add a folder with the name of the envelope.
