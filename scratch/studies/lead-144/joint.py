"""LEAD-144, run of 2026-12-09: the joint state-space arm (J).

The features of CASE-165's finite beta-Bernoulli model enter as persistent
latent drivers beside the communication graph, and everything is fitted at
once, not in two stages as FR was:

    x_{t+1} = A x_t + Lam s_t + e_t,   e_t ~ N(0, diag psi)
    s_t     = Phi s_{t-1} + eta_t,     eta_t ~ N(0, I_K)

A is restricted to the communication graph plus self; Lam = B o W with
B_ek ~ Bern(pi_k), pi_k ~ Beta(alpha/K, 1), W_ek ~ N(0, sw2); Phi = diag(phi)
with phi_k ~ Uniform(0, 0.99) (persistent drivers). The model is well
specified in all three worlds of study.py: the coupled world is A on the
graph with no features, the driver world is a diagonal A with one feature per
group (s = d), the mixed world is both.

Gibbs sweep: (1) s by forward filtering, backward sampling; (2) for each
member, the allocation B_e. by collapsed single-site moves (W integrated
out, A held), then (A_e., W_e.) jointly from their Gaussian conditional;
(3) pi, phi from their conditionals (psi is drawn in step 2). Three chains
are run, each from a two-stage start (see fit_joint). Two point summaries
are scored: J, the sample of highest marginal likelihood (Kalman, s
integrated out) in any chain's second half, as F's sampler keeps its best
sample; and J-avg, the posterior mean of each prediction over that chain's
thinned second-half samples.

Intervention semantics are the model's own: the drivers evolve on their own,
so a pulse to a member moves others only through A, and a cut zeroes A within
the group and leaves Lam, Phi as they are.
"""
import numpy as np
from scipy.linalg import solve_discrete_lyapunov
from scipy.stats import truncnorm

K, ALPHA = 16, 3.0
PHI_MAX = 0.99


def kalman(Y, Lam, psi, phi, rng=None):
    """Y (T x N) = Lam s_t + e, s_t = Phi s_{t-1} + eta, s_0 ~ stationary.
    Returns (log-likelihood, sample of S (T x K) or None, filtered means).
    With rng, draws S by backward sampling."""
    T_, N_ = Y.shape
    k = Lam.shape[1]
    if k == 0:
        ll = -0.5 * (T_ * np.log(2 * np.pi * psi).sum() + (Y * Y / psi).sum())
        return ll, np.zeros((T_, 0)), np.zeros((T_, 0))
    Phi = phi
    J = (Lam.T / psi) @ Lam                      # K x K obs precision
    H = (Y / psi) @ Lam                          # T x K obs information
    P0 = np.diag(1.0 / (1.0 - phi ** 2))         # stationary prior
    m = np.zeros(k)
    Pp = P0
    ms = np.zeros((T_, k))
    Ps = np.zeros((T_, k, k))
    ll = -0.5 * (T_ * np.log(2 * np.pi * psi).sum() + (Y * Y / psi).sum())
    mp = np.zeros(k)
    for t in range(T_):
        if t > 0:
            mp = Phi * m
            Pp = (Phi[:, None] * P) * Phi[None, :] + np.eye(k)
        # posterior: precision Pp^-1 + J
        Lp = np.linalg.cholesky(Pp)
        Ppinv = np.linalg.inv(Pp)
        Prec = Ppinv + J
        Lc = np.linalg.cholesky(Prec)
        P = np.linalg.inv(Prec)
        P = 0.5 * (P + P.T)
        m = P @ (Ppinv @ mp + H[t])
        # log N(y_t; Lam mp, Lam Pp Lam' + Psi), in the information form:
        # with b = Lam' Psi^-1 (y - Lam mp) = H_t - J mp and the determinant
        # lemma |Lam Pp Lam' + Psi| = |Psi| |Pp| |Prec|; the y' Psi^-1 y and
        # |Psi| parts are in the constant above
        b = H[t] - J @ mp
        ll += (H[t] @ mp - 0.5 * (mp @ J @ mp) + 0.5 * b @ P @ b
               - np.log(np.diag(Lc)).sum() - np.log(np.diag(Lp)).sum())
        ms[t] = m
        Ps[t] = P
    if rng is None:
        return ll, None, ms
    S = np.zeros((T_, k))
    S[-1] = ms[-1] + np.linalg.cholesky(Ps[-1]) @ rng.standard_normal(k)
    for t in range(T_ - 2, -1, -1):
        # s_t | s_{t+1}: precision P_t^-1 + Phi^2, mean (...)(P_t^-1 m_t + Phi s_{t+1})
        Pinv = np.linalg.inv(Ps[t])
        Prec = Pinv + np.diag(Phi ** 2)
        C = np.linalg.inv(Prec)
        C = 0.5 * (C + C.T)
        mu = C @ (Pinv @ ms[t] + Phi * S[t + 1])
        S[t] = mu + np.linalg.cholesky(C) @ rng.standard_normal(k)
    return ll, S, ms


