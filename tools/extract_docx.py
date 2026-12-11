"""Extract a Word document to Markdown (+ images) so Claude can read it.

Usage:
  python tools/extract_docx.py <input.docx> <output-dir> [--styles]

Writes:
  <output-dir>/content.md    body in reading order: headings, paragraphs, lists, tables, images
  <output-dir>/media/*       embedded images, referenced from content.md
  <output-dir>/styles.md     (with --styles) paragraph/table styles defined and used: for templates

Headers, footers, text boxes and comments are not extracted (headers/footers are listed in styles.md).
"""
import re
import sys
from collections import Counter
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

HEADING_RE = re.compile(r"(heading|t[ií]tulo|titre|überschrift)\s*(\d)", re.I)


def heading_level(style_name: str) -> int:
    if not style_name:
        return 0
    if style_name.lower() == "title":
        return 1
    m = HEADING_RE.search(style_name)
    return int(m.group(2)) if m else 0


def is_list(p: Paragraph) -> bool:
    name = (p.style.name or "").lower() if p.style is not None else ""
    if "list" in name or "lista" in name or "viñeta" in name:
        return True
    ppr = p._p.pPr
    return ppr is not None and ppr.numPr is not None


def run_text(run) -> str:
    t = run.text
    if not t.strip():
        return t
    if run.bold and run.italic:
        return f"***{t}***"
    if run.bold:
        return f"**{t}**"
    if run.italic:
        return f"*{t}*"
    return t


class Extractor:
    def __init__(self, doc, out: Path):
        self.doc = doc
        self.out = out
        self.media = out / "media"
        self.saved = {}

    def images_in(self, p: Paragraph) -> list[str]:
        refs = []
        for blip in p._p.iter(qn("a:blip")):
            rid = blip.get(qn("r:embed"))
            if not rid or rid not in p.part.related_parts:
                continue
            part = p.part.related_parts[rid]
            name = Path(str(part.partname)).name
            if name not in self.saved:
                self.media.mkdir(parents=True, exist_ok=True)
                (self.media / name).write_bytes(part.blob)
                self.saved[name] = True
            refs.append(f"media/{name}")
        return refs

    def paragraph(self, p: Paragraph) -> str:
        style = p.style.name if p.style is not None else ""
        text = "".join(run_text(r) for r in p.runs).strip() or p.text.strip()
        imgs = self.images_in(p)
        lines = []
        level = heading_level(style)
        if text:
            if level:
                lines.append("#" * min(level, 6) + " " + p.text.strip())
            elif is_list(p):
                ilvl = 0
                ppr = p._p.pPr
                if ppr is not None and ppr.numPr is not None and ppr.numPr.ilvl is not None:
                    ilvl = int(ppr.numPr.ilvl.val)
                lines.append("  " * ilvl + "- " + text)
            else:
                lines.append(text)
            if style and style not in ("Normal",) and not level:
                lines[-1] += f"  <!-- style: {style} -->"
        for ref in imgs:
            lines.append(f"![image]({ref})")
        return "\n".join(lines)

    def table(self, t: Table) -> str:
        rows = []
        for r in t.rows:
            cells = []
            for c in r.cells:
                cell_txt = " <br> ".join(x.text.strip() for x in c.paragraphs if x.text.strip())
                for x in c.paragraphs:
                    for ref in self.images_in(x):
                        cell_txt += f" ![image]({ref})"
                cells.append(cell_txt.replace("|", "\\|"))
            rows.append(cells)
        if not rows:
            return ""
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        md = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
        md += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        style = t.style.name if t.style is not None else ""
        return f"<!-- table style: {style} -->\n" + "\n".join(md)

    def run(self) -> str:
        blocks = []
        body = self.doc.element.body
        for child in body.iterchildren():
            if child.tag == qn("w:p"):
                b = self.paragraph(Paragraph(child, self.doc))
            elif child.tag == qn("w:tbl"):
                b = self.table(Table(child, self.doc))
            elif child.tag == qn("w:sdt"):  # content controls (e.g., TOC, cover blocks)
                texts = [t.text for t in child.iter(qn("w:t")) if t.text]
                b = f"<!-- content control: {' '.join(texts)[:300]} -->" if texts else ""
            else:
                b = ""
            if b:
                blocks.append(b)
        return "\n\n".join(blocks) + "\n"


def styles_report(doc, src: Path) -> str:
    used = Counter()
    for p in doc.paragraphs:
        if p.style is not None:
            used[p.style.name] += 1
    for t in doc.tables:
        if t.style is not None:
            used["[table] " + t.style.name] += 1
    lines = [f"# Styles: {src.name}", "", "## Used in body (count)", ""]
    lines += [f"- {k}: {v}" for k, v in used.most_common()]
    lines += ["", "## Defined paragraph styles", ""]
    lines += [f"- {s.name}" for s in doc.styles if s.type == 1]
    lines += ["", "## Defined table styles", ""]
    lines += [f"- {s.name}" for s in doc.styles if s.type == 3]
    lines += ["", "## Sections, headers and footers", ""]
    for i, s in enumerate(doc.sections):
        h = " / ".join(p.text for p in s.header.paragraphs if p.text.strip())
        f = " / ".join(p.text for p in s.footer.paragraphs if p.text.strip())
        lines.append(f"- Section {i + 1}: page {s.page_width.cm:.1f}x{s.page_height.cm:.1f} cm; "
                     f"header: '{h}'; footer: '{f}'")
    has_ph = any("{{CONTENT}}" in p.text for p in doc.paragraphs)
    lines += ["", f"Content placeholder {{{{CONTENT}}}} present: {'yes' if has_ph else 'no'}"]
    return "\n".join(lines) + "\n"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__)
        return 1
    src, out = Path(args[0]), Path(args[1])
    out.mkdir(parents=True, exist_ok=True)
    doc = Document(str(src))
    ex = Extractor(doc, out)
    md = f"<!-- extracted from: {src.name} -->\n\n" + ex.run()
    (out / "content.md").write_text(md, encoding="utf-8")
    if "--styles" in sys.argv:
        (out / "styles.md").write_text(styles_report(doc, src), encoding="utf-8")
    print(f"{src.name}: {len(md.splitlines())} lines, {len(ex.saved)} images -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
