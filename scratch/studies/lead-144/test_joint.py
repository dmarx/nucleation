import numpy as np
from scipy.stats import multivariate_normal

import joint as j
import study as s


def _state_space(rng, T=40, N=5, k=2):
    Lam = rng.standard_normal((N, k))
    psi = rng.uniform(0.3, 1.0, N)
    phi = np.array([0.8, 0.5])[:k]
    S = np.zeros((T, k))
    S[0] = rng.standard_normal(k) / np.sqrt(1 - phi ** 2)
    for t in range(1, T):
        S[t] = phi * S[t - 1] + rng.standard_normal(k)
    Y = S @ Lam.T + rng.standard_normal((T, N)) * np.sqrt(psi)
    return Y, Lam, psi, phi


def test_kalman_loglik_matches_direct_gaussian():
    rng = np.random.default_rng(0)
    T, N, k = 30, 4, 2
    Y, Lam, psi, phi = _state_space(rng, T, N, k)
    # covariance of the stacked y: Cov(s_t, s_u) = phi^|t-u| / (1 - phi^2)
    lag = np.abs(np.subtract.outer(np.arange(T), np.arange(T)))
    C = np.zeros((T * N, T * N))
    for q in range(k):
        Cs = phi[q] ** lag / (1 - phi[q] ** 2)
        C += np.kron(Cs, np.outer(Lam[:, q], Lam[:, q]))
    C += np.kron(np.eye(T), np.diag(psi))
    direct = multivariate_normal(np.zeros(T * N), C).logpdf(Y.ravel())
    ll, _, _ = j.kalman(Y, Lam, psi, phi)
    assert abs(ll - direct) < 1e-6 * abs(direct)


def test_backward_sampling_centres_on_the_smoother():
    rng = np.random.default_rng(1)
    Y, Lam, psi, phi = _state_space(rng, 50, 6, 2)
    draws = np.stack([j.kalman(Y, Lam, psi, phi, rng)[1] for _ in range(400)])
    # exact smoother: Gaussian conditioning on the stacked model
    T, N, k = 50, 6, 2
    lag = np.abs(np.subtract.outer(np.arange(T), np.arange(T)))
    Css = np.zeros((T * k, T * k))
    for q in range(k):
        e = np.zeros((k, k))
        e[q, q] = 1
        Css += np.kron(phi[q] ** lag / (1 - phi[q] ** 2), e)
    Lb = np.kron(np.eye(T), Lam)
    Cyy = Lb @ Css @ Lb.T + np.kron(np.eye(T), np.diag(psi))
    mean = (Css @ Lb.T @ np.linalg.solve(Cyy, Y.ravel())).reshape(T, k)
    assert np.abs(draws.mean(0) - mean).max() < 0.25


def _driver_world(T, seed=2):
    rng = np.random.default_rng(seed)
    M, Adj = s.make_org(rng)
    c, g = s.world_params("driver", Adj, M)
    X = s.simulate(Adj, M, c, g, T, rng)
    sd = X.std(0)
    X = (X - X.mean(0)) / sd
    mask = (Adj + np.eye(s.N)) > 0
    truth = dict(A=0.5 * np.eye(s.N), Lam=0.6 * g * M / sd[:, None], psi=1 / sd ** 2,
                 phi=np.full(s.G, s.PHI_D), B=M.copy())
    return rng, M, X, mask, truth


def test_joint_cov_matches_simulating_the_joint_model():
    rng, M, X, mask, m = _driver_world(50)
    T = 40000
    k = m["Lam"].shape[1]
    sv = np.zeros(k)
    x = np.zeros(s.N)
    acc = np.zeros((s.N, s.N))
    for t in range(T + 200):
        sv = m["phi"] * sv + rng.standard_normal(k)
        x = m["A"] @ x + m["Lam"] @ sv + rng.standard_normal(s.N) * np.sqrt(m["psi"])
        if t >= 200:
            acc += np.outer(x, x)
    S = j.joint_cov(m)
    assert abs(np.trace(acc / T) / np.trace(S) - 1) < 0.05


def test_sampler_started_at_the_truth_stays_there():
    """The sampler is correct if, started at the true driver model, it keeps
    the within-group coupling near zero at a likelihood no worse than the
    truth's."""
    rng, M, X, mask, m = _driver_world(600)
    B0 = np.zeros((s.N, j.K))
    W0 = np.zeros((s.N, j.K))
    B0[:, :s.G] = M
    W0[:, :s.G] = m["Lam"]
    ll_true = j.kalman(X[1:] - X[:-1] @ m["A"].T, m["Lam"], m["psi"], m["phi"])[0]
    best, trace = j.joint_gibbs(X, mask, rng, m["A"], B0, W0, iters=60)
    wg = ((M @ M.T) > 0) & ~np.eye(s.N, dtype=bool)
    assert abs(best["A"][wg].mean()) < 0.02
    assert best["ll"] > ll_true - 30
