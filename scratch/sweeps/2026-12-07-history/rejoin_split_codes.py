# scratch/sweeps/2026-12-07-history/rejoin_split_codes.py — rejoin codes a line wrap split, and resolve stale temporary ones
"""A wrap that breaks at a code's hyphen ("CLAIM-" at a line's end, "tmpdpnid"
at the next one's start) leaves a code no scan reads: concretization never
renumbered it, and the reader sees "CLAIM- tmpdpnid". This rejoins each one,
and replaces a temporary code with the code it became (from `formerly:`).

Run from the repository root:
python3 -I scratch/sweeps/2026-12-07-history/rejoin_split_codes.py
"""
import re, sys
from pathlib import Path
import yaml

SPLIT = re.compile(r'\b([A-Z]{2,12})-(?:\n[ \t]*| )((?:\d{1,4}|tmp[a-z0-9]{5})\b)')
became = {}
for p in Path("record").rglob("*.md"):
    t = p.read_text(encoding="utf-8")
    if not t.startswith("---\n"): continue
    try: meta = yaml.safe_load(t[4:t.find("\n---", 4)]) or {}
    except Exception: continue
    for old in meta.get("formerly") or []:
        became[str(old)] = p.stem
fixed, unresolved = 0, []
for p in sorted(Path("record").rglob("*.md")):
    t = p.read_text(encoding="utf-8")
    def join(m):
        global fixed
        code = f"{m.group(1)}-{m.group(2)}"
        if m.group(2).startswith("tmp"):
            if code in became: code = became[code]
            else: unresolved.append(f"{p}: {code}")
        fixed += 1
        return code
    new = SPLIT.sub(join, t)
    if new != t:
        if t.startswith("---\n"):
            yaml.safe_load(new[4:new.find("\n---", 4)])  # still parses
        p.write_text(new, encoding="utf-8")
print(f"rejoined {fixed}; temporary codes with no successor: {unresolved}", file=sys.stderr)
