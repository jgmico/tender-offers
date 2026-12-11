"""Create a new offer folder from templates/offer-scaffold.

Usage: python tools/new_offer.py <offer-id>
Offer id: YYYY-NN-client-short-topic (lowercase, digits, hyphens).
"""
import datetime
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAFFOLD = ROOT / "templates" / "offer-scaffold"
OFFERS = ROOT / "offers"
ID_RE = re.compile(r"^\d{4}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*$")
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml"}


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    offer_id = sys.argv[1].strip()
    if not ID_RE.match(offer_id):
        print(f"Invalid offer id '{offer_id}'. Expected e.g. 2026-01-acme-data-platform")
        return 1
    dest = OFFERS / offer_id
    if dest.exists():
        print(f"Offer already exists: {dest}")
        return 1

    today = datetime.date.today().isoformat()
    shutil.copytree(SCAFFOLD, dest, ignore=shutil.ignore_patterns(".gitkeep"))
    for f in dest.rglob("*"):
        if f.is_file() and f.suffix in TEXT_SUFFIXES:
            text = f.read_text(encoding="utf-8")
            text = text.replace("{{OFFER_ID}}", offer_id).replace("{{CREATED}}", today)
            f.write_text(text, encoding="utf-8")
    (dest / "work" / "logs" / "activity.log").write_text(
        f"{datetime.datetime.now().isoformat(timespec='seconds')}\tsetup\toffer created\n",
        encoding="utf-8",
    )
    print(f"Created {dest.relative_to(ROOT)}")
    print("Next: drop files into 00-tender/, 01-templates/, 02-past-proposals/ and fill offer.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
