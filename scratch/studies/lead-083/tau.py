"""LEAD-083, run of 2026-12-09: what the block test's verdict is under each
candidate threshold tau, and a measured closure for both modes.

Items (one JSON line each in tau_results.jsonl, append-only; a rerun skips
items already written):

- null|B, null|C: the block ratio rho of the form against 2000 random
  member sets of its size, on the three readings of interaction that
  study.py uses (coupling constants, realized signed Jacobian, its
  absolute value). Quantiles and the empirical p-value of the form.
- swap|B: rho of the locked cluster with k members swapped for k drifting
  oscillators, to see whether the cluster is a local maximum of rho.
- window|B: rho of the cluster on the realized Jacobian of each half of
  the 200-unit window, a rough measure of the ratio's own spread.
- kink|rel: from results.jsonl, the kink's best segment ratio over the
  best vacuum segment of the same length, per lattice spacing.
- te|B, te|C, te|A: a linear-Gaussian, cross-validated transfer entropy
  into each form's macro variable from the rest of the system (and from
  the whole micro state), with weak noise added, beside a contrast macro
  variable that is not a mode. See te_* below.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import study  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tau_results.jsonl")


# ------------------------------------------------------------ null of rho
def readings(arm):
    omega, Kmat, th1, full, freq, dt, T = study.baseline(arm)
    Wst = Kmat.copy()
    genst = Wst - np.diag(Wst.sum(axis=1))
    return dict(structural=(Wst, genst),
                realized_signed=study.realized_jacobian(full[::20], Kmat, True),
                realized_abs=study.realized_jacobian(full[::20], Kmat, False))


def quantiles(x):
    x = np.asarray(x)
    return dict(min=float(x.min()), q50=float(np.quantile(x, 0.5)),
                q95=float(np.quantile(x, 0.95)), q99=float(np.quantile(x, 0.99)),
                max=float(x.max()))


def emp_p(value, null):
    null = np.asarray(null)
    return float((1 + np.sum(null >= value)) / (1 + len(null)))


def run_null(arm, nsets=2000):
    omega, Kmat, th1, full, freq, dt, T = study.baseline(arm)
    N = len(omega)
    F = study.forms(arm, freq, omega)
    rng = np.random.default_rng(10)
    sets = [rng.choice(N, len(F), replace=False) for _ in range(nsets)]
    res = dict(form_size=int(len(F)), nsets=nsets)
    for name, (W, gen) in readings(arm).items():
        rf = study.block_test(W, F, gen)["rho"]
        rr = [study.block_test(W, g, gen)["rho"] for g in sets]
        res[name] = dict(form_rho=rf, null=quantiles(rr), p=emp_p(rf, rr))
    return res


def run_swap(arm="B", draws=40):
    omega, Kmat, th1, full, freq, dt, T = study.baseline(arm)
    N = len(omega)
    F = study.forms(arm, freq, omega)
    out_ = np.setdiff1d(np.arange(N), F)
    rd = readings(arm)
    rng = np.random.default_rng(11)
    res = {}
    for k in (1, 2, 5, 10, 20, len(out_)):
        row = {}
        for name in ("realized_signed", "realized_abs"):
            W, gen = rd[name]
            vals = []
            for _ in range(draws):
                a = rng.choice(F, k, replace=False)
                b = rng.choice(out_, k, replace=False)
                G = np.concatenate([np.setdiff1d(F, a), b])
                vals.append(study.block_test(W, G, gen)["rho"])
            row[name] = quantiles(vals)
        res[str(k)] = row
    return res


def run_window(arm="B"):
    omega, Kmat, th1, full, freq, dt, T = study.baseline(arm)
    F = study.forms(arm, freq, omega)
    half = len(full) // 2
    res = {}
    for part, rec in (("first_half", full[:half]), ("second_half", full[half:]),
                      ("whole", full)):
        row = {}
        for signed in (True, False):
            W, gen = study.realized_jacobian(rec[::20], Kmat, signed)
            row["signed" if signed else "abs"] = study.block_test(W, F, gen)["rho"]
        res[part] = row
    return res


def run_kink_rel():
    rows = {}
    with open(os.path.join(HERE, "results.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            if d["key"].startswith("A-blocktest|"):
                h = d["key"].split("|")[1]
                rows[h] = {L: dict(kink=v["max_rho_containing_kink"],
                                   vacuum=v["max_rho_far_vacuum"],
                                   ratio=v["max_rho_containing_kink"] / v["max_rho_far_vacuum"])
                           for L, v in d["result"]["by_length"].items()}
    return rows


# --------------------------------------------------- transfer entropy
def lin_te_cv(y, own, src, max_src=None):
    """Cross-validated linear-Gaussian transfer entropy, in nats.

    y: target future, shape (n, dy). own: the target's own past, (n, do).
    src: the source's past, (n, ds). Fit by least squares on the first
    half, score on the second: TE = 0.5 * ln(det S_own / det S_full), with S
    the residual covariance on the held-out half. Unbiased by overfitting,
    and can come out slightly negative when the source adds nothing.
    """
    n = len(y)
    h = n // 2
    if max_src is not None and src.shape[1] > max_src:
        # reduce the source to its leading principal components, fitted on
        # the training half only, so the held-out score stays honest and
        # near-collinear features (phi and phi^3 in the vacuum) cannot blow
        # up the fit
        mu = src[:h].mean(axis=0)
        sd = src[:h].std(axis=0)
        sd[sd < 1e-12] = 1.0
        Z = (src - mu) / sd
        _, _, Vt = np.linalg.svd(Z[:h], full_matrices=False)
        src = Z @ Vt[:max_src].T

    def resid_cov(X):
        X = np.column_stack([np.ones(n), X])
        beta, *_ = np.linalg.lstsq(X[:h], y[:h], rcond=None)
        r = y[h:] - X[h:] @ beta
        return np.atleast_2d(np.cov(r.T))

    S0 = resid_cov(own)
    S1 = resid_cov(np.column_stack([own, src]))
    return float(0.5 * (np.linalg.slogdet(S0)[1] - np.linalg.slogdet(S1)[1]))


def lagged(x, lags):
    """Rows t = lags..n-1: [x[t-1], ..., x[t-lags]] stacked."""
    n = len(x)
    return np.column_stack([x[lags - l:n - l] for l in range(1, lags + 1)])


def kuramoto_sde(omega, Kmat, theta0, T, dt, D, every, rng):
    """Euler-Maruyama Kuramoto with additive phase noise of intensity D."""
    th = theta0.copy()
    steps = int(round(T / dt))
    rec = []
    s = np.sqrt(2 * D * dt)
    for i in range(steps):
        z = np.exp(1j * th)
        # sum_j K_ij sin(th_j - th_i) = Im(e^{-i th_i} sum_j K_ij e^{i th_j})
        drift = omega + np.imag(np.conj(z) * (Kmat @ z))
        th = th + dt * drift + s * rng.standard_normal(len(th))
        if (i + 1) % every == 0:
            rec.append(th.copy())
    return np.array(rec)


def macro_phase(rec, G):
    z = np.exp(1j * rec[:, G]).mean(axis=1)
    R = np.abs(z)
    psi = np.unwrap(np.angle(z))
    return R, psi


def te_for_group(rec, G, env, own_lags=2, max_src=None):
    """TE into the macro variable (R_G, dpsi_G) of group G, from env and
    from the whole micro state. Source features: cos and sin of each
    oscillator's phase relative to psi_G, at the previous sample."""
    R, psi = macro_phase(rec, G)
    dpsi = np.diff(psi)
    V = np.column_stack([R[1:], dpsi])            # index t: (R_t, psi_t - psi_{t-1})
    rel = rec[1:] - psi[1:, None]
    feat_env = np.column_stack([np.cos(rel[:, env]), np.sin(rel[:, env])])
    feat_all = np.column_stack([np.cos(rel), np.sin(rel)])
    L = own_lags
    y = V[L:]
    own = lagged(V, L)
    return dict(from_rest=lin_te_cv(y, own, feat_env[L - 1:-1], max_src),
                from_micro=lin_te_cv(y, own, feat_all[L - 1:-1], max_src),
                n=int(len(y)))


