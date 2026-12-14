# scratch/studies/lead-tmpyndan/viz/attach.py: preferential attachment of notes and citations
"""Does attention go to what already has it? For each week and each live
entry: its state at the week's start (in-degree, activity so far) and what
it gained in the week (new incoming relations, activity occasions). The
attachment kernel A(k) is gains per entry-week at state k; Price's model
predicts A(k) ~ (k + k0), so a log-log slope near 1 is linear preference
and below 1 sublinear (Jeong, Neda and Barabasi's method, 2003).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

WEEK = 7 * 86400


def kernel(state: np.ndarray, gain: np.ndarray, bins: np.ndarray) -> pd.DataFrame:
    """Mean gain per entry-week in each state bin [lo, hi)."""
    rows = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (state >= lo) & (state < hi)
        if m.sum() >= 20:
            rows.append({"lo": lo, "hi": hi, "k": state[m].mean(), "n": int(m.sum()),
                         "rate": gain[m].mean(), "se": gain[m].std(ddof=1) / np.sqrt(m.sum())})
    return pd.DataFrame(rows)


def slope(table: pd.DataFrame, offset: float = 1.0) -> tuple[float, float]:
    """Weighted least-squares slope of log rate on log (k + offset), and its standard error."""
    t = table[table["rate"] > 0]
    x, y, w = np.log(t["k"] + offset), np.log(t["rate"]), t["n"]
    X = np.column_stack([np.ones(len(x)), x])
    W = np.diag(w)
    beta = np.linalg.solve(X.T @ W @ X, X.T @ W @ y)
    resid = y - X @ beta
    s2 = (w * resid**2).sum() / max(len(x) - 2, 1)
    cov = s2 * np.linalg.inv(X.T @ W @ X)
    return float(beta[1]), float(np.sqrt(cov[1, 1]))


def panel(created: pd.Series, events: pd.DataFrame, t0: int, t1: int) -> pd.DataFrame:
    """Entry-weeks: state at each week start and gain within it.

    `events` has columns code, t, and the event's `what` ("in" for a new
    incoming relation, "act" for an activity occasion).
    """
    weeks = np.arange(t0, t1 - WEEK + 1, WEEK)
    codes = created.index.to_numpy()
    out = []
    for w in weeks:
        alive = codes[created.to_numpy() < w]
        before = events[events["t"] < w]
        during = events[(events["t"] >= w) & (events["t"] < w + WEEK)]
        df = pd.DataFrame(index=alive)
        for what in ("in", "act"):
            df[f"k_{what}"] = before[before["what"] == what].groupby("code").size().reindex(alive, fill_value=0)
            df[f"g_{what}"] = during[during["what"] == what].groupby("code").size().reindex(alive, fill_value=0)
        df["week"] = w
        out.append(df)
    return pd.concat(out)
