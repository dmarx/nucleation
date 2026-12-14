# scratch/studies/lead-tmpyndan/viz/data.py: the shared data layer for the activity studies
"""From the record_history event table, the tip graph and the note attribution:

- activity: one row per (entry, session), where a session is a run of
  commits with gaps under `gap` seconds, timed at its first commit. The
  history walk includes branch commits, most of which name no pull request,
  so a session stands in for the batch: everything in it is simultaneous. Mechanical, bot and sweep events are dropped (record_history's
  `substantive`).
- edges: relations with the time they were added and removed, from the
  relation events, for entries that exist.
- co-noting: entries noted on the same occasion (pull request and note
  heading, from git_attribution), weighted 1/(n-1) per occasion.
- communities: Leiden on relations plus co-noting, small ones pooled.
"""
from __future__ import annotations

import gzip
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scratch" / "tools"))
from record_history.profile import sweep_commits  # noqa: E402

DAY = 86400.0
PR = re.compile(r"\(#(\d+)\)\s*$")


def load_events(path: Path) -> pd.DataFrame:
    with gzip.open(path, "rt", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["time"], r["breadth"] = int(r["time"]), int(r.get("breadth") or 1)
        r["bot"] = r["bot"] == "True"
    sweeps = sweep_commits(rows, 250, 0.1)
    df = pd.DataFrame(rows)
    df["sweep"] = df["commit"].isin(sweeps)
    df["substantive"] = (df["kind"] != "mechanical") & ~df["bot"] & ~df["sweep"]
    df["pr"] = df["subject"].str.extract(PR, expand=False)
    return df


def sessions(times: np.ndarray, gap: float = 1800) -> dict[int, int]:
    """Map each commit time to the start of its session (runs with gaps under `gap`)."""
    ts = np.unique(times)
    start = ts.copy()
    for i in range(1, len(ts)):
        start[i] = start[i - 1] if ts[i] - ts[i - 1] < gap else ts[i]
    return dict(zip(ts.tolist(), start.tolist()))


def activity(ev: pd.DataFrame, live: set[str], gap: float = 1800) -> pd.DataFrame:
    """(code, t, kinds, n): one row per entry per session, live entries only."""
    s = ev[ev["substantive"] & ev["code"].isin(live)].copy()
    s["t"] = s["time"].map(sessions(ev["time"].to_numpy(), gap))
    g = s.groupby(["code", "t"]).agg(kinds=("kind", lambda k: ";".join(sorted(set(k)))), n=("kind", "size"))
    return g.reset_index().sort_values("t")


def edge_intervals(ev: pd.DataFrame, live: set[str], end: float) -> list[tuple[str, str, float, float]]:
    """(a, b, t_add, t_remove) per stored relation between live entries, undirected."""
    r = ev[ev["kind"].isin(["relation_add", "relation_remove"]) & ev["code"].isin(live) & ev["target"].isin(live)]
    open_, out = {}, []
    for row in r.sort_values("time").itertuples():
        key = (min(row.code, row.target), max(row.code, row.target), row.field, row.code)
        if row.kind == "relation_add":
            open_.setdefault(key, row.time)
        elif key in open_:
            out.append((key[0], key[1], open_.pop(key), row.time))
    out += [(k[0], k[1], t0, end) for k, t0 in open_.items()]
    # one interval per pair: the union of its relations' spans, as first add to last remove
    span: dict[tuple[str, str], list[float]] = {}
    for a, b, t0, t1 in out:
        if a == b:
            continue
        s = span.setdefault((a, b), [t0, t1])
        s[0], s[1] = min(s[0], t0), max(s[1], t1)
    return [(a, b, s[0], s[1]) for (a, b), s in span.items()]


def conoting(attrib: Path, live: set[str], alias: dict[str, str]) -> pd.DataFrame:
    """(a, b, w, t): entries noted on one occasion, weight 1/(n-1)."""
    at = pd.read_csv(attrib)
    at["entry"] = at["entry"].map(lambda c: alias.get(c, c))
    at = at[at["entry"].isin(live)]
    at["occ"] = at["pr"].fillna(at["sha"].str[:12]).astype(str) + "|" + at["heading"].fillna("").str.strip()
    at["t"] = pd.to_datetime(at["commit_date"], utc=True).astype("int64") // 10**9
    rows = []
    for _, g in at.groupby("occ"):
        es = sorted(set(g["entry"]))
        if len(es) < 2:
            continue
        w, t = 1.0 / (len(es) - 1), int(g["t"].min())
        rows += [(a, b, w, t) for i, a in enumerate(es) for b in es[i + 1:]]
    df = pd.DataFrame(rows, columns=["a", "b", "w", "t"])
    return df.groupby(["a", "b"], as_index=False).agg(w=("w", "sum"), t=("t", "min"))


def leiden(nodes: list[str], wedges: list[tuple[str, str, float]], resolution: float = 1.0,
           min_size: int = 40, seed: int = 0) -> dict[str, int]:
    """Leiden (modularity, RB) communities; those under min_size pooled as the last label."""
    import igraph as ig
    import leidenalg

    idx = {n: i for i, n in enumerate(nodes)}
    g = ig.Graph(n=len(nodes), edges=[(idx[a], idx[b]) for a, b, _ in wedges], directed=False)
    g.es["weight"] = [w for _, _, w in wedges]
    g = g.simplify(combine_edges="sum")
    part = leidenalg.find_partition(g, leidenalg.RBConfigurationVertexPartition,
                                    weights="weight", resolution_parameter=resolution, seed=seed)
    memb = np.array(part.membership)
    sizes = np.bincount(memb)
    big = [c for c in np.argsort(-sizes) if sizes[c] >= min_size]
    remap = {c: i for i, c in enumerate(big)}
    other = len(big)
    return {n: remap.get(memb[i], other) for n, i in idx.items()}


def community_names(comm: dict[str, int], lines: dict[str, str], k: int = 2) -> dict[int, str]:
    """Name each community by its most common declared lines."""
    by = defaultdict(lambda: defaultdict(int))
    for n, c in comm.items():
        for ln in (lines.get(n) or "").split(";"):
            if ln:
                by[c][ln] += 1
    out = {}
    for c in set(comm.values()):
        top = sorted(by[c].items(), key=lambda x: -x[1])[:k]
        out[c] = " / ".join(t for t, _ in top) or "(no line)"
    return out


def community_labels(nodes: pd.DataFrame, act: pd.DataFrame) -> pd.DataFrame:
    """Per community: size, activity, its top declared line, and its most active entry.
    The last label (pooled small communities and isolates) is the periphery."""
    a = act[~act["is_creation"]].groupby("code").size()
    names = community_names(nodes["comm"].to_dict(), nodes["line"].fillna("").to_dict(), k=1)
    rows, last = [], int(nodes["comm"].max())
    for c, m in nodes.groupby("comm"):
        aa = a.reindex(m.index).fillna(0)
        top = aa.idxmax()
        rows.append({"comm": c, "size": len(m), "activity": int(aa.sum()),
                     "line": "periphery" if c == last else names[c].split(" / ")[0],
                     "hub": top, "hub_title": m.at[top, "title"]})
    t = pd.DataFrame(rows).set_index("comm")
    t["label"] = [("periphery" if c == last else f"{r.line} · {r.hub}") for c, r in t.iterrows()]
    return t


def short(lab: pd.DataFrame, c: int, width: int = 22) -> str:
    """A community's label with its line cut to `width`, its hub's code kept whole."""
    r = lab.loc[c]
    if r["line"] == "periphery":
        return "periphery"
    ln = r["line"] if len(r["line"]) <= width else r["line"][:width - 1] + "…"
    return f"{ln} · {r['hub']}"
