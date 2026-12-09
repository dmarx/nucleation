"""LEAD-083, run of 2026-12-09: the three pre-registered arms of CASE-tmpxzjhu.

Arm 1: is an absolute gap (CLAIM-154's threshold) necessary for a combined form?
Arm 2: is relative separation on realized interaction necessary (CLAIM-tmplvfgm)?
Arm 3: is a gap sufficient (CLAIM-tmpktvg0)? A diffusive block.

Every model gets additive white noise of strength D (dx = f dt + sqrt(2D) dW,
Euler-Maruyama). The realized interaction matrix is estimated by least
squares from one 200-unit window, its posterior covariance from the
residuals, and the block ratio rho = delta/eps with its variance by the
delta method (checked by a parametric bootstrap of 200 draws). The choices
the pre-registration leaves open are listed, with reasons, in PROGRESS.md.

Usage:
    python3 -I arms.py pilot      # noise-level pilot -> arms_pilot.jsonl, arms_levels.json
    python3 -I arms.py main [P]   # main run on P processes -> arms_results.jsonl
    python3 -I arms.py summary    # the tables and verdicts

Results are written one JSON line per item as produced; a rerun skips the
items already written.
"""
import json
import os
import sys

import numpy as np
import scipy.linalg as sla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import study  # noqa: E402  (Kink, kappa)

PILOT_OUT = os.path.join(HERE, "arms_pilot.jsonl")
LEVELS = os.path.join(HERE, "arms_levels.json")
OUT = os.path.join(HERE, "arms_results.jsonl")

WINDOW = 200.0
DT_OSC = 0.01
SEEDS = list(range(1, 13))
PILOT_SEEDS = [1001, 1002, 1003, 1004]
GRID = [1e-4 * 2 ** k for k in range(13)]
NNULL = 2000
NBOOT = 200
MODEL_ID = dict(cluster=1, negctl=2, block=3, oneway=4, diffusive=5,
                kink1=6, kink05=7, kink025=8)
KINK_H = dict(kink1=1.0, kink05=0.5, kink025=0.25)
KINK_LENGTHS = (6.0, 12.0)


# ================================================================ estimation
def estimate(states, dt):
    """Least-squares generator from a sampled trajectory.

    states: (n+1, N) array sampled every dt. Each member's increment / dt is
    regressed on all members' states plus an intercept. Returns A (N x N,
    A[i, j] the coefficient of state j in member i's drift), s2 (residual
    variance per member) and C = inverse of the centred X'X, so that row i
    of A has covariance s2[i] * C.
    """
    X = states[:-1]
    Y = np.diff(states, axis=0) / dt
    n, N = X.shape
    Xc = X - X.mean(axis=0)
    Yc = Y - Y.mean(axis=0)
    XtX = Xc.T @ Xc
    C = np.linalg.inv(XtX)
    C = 0.5 * (C + C.T)
    B = C @ (Xc.T @ Yc)                 # B[j, i]
    R = Yc - Xc @ B
    s2 = (R ** 2).sum(axis=0) / (n - N - 1)
    return B.T.copy(), s2, C


def _complement(N, G):
    return np.setdiff1d(np.arange(N), G)


def block_rho(A, G):
    """rho = delta / eps on the generator A for group G (study.block_test's
    definitions: delta the gap between the two slowest eigenvalues, by real
    part, of A[G, G]; eps the larger spectral norm of the two cross blocks)."""
    G = np.asarray(G)
    H = _complement(A.shape[0], G)
    ev = np.sort(np.linalg.eigvals(A[np.ix_(G, G)]).real)[::-1]
    delta = ev[0] - ev[1]
    eps = max(np.linalg.norm(A[np.ix_(G, H)], 2), np.linalg.norm(A[np.ix_(H, G)], 2))
    return float(delta / eps), float(delta), float(eps)


