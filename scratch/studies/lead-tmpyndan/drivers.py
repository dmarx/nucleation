# scratch/studies/lead-tmpyndan/drivers.py: what drives an entry's note count (citation in-degree, event share, streaks against a null)
"""    python3 -I scratch/studies/lead-tmpyndan/drivers.py notes.csv record"""
import csv
import random
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

CODE = re.compile(r"\b((?:CLAIM|QUESTION|THEORY|CASE|TERM|LEAD|ARG|SYNTHESIS|NOTE|LIT|DISTINCTION)-(?:\d+|tmp[a-z0-9]{5}))\b")


def burst(ds):
    g = [(b - a).days for a, b in zip(ds, ds[1:])]
    if len(g) < 2:
        return None
    m, s = st.mean(g), st.pstdev(g)
    return (s - m) / (s + m) if s + m else None


def spearman(x, y):
    def rank(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0] * len(v)
        for k, i in enumerate(o):
            r[i] = k
        return r
    rx, ry = rank(x), rank(y)
    mx, my = st.mean(rx), st.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    return num / (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** .5


def main(path, record):
    R = list(csv.DictReader(open(path, encoding="utf-8")))
    by = defaultdict(list)
    for r in R:
        by[r["entry"]].append(r)
    # citation in-degree: distinct other files citing the code
    indeg = Counter()
    for p in Path(record).glob("*.d/**/*.md"):
        for c in set(CODE.findall(p.read_text(encoding="utf-8", errors="ignore"))) - {p.stem}:
            indeg[c] += 1
    allents = [p.stem for p in Path(record).glob("*.d/**/*.md") if p.stem.split("-")[0] in
               {"CLAIM", "QUESTION", "TERM", "CASE", "THEORY"}]
    xs = [indeg[e] for e in allents]
    ys = [len(by.get(e, [])) for e in allents]
    print(f"== in-degree vs notes over {len(allents)} CLAIM/QUESTION/TERM/CASE/THEORY entries:"
          f" Spearman {spearman(xs, ys):.2f}")
    for lo, hi in [(0, 4), (5, 19), (20, 49), (50, 99), (100, 10**6)]:
        sel = [y for x, y in zip(xs, ys) if lo <= x <= hi]
        if sel:
            print(f"  cited by {lo}-{hi if hi < 10**6 else '+'} files: {len(sel)} entries, mean notes {st.mean(sel):.2f},"
                  f" share with >=5: {sum(1 for y in sel if y >= 5) / len(sel):.0%}")
    # event share
    ev = Counter((r["note_date"], r["heading"]) for r in R if r["heading"])
    for lo, hi in [(1, 4), (5, 9), (10, 99)]:
        sel = [r for e, v in by.items() if lo <= len(v) <= hi for r in v]
        sh = sum(1 for r in sel if r["heading"] and ev[(r["note_date"], r["heading"])] > 1) / len(sel)
        print(f"  entries with {lo}-{hi} notes: {sh:.0%} of their notes belong to a multi-entry event")
    # streaks against a null: dates resampled from the record's own note calendar
    pool = [date.fromisoformat(r["note_date"]) for r in R]
    obs, null = [], []
    random.seed(0)
    for e, v in by.items():
        if len(v) < 5:
            continue
        ds = sorted(date.fromisoformat(r["note_date"]) for r in v)
        b = burst(ds)
        if b is None:
            continue
        obs.append(b)
        bs = [burst(sorted(random.sample(pool, len(v)))) for _ in range(50)]
        null.append(st.mean([x for x in bs if x is not None]))
    print(f"== streaks, entries with >=5 notes (n={len(obs)}): burstiness median {st.median(obs):.2f}"
          f" observed vs {st.median(null):.2f} if their notes fell on random note-days of the record;"
          f" observed > null for {sum(1 for a, b in zip(obs, null) if a > b) / len(obs):.0%}")
    days = Counter(r["note_date"] for r in R)
    v = sorted(days.values())
    print(f"== record-wide: {len(days)} note-days, notes per day median {st.median(v)}, p90 {v[int(.9 * len(v))]}, max {v[-1]}")


if __name__ == "__main__":
    main(*sys.argv[1:])
