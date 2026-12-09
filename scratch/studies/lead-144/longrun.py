"""LEAD-144, run of 2026-12-09, supplement: is the joint fit's failure in the
driver world a matter of sample size? The same organizations and worlds as
study.py, observed for T_LONG days instead of 600, with only the arms that
bear on it: R (the graph alone), FR-oracle (the graph with the true driver
observed) and J / J-avg (the joint state-space fit). Scored on the held-out
cuts and on all pulses (no arm here was fitted to interventions).

    python3 -I longrun.py results_long.jsonl 2400 150 driver,coupled 0,1
"""
import json
import os
import sys
import time

import numpy as np
from scipy.linalg import solve_discrete_lyapunov

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import joint  # noqa: E402
import study as s  # noqa: E402

N, G = s.N, s.G


def true_cuts(world, Adj, M, c, g):
    S_true = s.stationary_cov(world, Adj, M, c, g)
    out = []
    for gr in range(G):
        mem = np.flatnonzero(M[:, gr])
        Adj2 = Adj.copy()
        Adj2[np.ix_(mem, mem)] = 0
        A2 = s.A_SELF * np.eye(N) + c * Adj2 / Adj.sum(1).mean()
        Tm = np.block([[A2, g * M], [np.zeros((G, N)), s.PHI_D * np.eye(G)]])
        Q = np.zeros((N + G, N + G))
        Q[:N, :N] = np.eye(N)
        Q[N:, N:] = (1 - s.PHI_D ** 2) * np.eye(G)
        S2 = solve_discrete_lyapunov(Tm, Q)[:N, :N]
        out.append(s.within_corr(S2, mem) - s.within_corr(S_true, mem))
    return np.array(out)


def var_cuts(A, psi, M):
    S0 = s.var_feature_cov(A, np.zeros((N, 0)), np.zeros(0), psi)
    out = []
    for gr in range(G):
        mem = np.flatnonzero(M[:, gr])
        A2 = A.copy()
        A2[np.ix_(mem, mem)] = np.diag(np.diag(A)[mem])
        S2 = s.var_feature_cov(A2, np.zeros((N, 0)), np.zeros(0), psi)
        out.append(s.within_corr(S2, mem) - s.within_corr(S0, mem))
    return np.array(out)


def j_cuts(m, M):
    S0 = joint.joint_cov(m)
    out = []
    for gr in range(G):
        mem = np.flatnonzero(M[:, gr])
        A2 = m["A"].copy()
        A2[np.ix_(mem, mem)] = np.diag(np.diag(m["A"])[mem])
        out.append(s.within_corr(joint.joint_cov(m, A2), mem) - s.within_corr(S0, mem))
    return np.array(out)


def impulse(A, H=s.H):
    out, P = [], np.eye(N)
    for _ in range(H):
        P = A @ P
        out.append(P.copy())
    return np.stack(out)[:, ~np.eye(N, dtype=bool)]


def run(world, seed, T_long, iters):
    rng = np.random.default_rng(seed)
    M, Adj = s.make_org(rng)
    c, g = s.world_params(world, Adj, M)
    X, D = s.simulate(Adj, M, c, g, T_long, rng, return_driver=True)
    sd = X.std(0)
    X = (X - X.mean(0)) / sd
    mask = (Adj + np.eye(N)) > 0
    A_true = np.diag(1 / sd) @ s.coupling_matrix(Adj, c) @ np.diag(sd)
    tc = true_cuts(world, Adj, M, c, g)
    ti = impulse(A_true)
    t0 = time.time()
    Ar = s.fit_var(X, mask)
    psir = (X[1:] - X[:-1] @ Ar.T).var(0)
    Aor = np.zeros((N, N))
    for i in range(N):
        idx = np.flatnonzero(mask[i])
        coef, *_ = np.linalg.lstsq(np.hstack([X[:-1, idx], D[1:]]), X[1:, i], rcond=None)
        Aor[i, idx] = coef[:len(idx)]
    psio = (X[1:] - X[:-1] @ Aor.T).var(0)
    A_self = s.fit_var(X, np.eye(N) > 0)
    rngj = np.random.default_rng(10_000 + seed)
    jm = joint.fit_joint(X, mask, rngj, Ar, A_self, iters=iters)
    smp = jm["samples"]
    cuts = {"R": var_cuts(Ar, psir, M), "FR-oracle": var_cuts(Aor, psio, M),
            "J": j_cuts(jm, M), "J-avg": np.mean([j_cuts(m, M) for m in smp], 0)}
    imps = {"R": impulse(Ar), "FR-oracle": impulse(Aor), "J": impulse(jm["A"]),
            "J-avg": np.mean([impulse(m["A"]) for m in smp], 0)}
    wg = ((M @ M.T) > 0) & ~np.eye(N, dtype=bool)
    As = {"R": Ar, "FR-oracle": Aor, "J": jm["A"], "J-avg": np.mean([m["A"] for m in smp], 0)}
    return {
        "world": world, "seed": seed, "T": T_long, "iters": iters,
        "true_cut_mean": float(tc.mean()),
        "cut_mae": {k: float(np.mean(np.abs(v - tc))) for k, v in cuts.items()},
        "pred_cut_mean": {k: float(v.mean()) for k, v in cuts.items()},
        "pulse_rmse": {k: float(np.sqrt(np.mean((v - ti) ** 2))) for k, v in imps.items()},
        "within_group_A": dict({k: float(v[wg].mean()) for k, v in As.items()},
                               truth=float(A_true[wg].mean())),
        "n_features_J": s.recovery(jm["B"], M)[0],
        "jaccard_J": s.recovery(jm["B"], M)[1],
        "joint_chain": jm["chain"], "joint_ll_chains": jm["ll_chains"],
        "joint_chain_cut_mae": {n: float(np.mean(np.abs(j_cuts(ch, M) - tc)))
                                for n, ch in jm["chains"].items()},
        "secs": time.time() - t0,
    }


if __name__ == "__main__":
    path, T_long, iters = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    worlds = sys.argv[4].split(",")
    seeds = [int(x) for x in sys.argv[5].split(",")]
    done = set()
    if os.path.exists(path):
        done = {(r["world"], r["seed"], r["T"]) for r in map(json.loads, open(path))}
    for seed in seeds:
        for w in worlds:
            if (w, seed, T_long) in done:
                continue
            r = run(w, seed, T_long, iters)
            with open(path, "a") as fh:
                fh.write(json.dumps(r) + "\n")
            print(w, seed, round(r["secs"]), flush=True)