def rho_gradient(A, G):
    """rho and its gradient with respect to every entry of A."""
    G = np.asarray(G)
    N = A.shape[0]
    H = _complement(N, G)
    AG = A[np.ix_(G, G)]
    w, vl, vr = sla.eig(AG, left=True, right=True)
    order = np.argsort(-w.real)
    k1, k2 = order[0], order[1]

    def dre(k):
        return np.real(np.outer(np.conj(vl[:, k]), vr[:, k]) / (np.conj(vl[:, k]) @ vr[:, k]))

    delta = float(w.real[k1] - w.real[k2])
    gdelta = dre(k1) - dre(k2)
    B1 = A[np.ix_(G, H)]
    B2 = A[np.ix_(H, G)]
    U1, S1, V1 = np.linalg.svd(B1, full_matrices=False)
    U2, S2, V2 = np.linalg.svd(B2, full_matrices=False)
    M = np.zeros_like(A)
    M[np.ix_(G, G)] += gdelta
    if S1[0] >= S2[0]:
        eps = float(S1[0])
        geps_block, rows, cols = np.outer(U1[:, 0], V1[0]), G, H
    else:
        eps = float(S2[0])
        geps_block, rows, cols = np.outer(U2[:, 0], V2[0]), H, G
    rho = delta / eps
    M /= eps
    M[np.ix_(rows, cols)] -= delta / eps ** 2 * geps_block
    return rho, delta, eps, M


def delta_var(M, s2, C):
    """Var of a scalar f(A) with gradient M, rows of A independent with
    covariance s2[i] * C."""
    q = np.einsum("ij,jk,ik->i", M, C, M)
    return float(np.sum(s2 * q))


def boot_var(A, G, s2, C, rng, ndraw=NBOOT):
    L = np.linalg.cholesky(C)
    s = np.sqrt(s2)
    vals = []
    for _ in range(ndraw):
        Z = rng.standard_normal(A.shape)
        vals.append(block_rho(A + (s[:, None] * Z) @ L.T, G)[0])
    vals = np.array(vals)
    return float(np.var(vals, ddof=1)), float(np.mean(vals))


def tau(prior_var, sigma2):
    """CLAIM-154's threshold, tau^2 = ln(s^2 / sigma^2); taken as 0 where the
    data add no information (s^2 <= sigma^2), PROGRESS.md choice 6.
    sigma2 = 0 happens only where the delta method breaks down, at
    delta-hat = 0 (the two slowest eigenvalues a conjugate pair); tau is
    then infinite. Since rho-hat = 0 there, the verdict is "fails" for any
    sigma2, so this only stops the crash (PROGRESS.md, deviation 1)."""
    if sigma2 <= 0:
        return float("inf")
    return float(np.sqrt(max(np.log(prior_var / sigma2), 0.0)))


def verdict(rho, s2prior, sigma2):
    """Arm 1's rule across the band s^2/10 .. 10 s^2."""
    t_lo = tau(s2prior / 10, sigma2)
    t_hi = tau(s2prior * 10, sigma2)
    if rho > t_hi:
        v = "clears"
    elif rho <= t_lo:
        v = "fails"
    else:
        v = "depends"
    return v, t_lo, t_hi


def prior_var(A):
    off = ~np.eye(A.shape[0], dtype=bool)
    return float(np.var(A[off]))


def block_summary(A, s2, C, G, rng):
    rho, delta, eps, M = rho_gradient(A, G)
    vd = delta_var(M, s2, C)
    vb, mb = boot_var(A, G, s2, C, rng)
    sp = prior_var(A)
    v, tlo, thi = verdict(rho, sp, vd)
    vboot = verdict(rho, sp, vb)[0]
    return dict(rho=rho, delta=delta, eps=eps, var_delta=vd, var_boot=vb,
                boot_mean=mb, s2_prior=sp, tau_lo=tlo, tau_hi=thi, verdict=v,
                verdict_with_boot_var_exploratory=vboot)


def quant(x):
    x = np.asarray(x)
    return dict(q50=float(np.quantile(x, 0.5)), q95=float(np.quantile(x, 0.95)),
                q99=float(np.quantile(x, 0.99)), max=float(x.max()), n=int(len(x)))


