# scratch/studies/upkeep-attention/per_touch.py
"""CLAIM-863's test, as far as git can make it: per touch of a claim (any
non-mechanical commit that changes its file), is a substantive revision
less likely when the claim has inbound rests_on/grounds edges? Stratified
by age bin; Mantel-Haenszel odds ratio; cluster bootstrap over claims."""
import os, sys, bisect, json
import numpy as np
os.environ.setdefault("DATA", "data")
sys.argv = [sys.argv[0]]
import analyze as A
from collections import defaultdict
AGE = [0, 1, 3, 7, 14, 28, 1e9]
def inb_at(c, t):
    n = 0
    for tt, k in A.INB[c]:
        if tt <= t: n = k
        else: break
    return n
rows = defaultdict(list)  # claim -> [(agebin, exposed, substantive)]
seen = set()
for r in A.R:
    c = r["claim"]
    if c not in A.t0 or r["kind"] in ("created", "deleted", "mechanical"): continue
    k = (c, r["t"], r["s"])
    if k in seen: continue
    seen.add(k)
    age = (r["t"] - A.t0[c]) / A.DAY
    ab = bisect.bisect_right(AGE, age) - 1
    rows[c].append((ab, 1 if inb_at(c, r["t"]) > 0 else 0, 1 if r["kind"] == "substantive" else 0))
def mh(cs):
    num = den = 0.0
    for ab in range(len(AGE) - 1):
        a = b = cc = d = 0
        for c in cs:
            for x, e, s in rows[c]:
                if x != ab: continue
                if e and s: a += 1
                elif e: b += 1
                elif s: cc += 1
                else: d += 1
        n = a + b + cc + d
        if n: num += a * d / n; den += b * cc / n
    return num / den if den else float("nan")
cs = [c for c in rows]
tot = defaultdict(lambda: [0, 0])
for c in cs:
    for x, e, s in rows[c]: tot[e][0] += s; tot[e][1] += 1
est = mh(cs)
rng = np.random.default_rng(863)
bs = [mh(list(rng.choice(cs, len(cs)))) for _ in range(300)]
print(json.dumps({"touches": {k: v for k, v in tot.items()},
  "p_sub_exposed": tot[1][0] / tot[1][1], "p_sub_unexposed": tot[0][0] / tot[0][1],
  "mh_or": est, "ci95": [float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))]}, indent=1))
