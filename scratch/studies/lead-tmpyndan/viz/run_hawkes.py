# scratch/studies/lead-tmpyndan/viz/run_hawkes.py: study 2, the contagion channels against a shifted null
"""python3 -I run_hawkes.py DS_PICKLE OUTDIR [--shuffles=5]

The null shifts each entry's activity circularly within its own lifetime:
it keeps each entry's count and spacing (so self-excitation survives) and
breaks its timing relative to the others. The second null deals
each day's events out again among the entries that existed, keeping the
record's daily rhythm exactly. A cross-entry channel is real only if its
weight beats every copy of both.
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np
from loguru import logger

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import DAY, sessions  # noqa: E402
from hawkes import CHANNELS, Data, attribution, fit  # noqa: E402

BETAS = (0.25, 0.5, 1.0, 2.0, 4.0, 8.0)


def daily_rate(created: np.ndarray, events: list[np.ndarray], T: float, floor: float = 0.05) -> np.ndarray:
    """The record's activity (creations and later events) per day, over its mean, floored."""
    t = np.concatenate([created] + events)
    n = np.bincount(np.floor(t).astype(int), minlength=int(np.ceil(T)))[: int(np.ceil(T))].astype(float)
    return np.maximum(n / n.mean(), floor)


def to_data(ds: dict, rhythm: bool = True):
    nodes, act, ev = ds["nodes"], ds["act"], ds["events"]
    smap = sessions(ev["time"].to_numpy())
    t0 = float(min(smap.values()))
    codes = list(nodes.index)
    ix = {c: i for i, c in enumerate(codes)}
    first = act.groupby("code")["t"].min()
    created = np.array([(first.get(c, smap.get(int(nodes.at[c, "t_created"]), nodes.at[c, "t_created"])) - t0) / DAY
                        for c in codes])
    by = act.groupby("code")["t"].apply(lambda s: np.unique(s.to_numpy()))
    events = []
    for i, c in enumerate(codes):
        e = (by.get(c, np.zeros(0)) - t0) / DAY
        events.append(e[e > created[i]])
    q = lambda t: (smap.get(int(t), t) - t0) / DAY  # noqa: E731
    T = (ds["T"] - t0) / DAY
    edges = [(ix[a], ix[b], q(t1), min(q(t2), T) if t2 < ds["T"] else T) for a, b, t1, t2 in ds["edges"]]
    comm = nodes["comm"].to_numpy().astype(int)
    rate = daily_rate(created, events, T) if rhythm else None
    return Data(created=created, events=events, comm=comm, edges=edges, T=T, rate=rate), codes, t0


def shifted(d: Data, rng) -> Data:
    ev = []
    for c, e in zip(d.created, d.events):
        L = d.T - c
        if e.size == 0 or L <= 0:
            ev.append(e)
            continue
        s = np.sort(c + ((e - c + rng.uniform(0, L)) % L))
        ev.append(s[s > c])
    return Data(created=d.created, events=ev, comm=d.comm, edges=d.edges, T=d.T, rate=d.rate)


def relabelled(d: Data, rng, cohort_days: float = 7.0) -> Data:
    """Within each day, deal the day's events out again among the entries of
    the same creation cohort (created in the same `cohort_days`) that existed
    before that day began: the record's daily rhythm and the age profile of
    its activity stay, and which entries were active together is broken."""
    owner = np.concatenate([np.full(e.size, i) for i, e in enumerate(d.events)])
    t = np.concatenate(d.events)
    day = np.floor(t).astype(int)
    new = owner.copy()
    cohort = np.floor(d.created[owner] / cohort_days).astype(int)
    for dd in np.unique(day):
        for co in np.unique(cohort[day == dd]):
            idx = np.flatnonzero((day == dd) & (cohort == co) & (d.created[owner] < dd))
            if idx.size > 1:
                new[idx] = rng.permutation(owner[idx])
    ev = []
    for i in range(len(d.events)):
        e = np.unique(t[new == i])
        ev.append(e[e > d.created[i]])
    return Data(created=d.created, events=ev, comm=d.comm, edges=d.edges, T=d.T, rate=d.rate)


def main(ds: str, out: str, shuffles: int = 5, seed: int = 0, rhythm: bool = True) -> None:
    """With `rhythm` (the default) the baseline follows the record's daily volume."""
    raw = pickle.load(open(ds, "rb"))
    d, codes, t0 = to_data(raw, rhythm)
    tag = "" if rhythm else "-flat"
    logger.info(f"{len(codes)} entries, {sum(e.size for e in d.events)} events after creation, "
                f"{len(d.edges)} edges, {d.n_comm} communities, T={d.T:.1f} days")
    best = fit(d, BETAS)
    parts, per_comm = attribution(best)
    logger.info(f"beta={best['beta']}, alpha={best['alpha']}, ll={best['ll']:.1f}")
    rng = np.random.default_rng(seed)
    nulls = []
    for k in range(shuffles):
        sh = shifted(d, rng)
        b = fit(sh, (best["beta"],))  # at the real fit's decay, so the weights compare
        free = fit(sh, BETAS)
        nulls.append({"beta": b["beta"], "ll": b["ll"], **b["alpha"],
                      "free_beta": free["beta"], **{f"free_{k}": v for k, v in free["alpha"].items()}})
        logger.info(f"null {k}: beta={b['beta']}, alpha={b['alpha']}")
    relab = []
    for k in range(shuffles):
        rl = relabelled(d, rng)
        b = fit(rl, (best["beta"],))
        free = fit(rl, BETAS)
        relab.append({"beta": b["beta"], "ll": b["ll"], **b["alpha"],
                      "free_beta": free["beta"], **{f"free_{k}": v for k, v in free["alpha"].items()}})
        logger.info(f"relabelled {k}: alpha={b['alpha']}, free beta={free['beta']}")
    res = {
        "beta": best["beta"], "profile": best["profile"], "ll": best["ll"],
        "alpha": best["alpha"], "mu": best["mu"].tolist(), "nulls": nulls, "relabelled": relab,
        "share": dict(zip(("baseline",) + CHANNELS, parts.mean(0).tolist())),
        "share_by_comm": {int(c): v.tolist() for c, v in per_comm.items()},
        "n_by_comm": np.bincount(best["C"], minlength=d.n_comm).tolist(),
        "t0": t0, "T": d.T, "rhythm": rhythm,
    }
    Path(out, f"2-hawkes{tag}.json").write_text(json.dumps(res, indent=1, default=float))
    with open(Path(out, f"hawkes-fit{tag}.pkl"), "wb") as f:
        pickle.dump({"d": d, "codes": codes, "best": {k: v for k, v in best.items() if k not in ("X",)},
                     "parts": parts}, f)


if __name__ == "__main__":
    import fire
    fire.Fire(main)