# ================================================================ dynamics
def em(drift, x0, T, dt, D, rng, clamp=None, record=True, every=1):
    """Euler-Maruyama. clamp: (S, values) with values[s] the clamped state of
    S at step s (len steps+1). Returns the record (steps/every + 1, N)."""
    x = x0.copy()
    steps = int(round(T / dt))
    sd = np.sqrt(2 * D * dt)
    N = len(x)
    if clamp is not None:
        S, vals = clamp
        x[S] = vals[0]
    rec = [x.copy()] if record else None
    for s in range(steps):
        x = x + dt * drift(x) + sd * rng.standard_normal(N)
        if clamp is not None:
            x[S] = vals[s + 1]
        if record and (s + 1) % every == 0:
            rec.append(x.copy())
    return np.array(rec) if record else x


def kuramoto_drift(omega, Kmat):
    def f(th):
        z = np.exp(1j * th)
        return omega + np.imag(np.conj(z) * (Kmat @ z))
    return f


def osc_model(model, seed):
    rng = np.random.default_rng([MODEL_ID[model], seed])
    if model in ("cluster", "negctl"):
        N = 200
        K = 1.9 if model == "cluster" else 0.5
        omega = rng.standard_normal(N)
        Kmat = np.full((N, N), K / N)
    elif model == "block":
        n = 50
        N = 2 * n
        omega = np.concatenate([0.5 * rng.standard_normal(n) - 1.5,
                                0.5 * rng.standard_normal(n) + 1.5])
        Kmat = np.full((N, N), 0.1 / N)
        Kmat[:n, :n] = 4.0 / N
        Kmat[n:, n:] = 4.0 / N
    elif model == "oneway":
        N = 40
        omega = np.concatenate([0.5 * rng.standard_normal(20) - 1.5,
                                0.5 * rng.standard_normal(20) + 1.5])
        Kmat = np.full((N, N), 0.1 / N)
        for u in (0, 20):
            dr = np.arange(u, u + 10)
            dn = np.arange(u + 10, u + 20)
            Kmat[np.ix_(dr, dr)] = 0.2
            Kmat[np.ix_(dn, dn)] = 0.2
            Kmat[np.ix_(dn, dr)] = 0.2      # driven feel drivers
            Kmat[np.ix_(dr, dn)] = 0.0      # no return coupling
    else:
        raise ValueError(model)
    np.fill_diagonal(Kmat, 0.0)
    return omega, Kmat, rng


def quantile_cluster_model():
    """CASE-334's population B (Gaussian quantiles), for the pilot."""
    from scipy.stats import norm
    N = 200
    omega = norm.ppf((np.arange(N) + 0.5) / N)
    Kmat = np.full((N, N), 1.9 / N)
    np.fill_diagonal(Kmat, 0.0)
    return omega, Kmat


def locked_set(rec):
    """Members whose phase relative to the order-parameter phase changes by
    less than pi over the record (PROGRESS.md choice 3)."""
    psi = np.unwrap(np.angle(np.exp(1j * rec).mean(axis=1)))
    rel = rec - psi[:, None]
    return np.where(np.abs(rel[-1] - rel[0]) < np.pi)[0]


def osc_window(omega, Kmat, D, noise_seed, tr_seed, T=WINDOW, dt=DT_OSC, Ttr=300.0):
    f = kuramoto_drift(omega, Kmat)
    rtr = np.random.default_rng(tr_seed)
    th0 = rtr.uniform(0, 2 * np.pi, len(omega))
    th1 = em(f, th0, Ttr, dt, D, rtr, record=False)
    rec = em(f, th1, T, dt, D, np.random.default_rng(noise_seed))
    return th1, rec, f


def coherence(rec, G):
    return float(np.abs(np.exp(1j * rec[:, G]).mean(axis=1)).mean())


def detrend(rec, dt):
    t = np.arange(len(rec)) * dt
    fr = (rec[-1] - rec[0]) / t[-1]
    return rec - t[:, None] * fr[None, :]


# ================================================================ pilot
def pilot_osc(D, seed):
    omega, Kmat = quantile_cluster_model()
    _, rec, _ = osc_window(omega, Kmat, D, [9, seed, 1], [9, seed, 0])
    return dict(locked=int(len(locked_set(rec))))


