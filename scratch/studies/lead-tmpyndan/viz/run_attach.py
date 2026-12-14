# scratch/studies/lead-tmpyndan/viz/run_attach.py: study 3, the attachment kernels and their figure
"""python3 -I run_attach.py DS_PICKLE OUTDIR"""
from __future__ import annotations

import pickle
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from attach import kernel, panel, slope  # noqa: E402
from style import INK, INK2, SERIES, setup  # noqa: E402


def main(ds: str, out: str) -> None:
    d = pickle.load(open(ds, "rb"))
    nodes, ev, act = d["nodes"], d["events"], d["act"]
    live = set(nodes.index)
    rel = ev[(ev["kind"] == "relation_add") & ev["target"].isin(live) & ev["code"].isin(live)]
    incoming = pd.DataFrame({"code": rel["target"], "t": rel["time"], "what": "in"})
    acts = act[~act["is_creation"]]
    acts = pd.DataFrame({"code": acts["code"], "t": acts["t"], "what": "act"})
    events = pd.concat([incoming, acts])
    t0, t1 = int(nodes["t_created"].min()), int(d["T"])
    p = panel(nodes["t_created"], events, t0 + 7 * 86400, t1)
    bins = np.unique(np.concatenate([[0, 1, 2, 3, 4], np.round(np.logspace(np.log10(5), 3, 14))])).astype(int)
    setup()
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    lines = []
    for ax, what, label in ((axes[0], "in", "new incoming relations"), (axes[1], "act", "activity sessions")):
        for j, (state, slabel) in enumerate((("k_in", "in-degree"), ("k_act", "past activity"))):
            t = kernel(p[state].to_numpy(), p[f"g_{what}"].to_numpy(), bins)
            b, se = slope(t)
            ax.errorbar(t["k"] + 1, t["rate"], yerr=t["se"], color=SERIES[j], marker="o", ms=5, lw=2,
                        capsize=0, label=f"by {slabel}: slope {b:.2f} ± {se:.2f}")
            lines.append(f"{label} by {slabel}: slope {b:.3f} ± {se:.3f} (log rate on log(k+1)); "
                         f"{int(t['n'].sum())} entry-weeks in {len(t)} bins")
            t.assign(gain=what, state=state).to_csv(Path(out) / f"kernel-{what}-{state}.csv", index=False)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("state at week start + 1")
        ax.set_ylabel(f"{label} per entry-week")
        ax.legend(frameon=False, fontsize=8, labelcolor=INK2)
    fig.suptitle("Preferential attachment: weekly gain against state at the week's start", color=INK, fontsize=11)
    fig.text(0.01, 0.01, f"{len(p)} entry-weeks, {p.week.nunique()} weeks; slope 1 is Price's linear preference",
             color=INK2, fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    fig.savefig(Path(out) / "3-attachment.png", dpi=200)
    (Path(out) / "3-attachment.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    import fire
    fire.Fire(main)
