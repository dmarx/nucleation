# scratch/studies/lead-tmpyndan/analyse.py: characterize the dated notes parsed by parse_notes.py
"""    python3 -I scratch/studies/lead-tmpyndan/analyse.py notes.csv"""
import csv
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from datetime import date

KINDS = [  # first match wins; order matters
    ("reading", r"\bread\b|\breread\b|\breadings?\b|, held\b|\bskimmed\b"),
    ("correction", r"correct|erratum|\bfix|misattribut|mistak|wrong"),
    ("status", r"promot|status|\bdone\b|retir|supersed|reject|adopt|demot|answered"),
    ("ruling", r"owner|ruling|ruled|\bruling\b"),
    ("recheck", r"recheck|re-check|audit|sweep|review|premise check|check"),
    ("reframe", r"refram|restat|narrow|split|renam"),
    ("exchange", r'from "|the exchange|exchange "|\bu\d+\b|\ba\d+\b|filed|filing|brainstorm|workshop|session'),
    ("lead-or-run", r"lead-\d+|lead-tmp|\brun\b|re-?derived|derivation|simulat|carried out|measured|predicted|table for|theorem"),
    ("manuscript", r"manuscript"),
    ("held-now", r"now held|registered|held\b"),
]


def kind(h: str) -> str:
    h = h.lower()
    for k, rx in KINDS:
        if re.search(rx, h):
            return k
    return "other" if h else "unlabelled"


def d(s):
    return date.fromisoformat(s)


def burst(gaps):
    if len(gaps) < 2:
        return None
    m, s = st.mean(gaps), st.pstdev(gaps)
    return (s - m) / (s + m) if s + m else None


def main(path):
    R = list(csv.DictReader(open(path, encoding="utf-8")))
    for r in R:
        r["kind"] = kind(r["heading"])
    by = defaultdict(list)
    for r in R:
        by[r["entry"]].append(r)
    n = Counter(len(v) for v in by.values())
    print("== notes per entry (entries with >=1 note)")
    for lo, hi in [(1, 1), (2, 2), (3, 4), (5, 9), (10, 19), (20, 99)]:
        print(f"  {lo}-{hi}: {sum(c for k, c in n.items() if lo <= k <= hi)} entries,"
              f" {sum(k * c for k, c in n.items() if lo <= k <= hi)} notes")
    print("== by scheme: entries with notes, notes, mean, max")
    sc = defaultdict(list)
    for e, v in by.items():
        sc[v[0]["scheme"]].append(len(v))
    for s, v in sorted(sc.items(), key=lambda x: -sum(x[1]))[:10]:
        print(f"  {s}: {len(v)} entries, {sum(v)} notes, mean {st.mean(v):.1f}, max {max(v)}")
    print("== kinds (from headings)")
    kc = Counter(r["kind"] for r in R)
    for k, c in kc.most_common():
        print(f"  {k}: {c} ({c / len(R):.0%}), median words "
              f"{st.median(int(r['body_words']) for r in R if r['kind'] == k):.0f}")
    print("== notes per calendar month")
    mc = Counter(r["note_date"][:7] for r in R)
    print("  " + ", ".join(f"{k}: {v}" for k, v in sorted(mc.items())))
    # filing events: same date + same heading, touching several entries
    ev = defaultdict(set)
    for r in R:
        if r["heading"]:
            ev[(r["note_date"], r["heading"])].add(r["entry"])
    fan = Counter(min(len(v), 20) for v in ev.values())
    multi = [v for v in ev.values() if len(v) > 1]
    print("== filing events (same date and heading)")
    print(f"  {len(ev)} events; {len(multi)} touch >1 entry, holding "
          f"{sum(len(v) for v in multi)} of {sum(1 for r in R if r['heading'])} headed notes")
    print("  fan-out: " + ", ".join(f"{k}{'+' if k == 20 else ''}: {v}" for k, v in sorted(fan.items())))
    big = sorted(ev.items(), key=lambda x: -len(x[1]))[:8]
    for (dt, h), v in big:
        print(f"    {len(v):3d} entries  {dt}  {h[:70]}")
    # same-day vs spread, per entry with >=2 notes
    print("== timing within an entry (entries with >=2 notes)")
    same, spans, Bs, gaps_all, days_k = 0, [], [], [], []
    for e, v in by.items():
        if len(v) < 2:
            continue
        ds = sorted(d(r["note_date"]) for r in v)
        distinct = len(set(ds))
        days_k.append((len(v), distinct))
        if distinct == 1:
            same += 1
        spans.append((ds[-1] - ds[0]).days)
        g = [(b - a).days for a, b in zip(ds, ds[1:])]
        gaps_all += g
        b = burst(g)
        if b is not None and len(v) >= 5:
            Bs.append(b)
    tot = len(spans)
    print(f"  {tot} entries; all notes on one day: {same} ({same / tot:.0%})")
    print(f"  span days: median {st.median(spans)}, p90 {sorted(spans)[int(.9 * tot)]}, max {max(spans)}")
    z = sum(1 for x in gaps_all if x == 0)
    print(f"  gaps: {len(gaps_all)}; zero-day {z} ({z / len(gaps_all):.0%}); "
          f"median nonzero {st.median([x for x in gaps_all if x]):.0f} days")
    print(f"  burstiness B over entries with >=5 notes (n={len(Bs)}): median {st.median(Bs):.2f}"
          f" (0 = Poisson, 1 = maximally bursty, -1 = periodic); share B>0: "
          f"{sum(1 for b in Bs if b > 0) / len(Bs):.0%}")
    hi = [(k, dd) for k, dd in days_k if k >= 10]
    print(f"  entries with >=10 notes: {len(hi)}; median distinct note-days {st.median(dd for _, dd in hi)}")
    # entry age vs count
    print("== notes vs entry age (days from created to newest note date in record)")
    last = max(d(r["note_date"]) for r in R)
    buckets = defaultdict(list)
    for e, v in by.items():
        try:
            age = (last - d(v[0]["created"][:10])).days
        except ValueError:
            continue
        buckets[min(age // 14, 6)].append(len(v))
    for b, v in sorted(buckets.items()):
        print(f"  age {b * 14}-{b * 14 + 13}{'+' if b == 6 else ''}d: {len(v)} entries, mean notes {st.mean(v):.1f}")
    print("== top entries")
    for e, v in sorted(by.items(), key=lambda x: -len(x[1]))[:12]:
        ks = Counter(r["kind"] for r in v)
        ds = sorted({r["note_date"] for r in v})
        print(f"  {e} ({v[0]['status']}): {len(v)} notes on {len(ds)} days {ds[0]}..{ds[-1]}; "
              + ", ".join(f"{k} {c}" for k, c in ks.most_common(4)))


if __name__ == "__main__":
    main(sys.argv[1])