def run_te_osc(arm, D=0.005, T=2000.0, dt=0.05, every=10, ncontrast=5, max_src=None):
    omega, Kmat, th1, full, freq, _, _ = study.baseline(arm)
    N = len(omega)
    F = study.forms(arm, freq, omega)
    rest = np.setdiff1d(np.arange(N), F)
    rng = np.random.default_rng(20)
    rec = kuramoto_sde(omega, Kmat, th1, T, dt, D, every, rng)
    # did the form stay locked under the noise?
    f = (rec[-1] - rec[0]) / (T - dt * every)
    Om = np.median(f[F])
    still = int(np.sum(np.abs(f[F] - Om) < 0.01))
    res = dict(D=D, T=T, sample_interval=dt * every, form_size=int(len(F)),
               form_members_still_locked=still,
               max_src=max_src, form=te_for_group(rec, F, rest, max_src=max_src))
    rr = []
    for _ in range(ncontrast):
        G = np.sort(rng.choice(N, len(F), replace=False))
        rr.append(te_for_group(rec, G, np.setdiff1d(np.arange(N), G), max_src=max_src))
    res["random_same_size"] = dict(
        from_rest=[r["from_rest"] for r in rr], from_micro=[r["from_micro"] for r in rr])
    return res


def kink_sde(h, Tn, T, every_t, rng, L=40.0, X0=0.0):
    k = study.Kink(h, L)
    phi = k.ground(X0)
    dt = 0.2 * h * h
    every = int(round(every_t / dt))
    steps = int(round(T / dt))
    s = np.sqrt(2 * Tn * dt / h)  # field noise: <xi_i xi_j> = 2 Tn delta_ij / h
    rec = []
    for i in range(steps):
        p = np.concatenate(([-1.0], phi, [1.0]))
        lap = (p[2:] - 2 * p[1:-1] + p[:-2]) / h ** 2
        phi = phi + dt * (lap + phi - phi ** 3) + s * rng.standard_normal(k.n)
        if (i + 1) % every == 0:
            rec.append(phi.copy())
    return k, np.array(rec)


