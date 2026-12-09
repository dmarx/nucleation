"""Summarize results_long.jsonl beside the same seeds at T = 600 from
results_joint.jsonl: python3 -I summarize_long.py results_long.jsonl results_joint.jsonl"""
import json
import sys

import numpy as np

L = [json.loads(line) for line in open(sys.argv[1]) if line.strip()]
S = {(r["world"], r["seed"]): r for r in map(json.loads, open(sys.argv[2]))}
arms = ["R", "FR-oracle", "J", "J-avg"]


def ms(v):
    v = np.asarray(v, float)
    return f"{v.mean():.3f}±{v.std(ddof=1) if len(v) > 1 else 0:.3f}"


for w in ["coupled", "driver", "mixed"]:
    rs = [r for r in L if r["world"] == w]
    if not rs:
        continue
    seeds = sorted(r["seed"] for r in rs)
    T = rs[0]["T"]
    print(f"## {w}: seeds {seeds}, T = {T} beside T = 600")
    for m in ["cut_mae", "pulse_rmse", "within_group_A"]:
        cells = []
        for a in arms + (["truth"] if m == "within_group_A" else []):
            long_ = [r[m][a] for r in rs]
            m600 = "pulse_rmse" if m == "pulse_rmse" else m
            short = [S[(w, s)][m600][a] for s in seeds]
            cells.append(f"{a} {ms(long_)} (600: {ms(short)})")
        print(f"  {m}: " + "; ".join(cells))
    print("  J features (>= 2 members): " + ms([r["n_features_J"] for r in rs])
          + f" (600: {ms([S[(w, s)]['n_features']['J'] for s in seeds])})")
    print("  J Jaccard with groups: " + ms([r["jaccard_J"] for r in rs]))
    print("  per seed, J-avg cut error / FR-oracle's: "
          + str([round(r["cut_mae"]["J-avg"] / r["cut_mae"]["FR-oracle"], 1) for r in rs]))
    print("  per seed, J-avg pulse error / FR-oracle's: "
          + str([round(r["pulse_rmse"]["J-avg"] / r["pulse_rmse"]["FR-oracle"], 2) for r in rs]))
    print("  chain kept: " + str([r["joint_chain"] for r in rs]))
    print()
