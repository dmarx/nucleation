# scratch/sweeps/2026-12-08-history/apply.py — in one pass per file: remove the frivolous history
# items (the last one becomes one word, as on 2026-12-07), and drop citations of the superseded
# ADR-047, 104, 077 and 076 from the items kept, outside decisions.d. Nothing but `history` changes.
import json, re, sys, collections, textwrap
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).parent))
from strip import strip, C
root = Path(sys.argv[1]); items = json.load(open(sys.argv[2])); left_out = open(sys.argv[3], "w")
WORD = {"status": "status", "note-pointer": "note", "metadata": "metadata"}
DOM = re.compile(r"\b[\w-]+\.(?:com|org|net|edu|io|gov|ac\.\w+|de|uk)\b")

def guard(i, meta):
    """Keep a LIT status item that may hold search detail its status note lacks."""
    if i["kind"] != "status" or not i["path"].startswith("record/literature.d"): return False
    sn = str(meta.get("status_note") or ""); doms = set(DOM.findall(i["note"]))
    return len(i["note"]) > 200 and (not sn or (doms and not all(d in sn for d in doms)))

def note_span(blk):
    k = next(j for j, l in enumerate(blk) if re.match(r"^(- |  )note:", l))
    e = next((j for j in range(k + 1, len(blk)) if re.match(r"^(  \S|- )", blk[j])), len(blk))
    return k, e

def rewrap(blk, text):
    k, e = note_span(blk)
    body = blk[k + 1:e]
    ind = (re.match(r"^\s*", body[0]).group(0) if body else "    ") or "    "
    width = max([len(l) for l in body] + [80])
    lines = textwrap.wrap(text, width=width, initial_indent=ind, subsequent_indent=ind,
                          break_on_hyphens=False, break_long_words=False)
    return blk[:k] + [blk[k][:2] + "note: >-"] + lines + blk[e:]

by = collections.defaultdict(dict)
for i in items:
    if i["kind"] != "keep": by[i["path"]][i["i"]] = i
    elif re.search(C, i["note"]) and not i["path"].startswith("record/decisions.d"): by[i["path"]][i["i"]] = i
stats = collections.Counter()
for path, marks in sorted(by.items()):
    p = root / path; t = p.read_text(encoding="utf-8"); end = t.find("\n---", 4); fm = t[4:end]
    meta = yaml.safe_load(fm); hist = meta["history"]
    lines = fm.split("\n"); h0 = lines.index("history:")
    h1 = next((k for k in range(h0 + 1, len(lines)) if lines[k] and not lines[k].startswith((" ", "-"))), len(lines))
    starts = [k for k in range(h0 + 1, h1) if lines[k].startswith("- ")]
    assert len(starts) == len(hist), path
    blocks = [lines[s:e] for s, e in zip(starts, starts[1:] + [h1])]
    out, want = [], []
    for idx, blk in enumerate(blocks):
        m = marks.get(idx); h = dict(hist[idx])
        if m and m["kind"] == "keep":
            note = str(h.get("note") or "")
            flat = " ".join(note.split())
            new = strip(flat) if "\n" not in note.strip() else None
            if new is None or "note" not in h:
                left_out.write(json.dumps({"path": path, "i": idx, "note": flat}) + "\n"); stats["left"] += 1
                out.append(blk); want.append(h); continue
            blk = rewrap(blk, new); h["note"] = new; stats["stripped"] += 1
            out.append(blk); want.append(h); continue
        if not m or guard(m, meta): out.append(blk); want.append(h); continue
        if idx == len(blocks) - 1:
            k, e = note_span(blk)
            blk = blk[:k] + [blk[k][:2] + "note: " + WORD[m["kind"]]] + blk[e:]
            h["note"] = WORD[m["kind"]]; out.append(blk); want.append(h); stats["word:" + m["kind"]] += 1
        else:
            stats["removed:" + m["kind"]] += 1
    new_fm = "\n".join(lines[:h0 + 1] + [l for b in out for l in b] + lines[h1:])
    new = yaml.safe_load(new_fm)
    assert {k: v for k, v in new.items() if k != "history"} == {k: v for k, v in meta.items() if k != "history"}, path
    assert new["history"] == want, path
    assert new["history"][-1]["version"] == hist[-1]["version"], path
    if new_fm != fm:
        p.write_text("---\n" + new_fm + t[end:], encoding="utf-8"); stats["files"] += 1
print(dict(stats))