def kink_window(h, D, noise_seed, tr_seed, T=WINDOW, Ttr=20.0, every=1):
    k = study.Kink(h)
    dt = 0.2 * h * h

    def f(phi):
        p = np.concatenate(([-1.0], phi, [1.0]))
        return (p[2:] - 2 * p[1:-1] + p[:-2]) / h ** 2 + phi - phi ** 3

    phi0 = em(f, k.ground(), Ttr, dt, D, np.random.default_rng(tr_seed), record=False)
    rec = em(f, phi0, T, dt, D, np.random.default_rng(noise_seed), every=every)
    return k, f, dt, phi0, rec


def kink_X(k, rec):
    return -0.5 * k.h * np.atleast_2d(rec).sum(axis=1)


def pilot_kink(h, D, seed):
    every = int(round(0.5 / (0.2 * h * h)))
    k, _, _, _, rec = kink_window(h, D, [10, seed, 1], [10, seed, 0], every=every)
    X = kink_X(k, rec)
    return dict(max_wander=float(np.max(np.abs(X - X[0]))))


def run_pilot():
    have = _keys(PILOT_OUT)
    for D in GRID:
        for s in PILOT_SEEDS:
            key = f"osc|{D:.6g}|{s}"
            if key not in have:
                _append(PILOT_OUT, key, pilot_osc(D, s))
            for h in (1.0, 0.5, 0.25):
                key = f"kink|{h}|{D:.6g}|{s}"
                if key not in have:
                    _append(PILOT_OUT, key, pilot_kink(h, D, s))
        print("pilot D", D, flush=True)
    levels = set_levels()
    # a level below the grid (D_max/16) is piloted too, so that every level
    # used is shown to meet the criteria
    for name in ("osc", "kink"):
        for D in (levels[name] or {}).get("levels", []):
            for s in PILOT_SEEDS:
                if name == "osc" and f"osc|{D:.6g}|{s}" not in have:
                    _append(PILOT_OUT, f"osc|{D:.6g}|{s}", pilot_osc(D, s))
                for h in ((1.0, 0.5, 0.25) if name == "kink" else ()):
                    if f"kink|{h}|{D:.6g}|{s}" not in have:
                        _append(PILOT_OUT, f"kink|{h}|{D:.6g}|{s}", pilot_kink(h, D, s))
    levels = set_levels()
    print(levels)


def set_levels():
    rows = {}
    with open(PILOT_OUT) as fh:
        for line in fh:
            d = json.loads(line)
            rows[d["key"]] = d["result"]

    def osc_ok(D):
        return all(141 <= rows[f"osc|{D:.6g}|{s}"]["locked"] <= 156 for s in PILOT_SEEDS)

    def kink_ok(D):
        return all(rows[f"kink|{h}|{D:.6g}|{s}"]["max_wander"] < 2.0
                   for h in (1.0, 0.5, 0.25) for s in PILOT_SEEDS)

    out = {}
    for name, ok in (("osc", osc_ok), ("kink", kink_ok)):
        passing = [D for D in GRID if ok(D)]
        if not passing:
            out[name] = None
            continue
        Dmax = max(passing)
        lev = [Dmax, Dmax / 4, Dmax / 16]

        def ok_or_none(D):
            try:
                return ok(D)
            except KeyError:
                return None

        out[name] = dict(D_max=Dmax, levels=lev,
                         levels_pass=[ok_or_none(D) for D in lev], passing=passing)
    with open(LEVELS, "w") as fh:
        json.dump(out, fh, indent=1)
    return out


