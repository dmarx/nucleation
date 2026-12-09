"""Second run (2026-12-09): the pieces LEAD-077's remainder and LEAD-350 add
to model.py.

- Game-theoretic governance procedures on duel records: Nash averaging
  (maximum-entropy Nash equilibrium of the antisymmetric meta-game) and
  alpha-Rank (single-population Moran chain).
- Weighted governance and router updates (per-entry weights), for
  inverse-propensity correction and for meta-evaluated trust in an evaluator.
- A roster of members over operators (clones for the duplication arm) and a
  Goodhart member for the incomplete-evaluation regime.
- Rank agreement between two evaluators (meta-evaluation).
"""
import numpy as np
from scipy.optimize import linprog, minimize

from model import Governance, Router, energy_features, softmax_neg  # noqa: F401


# ---------------------------------------------------------------- proposals

def denoise_rows(op, Y, s):
    """Wiener shrinkage with a per-row noise level s (scalar or (n,))."""
    V, lam = op
    s2 = np.broadcast_to(np.asarray(s, float) ** 2, (len(Y),))[:, None]
    return ((Y @ V) * (lam[None] / (lam[None] + s2))) @ V.T


def roster_proposals(ops, roster, Y, s, aud_mask=None):
    """Proposals of each roster member, (n, M, p).

    roster[m] >= 0: the member uses operator roster[m] (clones share one).
    roster[m] == -1: the Goodhart member: per item, the proposal of the type
    specialist whose subspace captures most of the patch, kept on the
    audited coordinates only and set to zero elsewhere."""
    P = np.stack([denoise_rows(op, Y, s) for op in ops], 1)
    out = []
    for m in roster:
        if m >= 0:
            out.append(P[:, m])
        else:
            idx = np.argmax(energy_features(ops, Y), 1)
            out.append(P[np.arange(len(Y)), idx] * aud_mask[None])
    return np.stack(out, 1)


# ---------------------------------------------------------------- weighted updates

class Gov2(Governance):
    """Governance with per-entry weights and a grant reset."""

    def update_w(self, regions, S, W):
        R, K = self.c.shape
        for r in range(R):
            sel = regions == r
            for k in range(K):
                v, w = S[sel, k], W[sel, k]
                ok = ~np.isnan(v) & (w > 0)
                if not ok.any():
                    continue
                m = float(np.sum(v[ok] * w[ok]) / np.sum(w[ok]))
                self.c[r, k] = m if np.isnan(self.c[r, k]) else (1 - self.alpha) * self.c[r, k] + self.alpha * m
        self._regrant()

    def _regrant(self):
        R, K = self.c.shape
        c = self.c.copy()
        for r in range(R):
            if np.all(np.isnan(c[r])):
                continue
            c[r][np.isnan(c[r])] = np.nanmean(c[r])
            self.g[r] = (1 - self.eta) * self.g[r] + self.eta * softmax_neg(c[r], self.tau)

    def reset_grants(self):
        self.g[:] = 1.0 / self.g.shape[1]


class Router2(Router):
    """Router with per-entry weights (weighted, forgetting ridge)."""

    def update_w(self, F, S, W):
        for k in range(self.K):
            m = ~np.isnan(S[:, k]) & (W[:, k] > 0)
            self.A[k] = self.forget * self.A[k] + (1 - self.forget) * self.ridge * np.eye(self.d)
            self.b[k] = self.forget * self.b[k]
            if m.any():
                Fw = F[m] * W[m, k][:, None]
                self.A[k] += Fw.T @ F[m]
                self.b[k] += Fw.T @ S[m, k]
            self.w[k] = np.linalg.solve(self.A[k], self.b[k])
        self.fitted = True


# ---------------------------------------------------------------- game-theoretic procedures

def win_prob(W):
    """Laplace-smoothed probability that i beats j from win counts W[i, j]."""
    return (W + 0.5) / (W + W.T + 1.0)


