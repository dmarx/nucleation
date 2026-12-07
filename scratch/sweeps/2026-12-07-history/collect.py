# scratch/sweeps/2026-12-07-history/collect.py — every history item in the record, one JSON line each
import json, re, sys
from pathlib import Path
import yaml
root = Path(sys.argv[1])
out = open(sys.argv[2], "w")
for p in sorted((root / "record").rglob("*.md")):
    t = p.read_text(encoding="utf-8")
    if not t.startswith("---\n"): continue
    end = t.find("\n---", 4)
    try: meta = yaml.safe_load(t[4:end]) or {}
    except Exception: continue
    h = meta.get("history")
    if not isinstance(h, list): continue
    for i, item in enumerate(h):
        if not isinstance(item, dict): continue
        out.write(json.dumps({"path": str(p.relative_to(root)), "i": i, "n": len(h),
            "version": item.get("version"), "date": str(item.get("date")),
            "note": str(item.get("note") or item.get("change") or ""), "keys": sorted(item),
            "doc_version": meta.get("version"), "status": meta.get("status")}) + "\n")
