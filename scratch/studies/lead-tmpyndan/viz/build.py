# scratch/studies/lead-tmpyndan/viz/build.py: assemble and cache the shared dataset
"""python3 -I build.py RH_DIR ATTRIB_CSV RECORD OUT_PICKLE"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from loguru import logger

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import activity, conoting, edge_intervals, leiden, load_events  # noqa: E402
from graph import build as tip_graph  # noqa: E402


def main(rh: str, attrib: str, record: str, out: str, resolution: float = 1.0) -> None:
    rh = Path(rh)
    nodes, tip_edges = tip_graph(Path(record))
    nodes = pd.DataFrame(nodes).set_index("id")
    live = set(nodes.index)
    alias = json.loads((rh / "alias.json").read_text())
    ev = load_events(rh / "events.csv.gz")
    T = int(ev["time"].max()) + 1
    first = ev.groupby("code")["time"].min()
    nodes["t_created"] = first.reindex(nodes.index)
    nodes = nodes[nodes["t_created"].notna()]
    live = set(nodes.index)
    act = activity(ev, live)
    act = act.merge(nodes["t_created"], left_on="code", right_index=True)
    act["is_creation"] = act["t"] <= act["t_created"]
    edges = edge_intervals(ev, live, T)
    con = conoting(Path(attrib), live, alias)
    wedges = [(a, b, 1.0) for a, b, _ in tip_edges if a in live and b in live]
    wedges += [(r.a, r.b, r.w) for r in con.itertuples()]
    comm = leiden(sorted(live), wedges, resolution=resolution)
    nodes["comm"] = pd.Series(comm)
    logger.info(f"{len(nodes)} nodes, {len(act)} activity rows ({(~act.is_creation).sum()} after creation), "
                f"{len(edges)} timed edges, {len(con)} co-noting pairs, {nodes.comm.nunique()} communities")
    logger.info("community sizes: " + str(nodes.comm.value_counts().sort_index().tolist()))
    with open(out, "wb") as f:
        pickle.dump({"nodes": nodes, "act": act, "edges": edges, "conoting": con,
                     "tip_edges": tip_edges, "T": T, "events": ev}, f)


if __name__ == "__main__":
    import fire
    fire.Fire(main)