# ================================================================ main items
def run_osc_item(model, seed, li, D):
    mid = MODEL_ID[model]
    omega, Kmat, _ = osc_model(model, seed)
    N = len(omega)
    noise_seed = [mid, seed, li, 1]
    th1, rec, f = osc_window(omega, Kmat, D, noise_seed, [mid, seed, li, 0])
    locked = locked_set(rec)
    if model == "cluster":
        F = locked
    elif model == "negctl":
        F = np.sort(np.argsort(np.abs(omega - np.median(omega)))[:156])
    elif model == "block":
        F = np.arange(50)
    else:
        F = np.arange(20)
    res = dict(model=model, seed=seed, level=li, D=D, N=N, n_locked=int(len(locked)),
               form_size=int(len(F)))
    if len(F) < 2 or len(F) > N - 1:
        res["error"] = "form too small or the whole population"
        return res
    A, s2, C = estimate(detrend(rec, DT_OSC), DT_OSC)
    brng = np.random.default_rng([mid, seed, li, 2])
    res["form"] = block_summary(A, s2, C, F, brng)
    if model in ("cluster", "negctl", "block"):
        nrng = np.random.default_rng([mid, seed, li, 3])
        null = [block_rho(A, np.sort(nrng.choice(N, len(F), replace=False)))[0]
                for _ in range(NNULL)]
        q = quant(null)
        res["null"] = q
        res["separated"] = bool(res["form"]["rho"] > q["q99"])
        # compensation: 5 form members held at base + 0.8 (choice 9)
        krng = np.random.default_rng([mid, seed, li, 4])
        S = np.sort(krng.choice(F, 5, replace=False))
        a = 0.8
        vals = rec[:, S] + a
        recF = em(f, th1, WINDOW, DT_OSC, D, np.random.default_rng(noise_seed), clamp=(S, vals))
        frozen = rec.copy()
        frozen[:, S] += a
        h2 = len(rec) // 2
        sub = slice(h2, None, 10)
        Tb, Tf, Tz = coherence(rec[sub], F), coherence(recF[sub], F), coherence(frozen[sub], F)
        res["compensation"] = dict(S=S.tolist(), T_base=Tb, T_free=Tf, T_frozen=Tz,
                                   kappa=study.kappa(Tb, Tf, Tz))
    return res


