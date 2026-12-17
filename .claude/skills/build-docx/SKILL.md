---
name: build-docx
description: Phase 6. Assemble the Markdown drafts into the company Word template to produce the deliverable .docx in output/. Ends at the human final-review gate.
---

# Build Word document (phase 6) ⛔

**Input:** `work/drafts/*.md`, `01-templates/*`. **Output:** `output/<folder>/<offer-id>_<part>_vN.docx`,
with `<folder>` = `technical`, `financial` or `admin` (see `docs/conventions.md`, Output files).

## Steps

1. **Pre-flight:** run `python tools/check_leftovers.py offers/<id>`. Leftovers block the build.
   Open markers do not, but list them for the user: they will be highlighted in yellow.
2. **Template.** Use the template registered in `offer.md` (`TPL1`). Check
   `work/extracted/TPL1/styles.md`: if the template has no `{{CONTENT}}` paragraph, ask the user
   whether to (a) add one in a copy of the template in `03-inputs/` (best), (b) append at the end, or
   (c) clear the body (`--clear-body`, keeps styles, headers and footers). If the template's heading
   styles are auto-numbered, use `--strip-heading-numbers`.
3. **Build** one document per deliverable/envelope in the plan:
   ```
   python tools/build_docx.py --offer offers/<id> --template 01-templates/<file>.docx \
     --out output/<folder>/<id>_<part>_v1.docx --drafts "work/drafts/*.md" [--strip-heading-numbers]
   ```
   Use `--drafts` with a narrower pattern if a deliverable contains only some sections. Never overwrite
   an output: increase `vN`, and once the new version is built move the one it replaces to
   `output/<folder>/previous/`.
4. **Verify** the result: `python tools/extract_docx.py offers/<id>/output/<folder>/<file>.docx offers/<id>/work/extracted/OUT-vN`
   and skim it: all sections present and in order, images in, no Markdown syntax left (`**`, `#`, `|`).
   Report styles that fell back and images that failed.
5. ⛔ **Gate:** hand over to the user for the final review in Word (TOC update, layout, captions,
   cover, signature, annexes). Explain that **Word becomes the master** from now on: later changes go
   into Word, or require a rebuild with a new version. Log the build (version, drafts used) in the
   decision log; tick the boxes in `offer.md` when the user confirms submission.
