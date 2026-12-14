# scratch/studies/lead-tmpyndan/viz/figs.py: studies 4-6, streamgraph, episode raster and alluvial
"""python3 -I figs.py DS_PICKLE OUTDIR

4. Activity per community per day, as a streamgraph, with the largest
   sessions annotated.
5. The 200 most active entries, grouped by community: a tick per active
   day, and Kleinberg bursts (relative to the day's total) behind them.
6. Communities re-detected on the graph as it stood at four dates, and
   the flows of entries between them; colours follow the tip's community.
"""
from __future__ import annotations

import pickle
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import PathPatch  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import DAY, community_labels, leiden, sessions, short  # noqa: E402
from kleinberg import bursts  # noqa: E402
from style import INK, INK2, OTHER, SERIES, setup  # noqa: E402


def colours(lab: pd.DataFrame) -> dict[int, str]:
    """The eight most active communities (not the periphery) take the series slots, in order."""
    top = [c for c in lab.sort_values("activity", ascending=False).index if lab.at[c, "line"] != "periphery"][:8]
    return {c: (SERIES[top.index(c)] if c in top else OTHER) for c in lab.index}


def streamgraph(ds, lab, col, out: Path) -> list[str]:
    act, ev = ds["act"], ds["events"]
    a = act[~act["is_creation"]].merge(ds["nodes"]["comm"], left_on="code", right_index=True)
    t0 = a["t"].min()
    a["day"] = ((a["t"] - t0) // DAY).astype(int)
    named = [c for c in col if col[c] != OTHER]
    a["g"] = np.where(a["comm"].isin(named), a["comm"], -1)
    tab = a.pivot_table(index="day", columns="g", values="code", aggfunc="size", fill_value=0)
    tab = tab.reindex(range(tab.index.max() + 1), fill_value=0).rolling(3, center=True, min_periods=1).mean()
    order = named + [-1]
    fig, ax = plt.subplots(figsize=(12, 5))
    days = pd.to_datetime(t0 + tab.index * DAY, unit="s")
    ax.stackplot(days, [tab.get(g, 0) for g in order], baseline="wiggle",
                 colors=[col[g] if g != -1 else OTHER for g in order],
                 labels=[short(lab, g) if g != -1 else "all other communities" for g in order],
                 edgecolor="white", linewidth=0.6)
    # the largest sessions by entries touched, and their commonest commit subject
    s = ev[ev["substantive"]].copy()
    s["sess"] = s["time"].map(sessions(ev["time"].to_numpy()))
    size = s.groupby("sess")["code"].nunique().sort_values(ascending=False)
    notes = []
    for j, (t, n) in enumerate(sorted(size.head(5).items())):
        subj = Counter(s[s["sess"] == t]["subject"]).most_common(1)[0][0]
        notes.append(f"{pd.to_datetime(t, unit='s'):%Y-%m-%d %H:%M} — {n} entries — {subj[:90]}")
        ax.axvline(pd.to_datetime(t, unit="s"), color=INK2, lw=0.8, ls=":")
        ax.text(pd.to_datetime(t, unit="s"), ax.get_ylim()[1] * (0.92 - 0.08 * (j % 2)), f"{n}", color=INK2, fontsize=7, ha="center",
                bbox=dict(fc="white", ec="none", pad=1))
    ax.set_yticks([])
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.legend(loc="upper left", fontsize=7, frameon=False, ncol=3, labelcolor=INK2)
    ax.set_title("Activity sessions per day by community (3-day mean); dotted: the five largest sessions, "
                 "entries touched", fontsize=10, loc="left", color=INK)
    fig.tight_layout()
    fig.savefig(out / "4-streamgraph.png", dpi=200)
    return notes


def raster(ds, lab, col, out: Path, top: int = 200) -> list[str]:
    act, nodes = ds["act"], ds["nodes"]
    a = act[~act["is_creation"]].copy()
    t0 = act["t"].min()
    a["day"] = ((a["t"] - t0) // DAY).astype(int)
    ndays = int(a["day"].max()) + 1
    total = np.bincount(a["day"], minlength=ndays)
    hot = a.groupby("code").size().sort_values(ascending=False).head(top).index
    info = nodes.loc[hot, ["comm"]].assign(first=a[a["code"].isin(hot)].groupby("code")["day"].min())
    info["rank"] = info["comm"].map(lab["activity"].rank(ascending=False))
    info.loc[info["comm"].map(col) == OTHER, "rank"] = 1e9  # the uncoloured ones together, last
    info = info.sort_values(["rank", "first"])
    fig, ax = plt.subplots(figsize=(12, 10))
    lines, nb = [], 0
    for y, code in enumerate(info.index):
        r = np.bincount(a[a["code"] == code]["day"], minlength=ndays)
        st = bursts(r, total, s=3.0, gamma=1.0)
        c = col[info.at[code, "comm"]]
        for d0 in np.flatnonzero(np.diff(np.concatenate(([0], st, [0]))) == 1):
            d1 = d0 + np.argmax(st[d0:] == 0) if (st[d0:] == 0).any() else ndays
            ax.add_patch(plt.Rectangle((d0, y - 0.45), d1 - d0, 0.9, color=c, alpha=0.25, lw=0))
            nb += 1
        days = np.flatnonzero(r)
        ax.scatter(days + 0.5, np.full(days.size, y), s=4 + 3 * r[days], color=c, lw=0)
    prev = None
    for y, code in enumerate(info.index):
        cm = info.at[code, "comm"]
        grey = col[cm] == OTHER
        key = "other" if grey else cm
        if key != prev:
            ax.axhline(y - 0.5, color="#e6e6e6", lw=0.6)
            ax.text(ndays + 0.5, y, "other communities" if grey else short(lab, cm),
                    fontsize=6.5, color=INK2, va="top")
            prev = key
    ax.set_ylim(len(info) - 0.5, -0.5)
    ax.set_xlim(0, ndays + 14)
    ax.set_yticks([])
    ax.grid(False)
    ticks = np.arange(0, ndays, 7)
    ax.set_xticks(ticks, [f"{pd.to_datetime(t0 + d * DAY, unit='s'):%m-%d}" for d in ticks])
    ax.set_title(f"The {top} most active entries by community: dots are active days (size: sessions), "
                 "bands are Kleinberg bursts relative to the day's total", fontsize=10, loc="left", color=INK)
    fig.tight_layout()
    fig.savefig(out / "5-raster.png", dpi=200)
    lines.append(f"{nb} bursts among the {top} most active entries")
    return lines


def snapshot_communities(ds, t: float) -> dict[str, int]:
    nodes = ds["nodes"]
    alive = sorted(nodes.index[nodes["t_created"] <= t])
    al = set(alive)
    w = [(a, b, 1.0) for a, b, t0, t1 in ds["edges"] if t0 <= t < t1 and a in al and b in al]
    con = ds["conoting"]
    w += [(r.a, r.b, r.w) for r in con[con["t"] <= t].itertuples() if r.a in al and r.b in al]
    return leiden(alive, w, min_size=60)


def _band(ax, x0, y0a, y0b, x1, y1a, y1b, color):
    xm = (x0 + x1) / 2
    verts = [(x0, y0a), (xm, y0a), (xm, y1a), (x1, y1a), (x1, y1b), (xm, y1b), (xm, y0b), (x0, y0b), (x0, y0a)]
    codes = [MPath.MOVETO] + [MPath.CURVE4] * 3 + [MPath.LINETO] + [MPath.CURVE4] * 3 + [MPath.CLOSEPOLY]
    ax.add_patch(PathPatch(MPath(verts, codes), fc=color, ec="none", alpha=0.45))


def alluvial(ds, lab, col, out: Path, fracs=(0.4, 0.6, 0.8, 1.0)) -> list[str]:
    nodes = ds["nodes"]
    t0, T = nodes["t_created"].min(), ds["T"]
    times = [min(t0 + f * (T - t0), T - 1) for f in fracs]  # open edges end at T
    snaps = [snapshot_communities(ds, t) for t in times]
    tipc = nodes["comm"].to_dict()
    lines = []
    # each snapshot community is coloured by the tip community most of its entries end in
    fig, ax = plt.subplots(figsize=(12, 6.5))
    gap, pos = 0.004, []
    for k, s in enumerate(snaps):
        groups = pd.Series(s).groupby(pd.Series(s)).apply(lambda g: list(g.index))
        order = sorted(groups.index, key=lambda g: (g == max(groups.index), -len(groups[g])))
        y, p = 0.0, {}
        total = len(s)
        for g in order:
            h = len(groups[g]) / total
            dom = Counter(tipc[e] for e in groups[g]).most_common(1)[0][0]
            c = OTHER if g == max(groups.index) else col[dom]
            ax.add_patch(plt.Rectangle((k - 0.04, y), 0.08, h - gap, color=c, lw=0))
            p[g] = [y, h, 0.0, 0.0, groups[g]]
            y += h
        pos.append(p)
        lines.append(f"{pd.to_datetime(times[k], unit='s'):%Y-%m-%d}: {total} entries, "
                     f"{len(groups) - 1} communities of 60 or more")
    for k in range(len(snaps) - 1):
        a, b = snaps[k], snaps[k + 1]
        flow = Counter((a[e], b[e]) for e in a if e in b)
        tot_a, tot_b = len(a), len(b)
        for (ga, gb), n in sorted(flow.items(), key=lambda x: (x[0][0], x[0][1])):
            pa, pb = pos[k][ga], pos[k + 1][gb]
            ha, hb = n / tot_a, n / tot_b
            dom = Counter(tipc[e] for e in pa[4] if b.get(e) == gb).most_common(1)[0][0]
            c = OTHER if ga == max(pos[k]) or gb == max(pos[k + 1]) else col[dom]
            _band(ax, k + 0.04, pa[0] + pa[2], pa[0] + pa[2] + ha, k + 1 - 0.04,
                  pb[0] + pb[3], pb[0] + pb[3] + hb, c)
            pa[2] += ha
            pb[3] += hb
    # bridging: entries that changed community (by tip label of their group) most often
    moves = Counter()
    for k in range(len(snaps) - 1):
        for e in snaps[k]:
            if e in snaps[k + 1]:
                da = Counter(tipc[x] for x in pos[k][snaps[k][e]][4]).most_common(1)[0][0]
                db = Counter(tipc[x] for x in pos[k + 1][snaps[k + 1][e]][4]).most_common(1)[0][0]
                moves[e] += da != db
    lines.append("entries most often moved between communities: "
                 + ", ".join(f"{e} ({n})" for e, n in moves.most_common(12)))
    ax.set_xticks(range(len(snaps)), [f"{pd.to_datetime(t, unit='s'):%Y-%m-%d}" for t in times])
    ax.set_xlim(-0.3, len(snaps) - 0.7)
    ax.set_ylim(1.01, -0.01)
    ax.set_yticks([])
    ax.grid(False)
    for s_ in ("left", "bottom"):
        ax.spines[s_].set_visible(False)
    handles = [plt.Rectangle((0, 0), 1, 1, color=col[c]) for c in col if col[c] != OTHER]
    ax.legend(handles, [short(lab, c) for c in col if col[c] != OTHER], fontsize=7, frameon=False,
              loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=4, labelcolor=INK2)
    ax.set_title("Communities re-detected on the graph as it stood at four dates (height: share of entries); "
                 "colour: the tip community most of them end in; grey: pooled small ones",
                 fontsize=10, loc="left", color=INK)
    fig.tight_layout()
    fig.savefig(out / "6-alluvial.png", dpi=200)
    return lines


def main(ds: str, out: str) -> None:
    d = pickle.load(open(ds, "rb"))
    out = Path(out)
    lab = community_labels(d["nodes"], d["act"])
    col = colours(lab)
    setup()
    text = ["# Studies 4-6", "", "## Largest sessions", *streamgraph(d, lab, col, out), "",
            "## Raster", *raster(d, lab, col, out), "", "## Alluvial", *alluvial(d, lab, col, out), ""]
    (out / "4-6.txt").write_text("\n".join(text))
    lab.to_csv(out / "communities.csv")
    print("\n".join(text))


if __name__ == "__main__":
    import fire
    fire.Fire(main)
