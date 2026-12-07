# scratch/sweeps/2026-12-07-history/apply.py — remove frivolous history items; reduce a frivolous last item to one word
import json, re, sys, collections
from pathlib import Path
import yaml
root = Path(sys.argv[1]); items = json.load(open(sys.argv[2]))
WORD = {"status": "status", "note-pointer": "note", "metadata": "metadata"}
DOM = re.compile(r"\b[\w-]+\.(?:com|org|net|edu|io|gov|ac\.\w+|de|uk)\b")

def front(t):
    end = t.find("\n---", 4); return t[4:end], end

def guard(i, meta):
    """Keep a LIT status item that may hold search detail its status note lacks."""
    if i["kind"] != "status" or not i["path"].startswith("record/literature.d"): return False
    sn = str(meta.get("status_note") or ""); doms = set(DOM.findall(i["note"]))
    return len(i["note"]) > 200 and (not sn or (doms and not all(d in sn for d in doms)))

by = collections.defaultdict(dict)
for i in items:
    if i["kind"] != "keep": by[i["path"]][i["i"]] = i
stats = collections.Counter()
for path, marks in sorted(by.items()):
    p = root / path; t = p.read_text(encoding="utf-8"); fm, end = front(t)
    meta = yaml.safe_load(fm); hist = meta["history"]
    lines = fm.split("\n"); h0 = lines.index("history:")
    h1 = next((k for k in range(h0 + 1, len(lines)) if lines[k] and not lines[k].startswith((" ", "-"))), len(lines))
    starts = [k for k in range(h0 + 1, h1) if lines[k].startswith("- ")]
    assert len(starts) == len(hist), path
    blocks = [lines[s:e] for s, e in zip(starts, starts[1:] + [h1])]
    out = []
    for idx, blk in enumerate(blocks):
        m = marks.get(idx)
        if not m or guard(m, meta): out.append(blk); continue
        if idx == len(blocks) - 1:
            # the last item: keep version and date, the note becomes one word
            k = next(j for j, l in enumerate(blk) if re.match(r"^(- |  )note:", l))
            e = next((j for j in range(k + 1, len(blk)) if re.match(r"^  \S", blk[j])), len(blk))
            blk = blk[:k] + [blk[k][:2] + "note: " + WORD[m["kind"]]] + blk[e:]
            out.append(blk); stats["word:" + m["kind"]] += 1
        else:
            stats["removed:" + m["kind"]] += 1
    new_lines = lines[:h0 + 1] + [l for b in out for l in b] + lines[h1:]
    new_fm = "\n".join(new_lines); new = yaml.safe_load(new_fm)
    # nothing but history changed; the lint's rule still holds
    assert {k: v for k, v in new.items() if k != "history"} == {k: v for k, v in meta.items() if k != "history"}, path
    v = int(new.get("version", 1) or 1)
    assert new["history"] and new["history"][-1]["version"] == hist[-1]["version"], path
    assert v == 1 or new["history"][-1]["version"] == v or hist[-1]["version"] != v, path
    p.write_text("---\n" + new_fm + t[end:], encoding="utf-8"); stats["files"] += 1
print(dict(stats))