def _sample_phi(s, rng):
    a = (s[:-1] * s[:-1]).sum()
    if a < 1e-9:
        return rng.uniform(0, PHI_MAX)
    mu = (s[:-1] * s[1:]).sum() / a
    sd = 1 / np.sqrt(a)
    lo, hi = (0 - mu) / sd, (PHI_MAX - mu) / sd
    return float(truncnorm.rvs(lo, hi, loc=mu, scale=sd, random_state=rng))


def joint_gibbs(X, mask, rng, A_init, B_init=None, W_init=None, iters=400, diag_burn=0, thin=10,
                K_=K, alpha=ALPHA, sw2=1.0, sa2=1.0, a0=2.0, b0=1.0):
    """One chain. X (T x N) standardized activity; mask (N x N) bool, the
    allowed entries of A. Returns the best sample of the second half as a dict
    and the trace of marginal log-likelihoods. For the first diag_burn sweeps A
    is held to its diagonal (features first), then released to the mask."""
    T_, N_ = X.shape
    X0, X1 = X[:-1], X[1:]
    A = A_init.copy()
    B = np.zeros((N_, K_)) if B_init is None else B_init.copy()
    W = rng.standard_normal((N_, K_)) * np.sqrt(sw2) * 0.3 if W_init is None else W_init.copy()
    W = np.where(B > 0, W, rng.standard_normal((N_, K_)) * 0.3)
    pi = np.clip(B.mean(0), 0.05, 0.5)
    phi = np.full(K_, 0.5)
    R0 = X1 - X0 @ A.T
    psi = R0.var(0) * 0.8
    nbrs = [np.flatnonzero(mask[i]) for i in range(N_)]
    best, best_ll, trace, samples = None, -np.inf, [], []
    for it in range(iters):
        Lam = B * W
        Y = X1 - X0 @ A.T
        ll, S, _ = kalman(Y, Lam, psi, phi, rng)
        trace.append(ll)
        if it >= iters // 2 and (it - iters // 2) % thin == 0:
            kk = B.sum(0) > 0
            samples.append(dict(A=A.copy(), B=B[:, kk].copy(), Lam=Lam[:, kk].copy(),
                                psi=psi.copy(), phi=phi[kk].copy(), ll=ll))
        if it >= iters // 2 and ll > best_ll:
            best_ll = ll
            best = dict(A=A.copy(), B=B.copy(), Lam=Lam.copy(), psi=psi.copy(),
                        phi=phi.copy(), ll=ll)
        SS = (S * S).sum(0)
        for e in range(N_):
            r = Y[:, e] - S @ Lam[e]           # residual given everything
            for k in range(K_):
                if B[e, k]:
                    r = r + S[:, k] * W[e, k]
                prec = SS[k] / psi[e] + 1.0 / sw2
                mu = (S[:, k] @ r / psi[e]) / prec
                lo = (np.log(pi[k] + 1e-300) - np.log1p(-pi[k] + 1e-16)
                      - 0.5 * np.log(sw2 * prec) + 0.5 * mu * mu * prec)
                on = rng.random() < 1.0 / (1.0 + np.exp(-np.clip(lo, -50, 50)))
                if on:
                    B[e, k] = 1.0
                    W[e, k] = mu + rng.standard_normal() / np.sqrt(prec)
                    r = r - S[:, k] * W[e, k]
                else:
                    B[e, k] = 0.0
                    W[e, k] = rng.standard_normal() * np.sqrt(sw2)
            # (A_e., W_e.) jointly given B_e., S, psi_e
            act = np.flatnonzero(B[e])
            idx = nbrs[e] if it >= diag_burn else np.array([e])
            Z = np.hstack([X0[:, idx], S[:, act]])
            pprec = np.concatenate([np.full(len(idx), 1 / sa2), np.full(len(act), 1 / sw2)])
            Q = Z.T @ Z / psi[e] + np.diag(pprec)
            L = np.linalg.cholesky(Q)
            mean = np.linalg.solve(Q, Z.T @ X1[:, e] / psi[e])
            coef = mean + np.linalg.solve(L.T, rng.standard_normal(len(mean)))
            A[e] = 0.0
            A[e, idx] = coef[:len(idx)]
            W[e, act] = coef[len(idx):]
            res = X1[:, e] - Z @ coef
            psi[e] = 1.0 / rng.gamma(a0 + len(res) / 2, 1.0 / (b0 + 0.5 * res @ res))
        m = B.sum(0)
        pi = rng.beta(alpha / K_ + m, 1.0 + N_ - m)
        phi = np.array([_sample_phi(S[:, k], rng) for k in range(K_)])
    keep = best["B"].sum(0) > 0
    best["B"], best["Lam"], best["phi"] = best["B"][:, keep], best["Lam"][:, keep], best["phi"][keep]
    best["samples"] = samples
    return best, np.array(trace)


