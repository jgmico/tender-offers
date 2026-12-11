"""Find leftovers from past proposals and open markers in an offer's drafts.

Usage: python tools/check_leftovers.py offers/<id> [--extra "term1,term2"]

- Forbidden terms come from `forbidden_terms` in offer.md (YAML list) plus --extra.
  Matching is case- and accent-insensitive.
- Also lists open [[INPUT/DECISION/CHECK]] markers per file.
Exit code 1 if any forbidden term is found.
"""
import re
import sys
import unicodedata
from pathlib import Path

MARKER_RE = re.compile(r"\[\[(INPUT|DECISION|CHECK):\s*(.+?)\]\]")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def forbidden_terms(offer_md: Path) -> list[str]:
    text = offer_md.read_text(encoding="utf-8")
    m = re.search(r"^forbidden_terms:\s*\[(.*?)\]", text, re.M | re.S)
    if m:
        items = [x.strip().strip("'\"") for x in m.group(1).split(",")]
        return [x for x in items if x]
    m = re.search(r"^forbidden_terms:\s*\n((?:\s+-\s*.+\n)+)", text, re.M)
    if m:
        return [x.strip()[1:].strip().strip("'\"") for x in m.group(1).splitlines() if x.strip()]
    return []


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:]]
    if not args:
        print(__doc__)
        return 1
    offer = Path(args[0])
    terms = forbidden_terms(offer / "offer.md")
    if "--extra" in args:
        terms += [t.strip() for t in args[args.index("--extra") + 1].split(",") if t.strip()]
    drafts = sorted((offer / "work" / "drafts").glob("*.md"))
    print(f"Forbidden terms ({len(terms)}): {', '.join(terms) or '(none: set forbidden_terms in offer.md!)'}")
    found = 0
    for d in drafts:
        for n, line in enumerate(d.read_text(encoding="utf-8").splitlines(), 1):
            nl = norm(line)
            for t in terms:
                if re.search(r"(?<!\w)" + re.escape(norm(t)) + r"(?!\w)", nl):
                    found += 1
                    print(f"LEFTOVER {d.name}:{n}: '{t}' -> {line.strip()[:140]}")
    print()
    total = 0
    for d in drafts:
        ms = MARKER_RE.findall(d.read_text(encoding="utf-8"))
        if ms:
            total += len(ms)
            print(f"{d.name}: {len(ms)} open markers")
            for kind, txt in ms:
                print(f"   [{kind}] {txt[:120]}")
    print(f"\nLeftovers: {found} | Open markers: {total} | Drafts checked: {len(drafts)}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
