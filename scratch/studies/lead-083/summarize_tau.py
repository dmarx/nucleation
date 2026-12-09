"""Print the verdict tables of the run of 2026-12-09 from tau_results.jsonl.

Under a unit-information Occam threshold, tau^2 = ln n, a ratio rho passes
iff n < exp(rho^2). For each form the window of n in which it passes and
every comparison set fails is printed ("none" when there is none).
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = {}
with open(os.path.join(HERE, "tau_results.jsonl")) as fh:
    for line in fh:
        d = json.loads(line)
        R[d["key"]] = d["result"]


def nmax(rho):
    """Largest integer n with ln n < rho^2."""
    return math.ceil(math.exp(rho ** 2)) - 1


def window(form, best_other):
    lo, hi = max(nmax(best_other) + 1, 2), nmax(form)
    return f"n in [{lo}, {hi}]" if hi >= lo else "none"


print("Kuramoto: form against 2000 random sets of its size")
for arm in ("B", "C"):
    for name, v in R[f"null|{arm}"].items():
        if not isinstance(v, dict):
            continue
        f, q = v["form_rho"], v["null"]
        big = f >= 30
        print(f"  {arm} {name:16s} form {f:10.3f}  null q50 {q['q50']:.3f} q95 {q['q95']:.3f} "
              f"q99 {q['q99']:.3f} max {q['max']:.3f}  p {v['p']:.4f}  "
              f"passes tau^2=ln n for n<={'any' if big else nmax(f)}; singled out: "
              f"{'n >= 2' if big else window(f, q['max'])}")

print("\nKink: best segment holding it against best vacuum segment of the same length")
for h, rows in R["kink|rel"].items():
    for L, v in rows.items():
        print(f"  h {h:5s} length {L:5s} kink {v['kink']:.3f} vacuum {v['vacuum']:.3f} "
              f"ratio {v['ratio']:.2f}  singled out under tau^2=ln n: {window(v['kink'], v['vacuum'])}")

print("\nSwap: cluster with k members swapped for drifting ones (median rho)")
for k, v in R["swap|B"].items():
    print(f"  k {k:3s} signed {v['realized_signed']['q50']:.3f} (max {v['realized_signed']['max']:.3f})"
          f"  abs {v['realized_abs']['q50']:.3f}")
print("Window halves:", R["window|B"])

print("\nTransfer entropy, PCA-reduced source (nats)")
for k, v in R.items():
    if k.startswith("tepca|"):
        if "form" in v:
            print(f"  {k}: form from rest {v['form']['from_rest']:.3f}; random sets "
                  f"{[round(x, 3) for x in v['random_same_size']['from_rest']]}; "
                  f"members still locked {v['form_members_still_locked']}/{v['form_size']}")
        else:
            print(f"  {k}: kink X {v['te_kink_position_from_field']:.3f}; field 1 from centre "
                  f"{v['te_field_one_unit_from_centre_from_rest']:.3f}; vacuum segment "
                  f"{v['te_vacuum_segment_from_rest_of_field']:.3f}; X range {v['X_range']}")