def kink_position(k, phi):
    """X = -(h/2) sum phi: exact for tanh((x - X)/w) on a symmetric domain
    far from the walls (sum h tanh((x - X)/w) = -2X)."""
    phi = np.atleast_2d(phi)
    return -0.5 * k.h * phi.sum(axis=1)


def te_scalar(k, rec, macro, own_lags=2):
    """TE into the increment of a scalar macro variable from the whole
    field (features phi_i and phi_i^3 at the previous sample)."""
    m = macro
    V = np.column_stack([m[1:], np.diff(m)])
    feat = np.column_stack([rec[1:], rec[1:] ** 3])
    L = own_lags
    y = V[L:, 1:]
    own = lagged(V, L)
    return lin_te_cv(y, own, feat[L - 1:-1])


def run_te_kink(h=0.5, Tn=0.05, T=2000.0, every_t=0.5):
    """First pass, kept for the record: features in the lattice frame.
    The kink wanders (X over [-3.7, 15.2] at Tn = 0.05), so the regression
    on fixed sites is not stationary and the held-out half scores it
    below the own-past model (negative TE). Superseded by run_te_kink_co."""
    rng = np.random.default_rng(30)
    k, rec = kink_sde(h, Tn, T, every_t, rng)
    X = kink_position(k, rec)
    seg = (np.abs(k.x) <= 3.0)               # fixed segment around the start
    vac = (np.abs(k.x - 12.0) <= 3.0)        # fixed segment in the vacuum
    Yseg = k.h * rec[:, seg].sum(axis=1)
    Yvac = k.h * rec[:, vac].sum(axis=1)
    site = rec[:, int(np.argmin(np.abs(k.x - 0.25)))]
    return dict(h=h, Tn=Tn, T=T, sample_interval=every_t,
                X_range=[float(X.min()), float(X.max())],
                te_kink_position=te_scalar(k, rec, X),
                te_segment_at_start=te_scalar(k, rec, Yseg),
                te_segment_in_vacuum=te_scalar(k, rec, Yvac),
                te_single_core_site=te_scalar(k, rec, site),
                n=int(len(X) - 3))


def comoving(k, rec, X, offsets):
    """The field at x = X_t + offsets, by linear interpolation, per sample."""
    xs = np.concatenate(([-k.L / 2], k.x, [k.L / 2]))
    out = np.empty((len(rec), len(offsets)))
    for t, phi in enumerate(rec):
        p = np.concatenate(([-1.0], phi, [1.0]))
        out[t] = np.interp(X[t] + offsets, xs, p)
    return out


