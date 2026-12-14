# scratch/studies/lead-tmpyndan/parse_notes.py: parse every dated note on the record into one row per note
"""Writes notes.csv: one row per "## Note of DATE: heading" section.

    python3 -I scratch/studies/lead-tmpyndan/parse_notes.py [record_dir] [out.csv]
"""
import csv
import re
import sys
from pathlib import Path

import yaml

HEAD = re.compile(r"^## Note of (\d{4}-\d{2}-\d{2})(.*)$", re.M)
SECTION = re.compile(r"^## ", re.M)


def front(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    try:
        return yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError:
        return {}


def rows(record: Path):
    for p in sorted(record.glob("*.d/**/*.md")):
        text = p.read_text(encoding="utf-8", errors="ignore")
        heads = list(HEAD.finditer(text))
        if not heads:
            continue
        fm = front(text)
        first = heads[0].start()
        for i, m in enumerate(heads):
            nxt = SECTION.search(text, m.end())
            body = text[m.end(): nxt.start() if nxt else len(text)]
            yield {
                "entry": p.stem,
                "scheme": p.stem.split("-")[0],
                "status": fm.get("status", ""),
                "created": str(fm.get("date", "")),
                "note_date": m.group(1),
                "heading": (m.group(2) or "").lstrip(" :,—-").strip(),
                "ordinal": i + 1,
                "n_notes": len(heads),
                "body_words": len(body.split()),
                "entry_words": len(text[:first].split()),
                "body": " ".join(body.split())[:600],
            }


def main(record: str = "record", out: str = "notes.csv") -> None:
    rs = list(rows(Path(record)))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0]))
        w.writeheader()
        w.writerows(rs)
    print(f"{len(rs)} notes on {len({r['entry'] for r in rs})} entries -> {out}")


if __name__ == "__main__":
    main(*sys.argv[1:])
