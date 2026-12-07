# scratch/sweeps/2026-12-07-history/holds_to_status_note.py — move "what holds it back" notes into status_note
"""Under ADR-188 a Proposed entry's reason for staying Proposed is its
`status_note`. This moves each "Note of DATE: what holds it back" section of
a Proposed entry there: every such note, in date order, one paragraph each,
opening "On DATE:", with link targets returned to bare codes. The sections
are removed from the body. Nothing else in the file changes.

Run from the repository root: python3 -I scratch/sweeps/2026-12-07-history/holds_to_status_note.py
"""
import re, textwrap, sys
from pathlib import Path
import yaml

SECTION = re.compile(r'^## Note of (\d{4}-\d\d-\d\d): what holds it back[^\n]*\n(.*?)(?=^## |\Z)', re.M | re.S)
LINK = re.compile(r'\[([A-Z]{2,12}-(?:\d{1,4}|tmp[a-z0-9]{5}))\]\([^)]*\)')

def paragraphs(date, text):
    text = LINK.sub(r'\1', text.strip())
    paras = [" ".join(p.split()) for p in re.split(r'\n\s*\n', text) if p.strip()]
    paras[0] = f"On {date}: {paras[0]}"
    return paras

def block(paras):
    lines = ["status_note: >-"]
    for k, p in enumerate(paras):
        if k: lines.append("")
        lines += textwrap.wrap(p, 72, initial_indent="  ", subsequent_indent="  ",
                               break_long_words=False, break_on_hyphens=False)
    return "\n".join(lines)

moved = 0; files = 0
for p in sorted(Path("record").rglob("*.md")):
    t = p.read_text(encoding="utf-8")
    if not t.startswith("---\n"): continue
    end = t.find("\n---", 4); fm, body = t[4:end], t[end + 4:]
    found = list(SECTION.finditer(body))
    if not found: continue
    meta = yaml.safe_load(fm)
    if meta.get("status") != "Proposed": continue
    assert "status_note" not in meta, p
    paras = [q for m in sorted(found, key=lambda m: m.group(1)) for q in paragraphs(m.group(1), m.group(2))]
    lines = fm.split("\n"); i = next(k for k, l in enumerate(lines) if l.startswith("status:"))
    new_fm = "\n".join(lines[:i + 1] + [block(paras)] + lines[i + 1:])
    new_meta = yaml.safe_load(new_fm)
    assert {k: v for k, v in new_meta.items() if k != "status_note"} == meta, p
    assert " ".join(new_meta["status_note"].split()) == " ".join(" ".join(paras).split()), p
    new_body = re.sub(r"\n{3,}", "\n\n", SECTION.sub("", body)).rstrip("\n") + "\n"
    p.write_text("---\n" + new_fm + "\n---" + new_body, encoding="utf-8")
    moved += len(found); files += 1
print(f"moved {moved} notes into the status_note of {files} entries", file=sys.stderr)
