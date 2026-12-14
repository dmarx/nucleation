# scratch/studies/lead-tmpyndan/viz/hawkes.py: a pooled multichannel exponential Hawkes model of entry activity
"""Each entry i, from its creation c_i to the end T, has intensity

    lambda_i(t) = mu[comm(i)] * v(t) + sum_k alpha[k] * X_k(i, t),
    X_k(i, t)  = sum over sources s of channel k with t_s < t of w_s * beta * exp(-beta (t - t_s))

Channels: self (i's own earlier activity, its creation included), nbr
(activity of entries linked to i when the source happened, each weighted
1/degree of i then), comm (activity of the rest of i's community, weighted
1/community size) and glob (activity outside the community, weighted 1/the
number of entries outside it). A commit is one event per entry it touches,
and sources at the same instant as a target do not excite it, so a batch
cannot excite itself.

v(t) is 1, or, given `rate`, the record's activity on t's day relative to
its mean: the daily rhythm in the baseline, so that a busy day for the
whole record is not read as excitation between entries.

Given beta the log-likelihood is concave in (mu, alpha) >= 0; beta is
profiled over a grid.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from numba import njit
from scipy.optimize import minimize

CHANNELS = ("self", "nbr", "comm", "glob")


@njit(cache=True)
def decayed(src_t, src_w, tgt_t, beta):
    """For sorted src_t and sorted tgt_t: sum of w*beta*exp(-beta(t-s)) over s < t."""
    out = np.zeros(tgt_t.shape[0])
    acc, last, j = 0.0, -1e300, 0
    for k in range(tgt_t.shape[0]):
        t = tgt_t[k]
        while j < src_t.shape[0] and src_t[j] < t:
            if last > -1e299:
                acc *= np.exp(-beta * (src_t[j] - last))
            acc += src_w[j]
            last = src_t[j]
            j += 1
        out[k] = beta * acc * np.exp(-beta * (t - last)) if last > -1e299 else 0.0
    return out


def _diff(a, b):
    """a - b for decayed sums of nested source sets, with rounding residue set to zero."""
    out = a - b
    return np.where(out > 1e-9 * np.maximum(np.abs(a), 1.0), out, 0.0)


def tail_mass(src_t, src_w, start, end, beta):
    """sum of w * integral_{max(start, s)}^{end} beta exp(-beta(t-s)) dt over sources s < end."""
    m = src_t < end
    s, w = src_t[m], src_w[m]
    lo = np.maximum(start, s)
    return float(np.sum(w * (np.exp(-beta * (lo - s)) - np.exp(-beta * (end - s)))))


@dataclass
class Data:
    """Activity, in days. `events[i]` are i's activity times after creation,
    distinct and sorted; `edges` are (i, j, t_add, t_remove) with indices."""
    created: np.ndarray
    events: list[np.ndarray]
    comm: np.ndarray
    edges: list[tuple[int, int, float, float]]
    T: float
    rate: np.ndarray | None = None  # per-day multiplier of the baseline (day 0 = time 0); None: constant
    n_comm: int = field(init=False)

    def __post_init__(self):
        self.n_comm = int(self.comm.max()) + 1

    def rate_at(self, t: np.ndarray) -> np.ndarray:
        if self.rate is None:
            return np.ones(np.shape(t))
        return self.rate[np.clip(np.floor(t).astype(int), 0, self.rate.size - 1)]

    def rate_mass(self, start: np.ndarray) -> np.ndarray:
        """integral of the multiplier from each start to T."""
        start = np.asarray(start, float)
        if self.rate is None:
            return self.T - start
        edges = np.arange(self.rate.size + 1, dtype=float)
        cum = np.concatenate(([0.0], np.cumsum(self.rate)))  # mass up to each whole day
        def mass_to(x):
            d = np.clip(np.floor(x).astype(int), 0, self.rate.size - 1)
            return cum[d] + (x - edges[d]) * self.rate[d]
        return mass_to(np.full(start.shape, self.T)) - mass_to(start)


def _sources(d: Data):
    """Per node: self, neighbour (times, weights) arrays; per community and globally: pooled streams."""
    n = len(d.created)
    own = [np.concatenate(([d.created[i]], d.events[i])) for i in range(n)]
    # degree of i over time, from its edge intervals
    inc = [[] for _ in range(n)]
    for a, b, t0, t1 in d.edges:
        inc[a].append((b, t0, t1))
        inc[b].append((a, t0, t1))
    nbr = []
    for i in range(n):
        ts, ws = [], []
        if inc[i]:
            starts = np.array([e[1] for e in inc[i]])
            ends = np.array([e[2] for e in inc[i]])
            for j, t0, t1 in inc[i]:
                s = own[j][(own[j] >= t0) & (own[j] < t1)]
                if s.size:
                    deg = ((starts <= s[:, None]) & (ends > s[:, None])).sum(1)
                    ts.append(s)
                    ws.append(1.0 / np.maximum(deg, 1))
        if ts:
            t = np.concatenate(ts)
            o = np.argsort(t, kind="stable")
            nbr.append((t[o], np.concatenate(ws)[o]))
        else:
            nbr.append((np.zeros(0), np.zeros(0)))
    size = np.bincount(d.comm, minlength=d.n_comm).astype(float)
    pooled = {}
    for c in range(d.n_comm):
        t = np.sort(np.concatenate([own[i] for i in np.flatnonzero(d.comm == c)] or [np.zeros(0)]))
        pooled[c] = t
    allt = np.sort(np.concatenate(own))
    return own, nbr, size, pooled, allt


def _at(src, tgt, beta):
    """decayed(src, 1, tgt) for unsorted tgt."""
    o = np.argsort(tgt, kind="stable")
    out = np.empty(tgt.size)
    out[o] = decayed(src, np.ones(src.size), tgt[o], beta)
    return out


def pooled_tail(src, starts, T, beta):
    """tail_mass(src, 1, start, T) for each start, vectorized: sources from
    `start` on count whole (to T), earlier ones by their decayed remainder."""
    n_before = np.searchsorted(src, starts, side="left")
    s_lt = _at(src, starts, beta) / beta
    return (src.size - n_before) + s_lt - np.exp(-beta * (T - src)).sum()


def design(d: Data, beta: float, cache=None):
    """Feature rows per target event and the compensator of each parameter."""
    own, nbr, size, pooled, allt = cache or _sources(d)
    N = float(len(d.created))
    rows, comms, bases = [], [], []
    comp = np.zeros(d.n_comm + len(CHANNELS))
    for c in range(d.n_comm):
        idx = np.flatnonzero(d.comm == c)
        denom_c, denom_g = max(size[c] - 1, 1.0), max(N - size[c], 1.0)
        comp[c] = d.rate_mass(d.created[idx]).sum()
        tg = [d.events[i] for i in idx]
        x_self = [decayed(own[i], np.ones(own[i].size), t, beta) for i, t in zip(idx, tg)]
        x_nbr = [decayed(nbr[i][0], nbr[i][1], t, beta) for i, t in zip(idx, tg)]
        m_self = np.array([tail_mass(own[i], np.ones(own[i].size), d.created[i], d.T, beta) for i in idx])
        m_nbr = np.array([tail_mass(nbr[i][0], nbr[i][1], d.created[i], d.T, beta) for i in idx])
        q_c = pooled_tail(pooled[c], d.created[idx], d.T, beta)
        q_a = pooled_tail(allt, d.created[idx], d.T, beta)
        m_c, m_g = _diff(q_c, m_self), _diff(q_a, q_c)
        comp[d.n_comm:] += [m_self.sum(), m_nbr.sum(), m_c.sum() / denom_c, m_g.sum() / denom_g]
        if not sum(t.size for t in tg):
            continue
        t_all = np.concatenate(tg)
        xs, xn = np.concatenate(x_self), np.concatenate(x_nbr)
        p_c = _at(pooled[c], t_all, beta)
        x_c = _diff(p_c, xs)  # the community, less the entry itself
        x_g = _diff(_at(allt, t_all, beta), p_c)  # everything, less the community
        rows.append(np.column_stack([xs, xn, x_c / denom_c, x_g / denom_g]))
        comms.append(np.full(t_all.size, c))
        bases.append(d.rate_at(t_all))
    X = np.vstack(rows) if rows else np.zeros((0, 4))
    C = np.concatenate(comms) if comms else np.zeros(0, int)
    R = np.concatenate(bases) if bases else np.zeros(0)
    return X, C, comp, R


def fit_given_beta(X, C, comp, n_comm, R=None):
    """Maximize sum log(mu[C] + X @ alpha) - comp @ theta over theta >= 0."""
    k = n_comm

    def f(th):
        lam = th[:k][C] * R + X @ th[k:]
        lam = np.maximum(lam, 1e-300)
        ll = np.log(lam).sum() - comp @ th
        g = np.zeros_like(th)
        inv = 1.0 / lam
        g[:k] = np.bincount(C, weights=inv * R, minlength=k)
        g[k:] = X.T @ inv
        return -ll, -(g - comp)

    dead = np.concatenate([np.zeros(k, bool), (X.max(0) <= 1e-12) & (comp[k:] <= 1e-12)])
    R = np.ones(len(C)) if R is None else R
    counts = np.bincount(C, minlength=k).astype(float)
    th0 = np.concatenate([np.maximum(counts / np.maximum(comp[:k], 1e-9), 1e-6) * 0.5,
                          np.full(X.shape[1], 0.1)])
    th0[dead] = 0.0
    bounds = [(0.0, 0.0) if z else (1e-9, None) for z in dead]
    r = minimize(f, th0, jac=True, method="L-BFGS-B", bounds=bounds,
                 options={"maxiter": 5000, "ftol": 1e-12, "gtol": 1e-8})
    return r.x, -r.fun


def fit(d: Data, betas=(0.25, 0.5, 1.0, 2.0, 4.0, 8.0)):
    """Profile beta (per day) over the grid; return the best fit and the profile."""
    cache = _sources(d)
    prof = []
    best = None
    for b in betas:
        X, C, comp, R = design(d, b, cache)
        th, ll = fit_given_beta(X, C, comp, d.n_comm, R)
        prof.append((b, ll))
        if best is None or ll > best["ll"]:
            best = {"beta": b, "theta": th, "ll": ll, "X": X, "C": C, "comp": comp, "R": R}
    best["profile"] = prof
    best["mu"] = best["theta"][:d.n_comm]
    best["alpha"] = dict(zip(CHANNELS, best["theta"][d.n_comm:]))
    return best


def attribution(best):
    """Share of events attributed to the baseline and to each channel, per community."""
    X, C, th = best["X"], best["C"], best["theta"]
    k = len(best["mu"])
    parts = np.column_stack([th[:k][C] * best["R"], X * th[k:]])
    parts /= parts.sum(1, keepdims=True)
    out = {}
    for c in range(k):
        m = C == c
        out[c] = parts[m].mean(0) if m.any() else np.full(parts.shape[1], np.nan)
    return parts, out


def intensity_grid(d: Data, best, grid: np.ndarray):
    """lambda_i(t) on a time grid, for every node (rows); zero before creation."""
    b = best["beta"]
    own, nbr, size, pooled, allt = _sources(d)
    N = float(len(d.created))
    a = best["alpha"]
    out = np.zeros((len(d.created), grid.size))
    pooled_vals = {c: decayed(pooled[c], np.ones(pooled[c].size), grid, b) for c in pooled}
    all_vals = decayed(allt, np.ones(allt.size), grid, b)
    for i in range(len(d.created)):
        c = d.comm[i]
        xs = decayed(own[i], np.ones(own[i].size), grid, b)
        xn = decayed(nbr[i][0], nbr[i][1], grid, b)
        xc = _diff(pooled_vals[c], xs)
        xg = _diff(all_vals, pooled_vals[c])
        lam = (best["mu"][c] * d.rate_at(grid) + a["self"] * xs + a["nbr"] * xn
               + a["comm"] * xc / max(size[c] - 1, 1) + a["glob"] * xg / max(N - size[c], 1))
        out[i] = np.where(grid >= d.created[i], lam, 0.0)
    return out