def fit_joint(X, mask, rng, A_graph, A_self, iters=400, init_iters=200):
    """Three chains, each started from a two-stage fit: features found (by
    study.gibbs_features, the same prior) on the innovations of the graph's
    VAR ('graph') or of each member's own AR ('self', 'features-first'), with
    that A; 'features-first' holds A to its diagonal for the first quarter of
    its sweeps. Keep the sample of highest marginal likelihood in any chain's
    second half; that chain's thinned second-half samples are in
    best["samples"]. Single-site moves cannot open a feature that several
    members share once A has absorbed it, so a chain started with no features
    stays without them (tried 2026-12-09); hence the data-driven starts."""
    import study
    chains = {}
    for name, A0, burn in (("graph", A_graph, 0), ("self", A_self, 0),
                           ("features-first", A_self, iters // 4)):
        res = X[1:] - X[:-1] @ A0.T
        Bf, Lf, _, _ = study.gibbs_features(res, rng, iters=init_iters)
        B0 = np.zeros((X.shape[1], K))
        W0 = np.zeros((X.shape[1], K))
        k = min(Bf.shape[1], K)
        B0[:, :k] = Bf[:, :k]
        W0[:, :k] = Lf[:, :k]
        chains[name] = joint_gibbs(X, mask, rng, A0, B0, W0, iters=iters,
                                   diag_burn=burn)[0]
    order = sorted(chains, key=lambda n: -chains[n]["ll"])
    best = chains[order[0]]
    best["chain"] = order[0]
    best["ll_chains"] = {n: float(c["ll"]) for n, c in chains.items()}
    best["chains"] = chains
    return best


def joint_cov(m, A=None):
    """Stationary covariance of x under the joint model (augmented state
    (x_t, s_{t-1}))."""
    A = m["A"] if A is None else A
    Lam, phi, psi = m["Lam"], m["phi"], m["psi"]
    k = Lam.shape[1]
    N_ = A.shape[0]
    Phi = np.diag(phi) if k else np.zeros((0, 0))
    Tm = np.block([[A, Lam @ Phi], [np.zeros((k, N_)), Phi]])
    Q = np.block([[Lam @ Lam.T + np.diag(psi), Lam], [Lam.T, np.eye(k)]])
    return solve_discrete_lyapunov(Tm, Q)[:N_, :N_]


def joint_pred(m, Xd):
    """One-step predictive means of Xd[1:] given the past (Kalman)."""
    A, Lam, phi, psi = m["A"], m["Lam"], m["phi"], m["psi"]
    base = Xd[:-1] @ A.T
    if Lam.shape[1] == 0:
        return base
    Y = Xd[1:] - base
    _, _, ms = kalman(Y, Lam, psi, phi)
    sp = np.vstack([np.zeros((1, Lam.shape[1])), ms[:-1] * phi])
    return base + sp @ Lam.T
