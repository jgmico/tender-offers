"""Assemble Markdown drafts into a Word document based on the company template.

Usage:
  python tools/build_docx.py --offer offers/<id> --template <template.docx> --out output/<folder>/<file>.docx
                             [--drafts "work/drafts/*.md"] [--strip-heading-numbers]
                             [--clear-body] [--image-width-cm 15]

Paths after --offer are relative to the offer folder (absolute paths also work).

Placement: if the template has a paragraph containing exactly {{CONTENT}}, content replaces it
(cover, headers, footers and any text around it are kept). Otherwise content is appended at the end;
with --clear-body the template body is emptied first (styles, headers and footers are kept).

Supported Markdown: # headings (1-6), paragraphs, **bold**, *italic*, - / * bullets (indent 2 spaces
per level), 1. numbered lists, | tables |, ![caption](path) images on their own line, \\newpage.
HTML comments (<!-- ... -->) are removed. [[INPUT/DECISION/CHECK: ...]] markers are highlighted yellow.
"""
import argparse
import glob
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX
from docx.shared import Cm

COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
INLINE_RE = re.compile(r"(\[\[.+?\]\]|\*\*\*.+?\*\*\*|\*\*.+?\*\*|\*[^*\s][^*]*?\*)")
IMAGE_RE = re.compile(r"^!\[(.*?)\]\((.+?)\)\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
BULLET_RE = re.compile(r"^(\s*)[-*]\s+(.*)$")
NUMBER_RE = re.compile(r"^(\s*)\d+[.)]\s+(.*)$")
HEADING_NUM_RE = re.compile(r"^\d+(\.\d+)*\.?\s+")


class Builder:
    def __init__(self, doc, base: Path, image_width_cm: float, strip_numbers: bool):
        self.doc = doc
        self.base = base
        self.image_width = Cm(image_width_cm)
        self.strip_numbers = strip_numbers
        self.missing_styles = set()
        self.warnings = []
        self.markers = 0

    def style(self, *names):
        for n in names:
            try:
                return self.doc.styles[n]
            except KeyError:
                self.missing_styles.add(n)
        return None

    def inline(self, par, text):
        for part in INLINE_RE.split(text):
            if not part:
                continue
            if part.startswith("[["):
                run = par.add_run(part)
                run.font.highlight_color = WD_COLOR_INDEX.YELLOW
                self.markers += 1
            elif part.startswith("***") and part.endswith("***") and len(part) > 6:
                run = par.add_run(part[3:-3]); run.bold = True; run.italic = True
            elif part.startswith("**") and part.endswith("**") and len(part) > 4:
                run = par.add_run(part[2:-2]); run.bold = True
            elif part.startswith("*") and part.endswith("*") and len(part) > 2:
                run = par.add_run(part[1:-1]); run.italic = True
            else:
                par.add_run(part)

    def para(self, text, *styles):
        p = self.doc.add_paragraph()
        st = self.style(*styles) if styles else None
        if st is not None:
            p.style = st
        self.inline(p, text)
        return p

    def heading(self, level, text):
        if self.strip_numbers:
            text = HEADING_NUM_RE.sub("", text)
        self.para(text, f"Heading {level}")

    def list_item(self, text, indent, numbered):
        lvl = min(indent // 2, 2)
        base = "List Number" if numbered else "List Bullet"
        names = [f"{base} {lvl + 1}" if lvl else base, base, "List Paragraph"]
        self.para(text, *names)

    def image(self, caption, path):
        img = Path(path)
        if not img.is_absolute():
            img = self.base / img
        if not img.exists():
            self.warnings.append(f"image not found: {path}")
            self.para(f"[[INPUT: missing image {path}]]")
            return
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        try:
            p.add_run().add_picture(str(img), width=self.image_width)
        except Exception as e:  # unsupported format (e.g., emf)
            self.warnings.append(f"image not inserted ({e.__class__.__name__}): {path}")
            self.para(f"[[INPUT: insert image {path}]]")
            return
        if caption and caption.lower() not in ("image", "imagen"):
            cap = self.para(caption, "Caption")
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def table(self, lines):
        rows = []
        for ln in lines:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            rows.append(cells)
        if not rows:
            return
        width = max(len(r) for r in rows)
        t = self.doc.add_table(rows=len(rows), cols=width)
        st = self.style("Table Grid")
        if st is not None:
            t.style = st
        for i, r in enumerate(rows):
            for j in range(width):
                cell = t.cell(i, j)
                cell.paragraphs[0].text = ""
                self.inline(cell.paragraphs[0], r[j] if j < len(r) else "")
                if i == 0:
                    for run in cell.paragraphs[0].runs:
                        run.bold = True
        self.doc.add_paragraph()

    def add_markdown(self, text):
        text = COMMENT_RE.sub("", text)
        lines = text.splitlines()
        buf = []

        def flush():
            if buf:
                self.para(" ".join(s.strip() for s in buf))
                buf.clear()

        i = 0
        while i < len(lines):
            ln = lines[i]
            if not ln.strip():
                flush(); i += 1; continue
            if ln.strip() == "\\newpage":
                flush()
                self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
                i += 1; continue
            if ln.lstrip().startswith("|"):
                flush()
                tbl = []
                while i < len(lines) and lines[i].lstrip().startswith("|"):
                    tbl.append(lines[i]); i += 1
                self.table(tbl)
                continue
            m = HEADING_RE.match(ln)
            if m:
                flush(); self.heading(len(m.group(1)), m.group(2).strip()); i += 1; continue
            m = IMAGE_RE.match(ln.strip())
            if m:
                flush(); self.image(m.group(1), m.group(2)); i += 1; continue
            m = BULLET_RE.match(ln)
            if m:
                flush(); self.list_item(m.group(2), len(m.group(1)), False); i += 1; continue
            m = NUMBER_RE.match(ln)
            if m:
                flush(); self.list_item(m.group(2), len(m.group(1)), True); i += 1; continue
            buf.append(ln); i += 1
        flush()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offer", required=True)
    ap.add_argument("--template", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--drafts", default="work/drafts/*.md")
    ap.add_argument("--strip-heading-numbers", action="store_true")
    ap.add_argument("--clear-body", action="store_true")
    ap.add_argument("--image-width-cm", type=float, default=15.0)
    a = ap.parse_args()

    offer = Path(a.offer).resolve()
    rel = lambda p: Path(p) if Path(p).is_absolute() else offer / p
    template, out = rel(a.template), rel(a.out)
    if out.exists():
        print(f"ERROR: {out} exists. Use a new version number (_vN).")
        return 1
    if "output" not in out.parts:
        print("ERROR: output must go under the offer's output/ folder.")
        return 1
    drafts = sorted(glob.glob(str(rel(a.drafts))))
    if not drafts:
        print(f"ERROR: no drafts match {a.drafts}")
        return 1

    doc = Document(str(template))
    body = doc.element.body
    placeholder = next((p for p in doc.paragraphs if p.text.strip() == "{{CONTENT}}"), None)
    if placeholder is None and a.clear_body:
        for el in list(body):
            if not el.tag.endswith("}sectPr"):
                body.remove(el)
    # python-docx appends new content just before the final sectPr, so new elements are a
    # contiguous run between the old content and sectPr.
    has_sectpr = len(body) and body[-1].tag.endswith("}sectPr")
    start = len(body) - (1 if has_sectpr else 0)

    b = Builder(doc, offer, a.image_width_cm, a.strip_heading_numbers)
    for i, d in enumerate(drafts):
        if i:
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        b.add_markdown(Path(d).read_text(encoding="utf-8"))

    if placeholder is not None:
        end = len(body) - (1 if has_sectpr else 0)
        new = list(body)[start:end]
        for e in new:
            placeholder._p.addprevious(e)
        placeholder._p.getparent().remove(placeholder._p)

    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    print(f"Built {out} from {len(drafts)} drafts "
          f"({'placeholder' if placeholder is not None else 'appended'}).")
    print(f"Open markers highlighted: {b.markers}")
    if b.missing_styles:
        print("Styles missing in template (fell back): " + ", ".join(sorted(b.missing_styles)))
    for w in b.warnings:
        print("WARNING: " + w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