def te_from(macro, feat, own_lags=2, max_src=None):
    V = np.column_stack([macro[1:], np.diff(macro)])
    f = feat[1:]
    L = own_lags
    return lin_te_cv(V[L:, 1:], lagged(V, L), f[L - 1:-1], max_src)


def run_te_kink_co(h=0.5, Tn=0.05, T=2000.0, every_t=0.5, max_src=None):
    """TE into the kink's position from the field around it, read in the
    kink's own frame (stationary), against two variables that are not
    modes: the field one unit from the centre, also co-moving, and the
    integral of the field over a segment that stays in the vacuum."""
    rng = np.random.default_rng(31)
    k, rec = kink_sde(h, Tn, T, every_t, rng)
    X = kink_position(k, rec)
    off = np.arange(-8.0, 8.0 + 1e-9, h)
    co = comoving(k, rec, X, off)
    feat_co = np.column_stack([co, co ** 3])
    i1 = int(np.argmin(np.abs(off - 1.0)))
    near = co[:, i1]
    others = np.delete(np.arange(len(off)), i1)
    feat_near = np.column_stack([co[:, others], co[:, others] ** 3])
    lo = -18.0 if X.min() > -10 else 12.0
    vac = (k.x >= lo) & (k.x <= lo + 6.0)
    Yvac = k.h * rec[:, vac].sum(axis=1)
    feat_all = np.column_stack([rec, rec ** 3])
    feat_all_minus = feat_all[:, np.r_[~vac, ~vac]]
    return dict(h=h, Tn=Tn, T=T, sample_interval=every_t,
                X_range=[float(X.min()), float(X.max())], vacuum_segment=[lo, lo + 6.0],
                max_src=max_src,
                te_kink_position_from_field=te_from(X, feat_co, max_src=max_src),
                te_field_one_unit_from_centre_from_rest=te_from(near, feat_near, max_src=max_src),
                te_vacuum_segment_from_rest_of_field=te_from(Yvac, feat_all_minus, max_src=max_src),
                n=int(len(X) - 3))


# ------------------------------------------------------------------ driver
ITEMS = [("null", "B"), ("null", "C"), ("swap", "B"), ("window", "B"),
         ("kink", "rel"), ("te", "B"), ("te", "C"), ("te", "A"),
         ("te", "B|0.05"), ("te", "C|0.05"), ("teco", "A|0.05"), ("teco", "A|0.02"),
         # second pass: source reduced to 40 principal components (fitted
         # on the training half), the estimator the CASE reports
         ("tepca", "B|0.005"), ("tepca", "C|0.005"), ("tepca", "B|0.05"),
         ("tepca", "C|0.05"), ("tepca", "A|0.05|0.5"), ("tepca", "A|0.02|0.5"),
         ("tepca", "A|0.05|0.1")]


def run(kind, arg):
    if kind == "null":
        return run_null(arg)
    if kind == "swap":
        return run_swap(arg)
    if kind == "window":
        return run_window(arg)
    if kind == "kink":
        return run_kink_rel()
    if kind == "te":
        if arg == "A":
            return run_te_kink()
        a, _, D = arg.partition("|")
        return run_te_osc(a, D=float(D)) if D else run_te_osc(a)
    if kind == "tepca":
        parts = arg.split("|")
        if parts[0] == "A":
            return run_te_kink_co(Tn=float(parts[1]), every_t=float(parts[2]), max_src=40)
        return run_te_osc(parts[0], D=float(parts[1]), max_src=40)
    if kind == "teco":
        return run_te_kink_co(Tn=float(arg.split("|")[1]))


def main(only=None):
    have = set()
    if os.path.exists(OUT):
        with open(OUT) as fh:
            have = {json.loads(l)["key"] for l in fh if l.strip()}
    for kind, arg in ITEMS:
        key = f"{kind}|{arg}"
        if key in have or (only and kind not in only):
            continue
        res = run(kind, arg)
        with open(OUT, "a") as fh:
            fh.write(json.dumps(dict(key=key, result=res), default=float) + "\n")
        print("done", key, flush=True)


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