def nash_maxent(A, eps=1e-6):
    """Maximum-entropy Nash equilibrium of the symmetric zero-sum game with
    antisymmetric payoff A (row's payoff A[i, j]). The equilibria are the p
    in the simplex with A p <= 0; among them the one of largest entropy
    (Balduzzi et al.'s Nash averaging)."""
    n = len(A)
    # a first equilibrium by LP: minimize v s.t. A p <= v, sum p = 1
    res = linprog(np.r_[np.zeros(n), 1.0], A_ub=np.c_[A, -np.ones(n)], b_ub=np.zeros(n),
                  A_eq=np.r_[np.ones(n), 0.0][None], b_eq=[1.0],
                  bounds=[(0, None)] * n + [(None, None)], method='highs')
    p0 = res.x[:n] if res.success else np.full(n, 1.0 / n)
    v = max(res.x[n], 0.0) if res.success else 0.0
    p0 = np.clip(p0, 1e-9, None); p0 /= p0.sum()
    negent = lambda p: float(np.sum(p * np.log(np.clip(p, 1e-12, None))))
    grad = lambda p: np.log(np.clip(p, 1e-12, None)) + 1
    cons = [{'type': 'eq', 'fun': lambda p: p.sum() - 1, 'jac': lambda p: np.ones(n)},
            {'type': 'ineq', 'fun': lambda p: v + eps - A @ p, 'jac': lambda p: -A}]
    best = p0
    for start in (np.full(n, 1.0 / n), p0):
        r = minimize(negent, start, jac=grad, constraints=cons, bounds=[(0, 1)] * n, method='SLSQP',
                     options={'maxiter': 200, 'ftol': 1e-10})
        if r.success and np.all(A @ r.x <= v + 1e-4) and negent(r.x) < negent(best):
            best = r.x
    best = np.clip(best, 0, None)
    return best / best.sum()


def alpharank(M, alpha=5.0, m=50):
    """Single-population alpha-Rank stationary distribution. M[i, j] is the
    payoff of strategy i against j (here a win probability). A mutant j
    invades a monomorphic population of i with Moran fixation probability at
    selection intensity alpha and population size m."""
    n = len(M)
    C = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            d = M[j, i] - M[i, i]
            if abs(d) < 1e-12:
                rho = 1.0 / m
            else:
                x = -alpha * d
                # (1 - e^x) / (1 - e^{m x}), computed stably
                if m * x > 50:  # a worse mutant: e^{mx} would overflow
                    rho = np.exp(np.log(np.expm1(x)) - m * x)
                else:
                    rho = np.expm1(x) / np.expm1(m * x)
            C[i, j] = rho / (n - 1)
        C[i, i] = 1 - C[i].sum()
    w, V = np.linalg.eig(C.T)
    pi = np.real(V[:, np.argmin(np.abs(w - 1))])
    pi = np.abs(pi)
    return pi / pi.sum()


class GovGame:
    """Governance whose procedure is a game-theoretic rating of duel records:
    per region, exponentially forgetting win counts; grants move with inertia
    toward the Nash-averaging mixture or the alpha-Rank distribution."""

    def __init__(self, R, M, proc, eta=0.3, forget=0.7, alpha=5.0, m=50):
        self.W = np.zeros((R, M, M))
        self.g = np.full((R, M), 1.0 / M)
        self.proc, self.eta, self.forget, self.alpha, self.m = proc, eta, forget, alpha, m

    def update_duels(self, duels):
        """duels: list of (region, winner, loser, tie)."""
        self.W *= self.forget
        for r, a, b, tie in duels:
            if tie:
                self.W[r, a, b] += 0.5; self.W[r, b, a] += 0.5
            else:
                self.W[r, a, b] += 1
        for r in range(self.W.shape[0]):
            if self.W[r].sum() == 0:
                continue
            P = win_prob(self.W[r])
            target = nash_maxent(P - P.T) if self.proc == 'nash' else alpharank(P, self.alpha, self.m)
            self.g[r] = (1 - self.eta) * self.g[r] + self.eta * target


# ---------------------------------------------------------------- meta-evaluation

def spearman(x, y):
    """Spearman rank correlation of two score vectors; NaN when undefined."""
    ok = ~np.isnan(x) & ~np.isnan(y)
    if ok.sum() < 3:
        return np.nan
    rx = np.argsort(np.argsort(x[ok])).astype(float)
    ry = np.argsort(np.argsort(y[ok])).astype(float)
    if rx.std() == 0 or ry.std() == 0:
        return np.nan
    return float(np.corrcoef(rx, ry)[0, 1])


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))
