# scratch/studies/lead-tmpyndan/viz/fig_hawkes.py: study 2's figure, from run_hawkes's output
"""python3 -I fig_hawkes.py DS_PICKLE OUTDIR"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import community_labels, short  # noqa: E402
from hawkes import CHANNELS  # noqa: E402
from style import INK, INK2, OTHER, SERIES, setup  # noqa: E402


def main(ds: str, out: str) -> None:
    r = json.loads(Path(out, "2-hawkes.json").read_text())
    raw = pickle.load(open(ds, "rb"))
    lab = community_labels(raw["nodes"], raw["act"])
    setup()
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.4), gridspec_kw={"width_ratios": [1, 1.1, 1.6]})
    ax = axes[0]
    b, ll = zip(*r["profile"])
    ax.plot(b, np.array(ll) - max(ll), color=SERIES[0], marker="o", ms=6)
    ax.set_xscale("log", base=2)
    ax.set_xlabel("decay β, per day (half-life ln2/β)")
    ax.set_ylabel("log-likelihood less its maximum")
    ax.set_title("Profile of the decay", fontsize=10, loc="left")
    ax = axes[1]
    y = np.arange(len(CHANNELS))
    for i, ch in enumerate(CHANNELS):
        for off, key, colr in ((-0.18, "nulls", OTHER), (0.18, "relabelled", SERIES[1])):
            nv = [n[ch] for n in r.get(key, [])]
            if nv:
                ax.plot([min(nv), max(nv) + 1e-3], [i + off, i + off], color=colr, lw=5, solid_capstyle="round")
        ax.plot(r["alpha"][ch], i, "o", color=SERIES[0], ms=8)
        ax.text(r["alpha"][ch] + 0.006, i - 0.05, f"{r['alpha'][ch]:.3f}", color=INK2, fontsize=8, va="center")
    ax.set_yticks(y, CHANNELS)
    ax.invert_yaxis()
    ax.set_xlabel(f"excitation weight α at β = {r['beta']:g}")
    ax.set_title("Real fit (blue dot); nulls: time-shifted (grey),\nsame-day same-cohort relabel (orange)",
                 fontsize=10, loc="left")
    ax = axes[2]
    sh = {int(c): v for c, v in r["share_by_comm"].items()}
    n = r["n_by_comm"]
    order = [c for c in lab.sort_values("activity", ascending=False).index if n[c] >= 60][:14]
    left = np.zeros(len(order))
    names = ("baseline",) + CHANNELS
    colors = [OTHER] + SERIES[:4]
    for k, (nm, col) in enumerate(zip(names, colors)):
        v = np.array([sh[c][k] for c in order])
        ax.barh(range(len(order)), v, left=left, color=col, height=0.72, label=nm,
                edgecolor="white", linewidth=1)
        left += v
    ax.set_yticks(range(len(order)), [f"{short(lab, c)} ({n[c]})" for c in order], fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("share of the community's events attributed")
    ax.set_title("Where each community's activity comes from", fontsize=10, loc="left")
    ax.legend(ncol=5, frameon=False, fontsize=7.5, loc="upper center", bbox_to_anchor=(0.45, -0.13), labelcolor=INK2)
    base = "baseline follows the record's daily volume" if r.get("rhythm") else "constant baseline"
    fig.suptitle(f"Is attention contagious? A pooled Hawkes model of entry activity ({base})", color=INK, fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(Path(out) / "2-hawkes.png", dpi=200)


if __name__ == "__main__":
    import fire
    fire.Fire(main)
