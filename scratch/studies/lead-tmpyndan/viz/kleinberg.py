# scratch/studies/lead-tmpyndan/viz/kleinberg.py: two-state Kleinberg burst detection for batched counts
"""Kleinberg (2002), the enumerating (batched) model: in bin t an entry has
r_t of the d_t events of the whole record. The base state emits at the
entry's overall share p0 = sum r / sum d, the burst state at s * p0, and a
move up costs gamma * ln(n). Bursts are relative to the day's total, so a
busy day for the whole record is not a burst for each entry it touched.
"""
from __future__ import annotations

import numpy as np
from scipy.special import gammaln


def _cost(r, d, p):
    p = min(max(p, 1e-12), 1 - 1e-12)
    return -(gammaln(d + 1) - gammaln(r + 1) - gammaln(d - r + 1) + r * np.log(p) + (d - r) * np.log(1 - p))


def bursts(r: np.ndarray, d: np.ndarray, s: float = 2.0, gamma: float = 1.0) -> np.ndarray:
    """The burst state (0 or 1) of each bin, by Viterbi."""
    r, d = np.asarray(r, float), np.asarray(d, float)
    n = len(r)
    if n == 0 or r.sum() == 0:
        return np.zeros(n, int)
    p0 = r.sum() / d.sum()
    p = (p0, min(s * p0, 0.9999))
    up = gamma * np.log(n)
    cost = np.array([[_cost(r[t], d[t], p[k]) for k in (0, 1)] for t in range(n)])
    best = np.zeros((n, 2))
    back = np.zeros((n, 2), int)
    best[0] = cost[0] + [0.0, up]
    for t in range(1, n):
        for k in (0, 1):
            stay = best[t - 1, k]
            move = best[t - 1, 1 - k] + (up if k == 1 else 0.0)
            back[t, k] = k if stay <= move else 1 - k
            best[t, k] = min(stay, move) + cost[t, k]
    out = np.zeros(n, int)
    out[-1] = int(np.argmin(best[-1]))
    for t in range(n - 1, 0, -1):
        out[t - 1] = back[t, out[t]]
    return out