def run_diffusive_item(seed, li, D):
    mid = MODEL_ID["diffusive"]
    N, n = 40, 20
    c = np.full((N, N), 4.0 / N)
    c[:n, n:] = 0.1 / N
    c[n:, :n] = 0.1 / N
    np.fill_diagonal(c, 0.0)
    Lg = c - np.diag(c.sum(axis=1))      # generator: dx = Lg x dt

    def f(x):
        return Lg @ x

    dt = DT_OSC
    x0 = em(f, np.zeros(N), 20.0, dt, D, np.random.default_rng([mid, seed, li, 0]), record=False)
    noise_seed = [mid, seed, li, 1]
    rec = em(f, x0, WINDOW, dt, D, np.random.default_rng(noise_seed))
    F = np.arange(n)
    A, s2, C = estimate(rec, dt)
    res = dict(model="diffusive", seed=seed, level=li, D=D, N=N, form_size=n,
               true_rho=block_rho(Lg, F)[0])
    res["form"] = block_summary(A, s2, C, F, np.random.default_rng([mid, seed, li, 2]))
    # compensation: one member held at base + 1.0 for 50 units, T over [25, 50]
    a = 1.0
    S = np.array([0])
    steps = int(round(50.0 / dt))
    base = rec[:steps + 1]
    recF = em(f, x0, 50.0, dt, D, np.random.default_rng(noise_seed), clamp=(S, base[:, S] + a))
    frozen = base.copy()
    frozen[:, S] += a
    sl = slice(steps // 2, None)

    def Tm(r):
        return float(-np.mean(np.abs(r[sl][:, F].mean(axis=1) - base[sl][:, F].mean(axis=1))))

    Tb, Tf, Tz = Tm(base), Tm(recF), Tm(frozen)
    res["compensation"] = dict(T_base=Tb, T_free=Tf, T_frozen=Tz, kappa=study.kappa(Tb, Tf, Tz))
    return res


def segment(k, centre, L):
    m = int(round(L / k.h))
    idx = np.argsort(np.abs(k.x - centre))[:m]
    return np.sort(idx), m


def vacuum_segments(k, centre, m):
    out = []
    for a in range(0, k.n - m + 1):
        seg = np.arange(a, a + m)
        if np.min(np.abs(k.x[seg] - centre)) > 5.0:
            out.append(seg)
    return out


def run_kink_item(model, seed, li, D):
    mid = MODEL_ID[model]
    h = KINK_H[model]
    noise_seed = [mid, seed, li, 1]
    k, f, dt, phi0, rec = kink_window(h, D, noise_seed, [mid, seed, li, 0])
    X = kink_X(k, rec)
    Xm = float(X.mean())
    A, s2, C = estimate(rec, dt)
    res = dict(model=model, h=h, seed=seed, level=li, D=D, n_sites=k.n, X_mean=Xm,
               X_range=[float(X.min()), float(X.max())], forms={})
    brng = np.random.default_rng([mid, seed, li, 2])
    for L in KINK_LENGTHS:
        G, m = segment(k, Xm, L)
        r = block_summary(A, s2, C, G, brng)
        null = [block_rho(A, s)[0] for s in vacuum_segments(k, Xm, m)]
        q = quant(null)
        # exploratory: the best segment of this length containing the kink
        cont = [block_rho(A, np.arange(a, a + m))[0] for a in range(0, k.n - m + 1)
                if k.x[a] - h / 2 <= Xm <= k.x[a + m - 1] + h / 2]
        res["forms"][str(L)] = dict(form=r, null=q, separated=bool(r["rho"] > q["q99"]),
                                    max_containing_exploratory=float(max(cont)))
    # compensation: the site nearest the centre at the window's start, +-0.3
    j = int(np.argmin(np.abs(k.x - X[0])))
    steps = int(round(50.0 / dt))
    base = rec[:steps + 1]
    snaps = [int(round(t / dt)) for t in np.arange(40.0, 50.0 + 1e-9, 1.0)]

    def T(r):
        return float(-np.mean([k.fit(r[s])[0] for s in snaps]))

    Tb = T(base)
    ks = {}
    for sgn in (1, -1):
        vals = base[:, j] + sgn * 0.3
        recF = em(f, phi0, 50.0, dt, D, np.random.default_rng(noise_seed), clamp=(np.array([j]), vals))
        frozen = base.copy()
        frozen[:, j] = vals
        Tf, Tz = T(recF), T(frozen)
        ks[str(sgn)] = dict(T_free=Tf, T_frozen=Tz, kappa=study.kappa(Tb, Tf, Tz))
    res["compensation"] = dict(site=float(k.x[j]), T_base=Tb, by_sign=ks,
                               kappa=float(np.mean([v["kappa"] for v in ks.values()])))
    return res


def items(levels):
    out = []
    for model in ("cluster", "negctl", "block", "oneway", "diffusive", "kink025", "kink05", "kink1"):
        lev = levels["kink"]["levels"] if model.startswith("kink") else levels["osc"]["levels"]
        for li, D in enumerate(lev):
            for s in SEEDS:
                out.append((model, s, li, D))
    return out


def run_item(item):
    model, s, li, D = item
    if model.startswith("kink"):
        return run_kink_item(model, s, li, D)
    if model == "diffusive":
        return run_diffusive_item(s, li, D)
    return run_osc_item(model, s, li, D)


def key_of(item):
    model, s, li, D = item
    return f"{model}|{s}|{li}"


def _work(item):
    try:
        return key_of(item), run_item(item)
    except Exception as e:  # recorded, not hidden
        return key_of(item), dict(error=repr(e), item=list(item))


def run_main(procs=4):
    with open(LEVELS) as fh:
        levels = json.load(fh)
    have = _keys(OUT)
    todo = [it for it in items(levels) if key_of(it) not in have]
    print(len(todo), "items to run", flush=True)
    if procs <= 1:
        for it in todo:
            _append(OUT, *_work(it))
            print("done", key_of(it), flush=True)
        return
    from multiprocessing import Pool
    with Pool(procs) as pool:
        for key, res in pool.imap_unordered(_work, todo):
            _append(OUT, key, res)
            print("done", key, flush=True)


# ================================================================ io
def _keys(path):
    """Keys already written without an error; an errored item is rerun and
    its new line, written later, is the one readers keep (last line wins)."""
    keys = set()
    if os.path.exists(path):
        with open(path) as fh:
            for line in fh:
                if line.strip():
                    d = json.loads(line)
                    if "error" not in d["result"]:
                        keys.add(d["key"])
    return keys


def _append(path, key, res):
    with open(path, "a") as fh:
        fh.write(json.dumps(dict(key=key, result=res), default=float) + "\n")
        fh.flush()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "main"
    if cmd == "pilot":
        run_pilot()
    elif cmd == "main":
        run_main(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif cmd == "levels":
        print(set_levels())
