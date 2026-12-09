import numpy as np

import arms
import study


def _two_block(n=6, inside=1.0, across=0.01):
    W = np.full((n, n), across)
    W[: n // 2, : n // 2] = inside
    W[n // 2:, n // 2:] = inside
    np.fill_diagonal(W, 0)
    return W - np.diag(W.sum(1)), W


def test_block_rho_matches_study():
    gen, W = _two_block()
    G = np.arange(3)
    assert abs(arms.block_rho(gen, G)[0] - study.block_test(W, G, gen)["rho"]) < 1e-9


def test_estimate_recovers_ou_generator():
    rng = np.random.default_rng(0)
    A = np.array([[-1.0, 0.3, 0.0], [0.2, -1.5, 0.4], [0.0, 0.1, -0.8]])
    rec = arms.em(lambda x: A @ x, np.zeros(3), 2000.0, 0.01, 0.05, rng)
    Ah, s2, C = arms.estimate(rec, 0.01)
    se = np.sqrt(np.outer(s2, np.diag(C)))
    assert np.all(np.abs(Ah - A) < 5 * se)
    assert np.allclose(s2, 2 * 0.05 / 0.01, rtol=0.05)


def test_rho_gradient_matches_finite_differences():
    rng = np.random.default_rng(1)
    gen, _ = _two_block(8, 1.0, 0.05)
    A = gen + 0.02 * rng.standard_normal(gen.shape)
    G = np.arange(4)
    rho, _, _, M = arms.rho_gradient(A, G)
    assert abs(rho - arms.block_rho(A, G)[0]) < 1e-9
    h = 1e-6
    for (i, j) in [(0, 1), (2, 3), (1, 5), (6, 2), (5, 6)]:
        Ap = A.copy()
        Ap[i, j] += h
        fd = (arms.block_rho(Ap, G)[0] - rho) / h
        assert abs(fd - M[i, j]) < 1e-4 * max(1, abs(fd))


def test_delta_variance_agrees_with_bootstrap_when_noise_small():
    rng = np.random.default_rng(2)
    gen, _ = _two_block(8, 1.0, 0.05)
    gen = gen + 0.1 * rng.standard_normal(gen.shape)   # break the degeneracy
    G = np.arange(4)
    s2 = np.full(8, 1e-6)
    C = np.eye(8)
    _, _, _, M = arms.rho_gradient(gen, G)
    vd = arms.delta_var(M, s2, C)
    vb, _ = arms.boot_var(gen, G, s2, C, rng, ndraw=2000)
    assert 0.8 < vb / vd < 1.25


def test_tau_and_verdict():
    assert arms.tau(1.0, 1.0) == 0.0
    assert arms.tau(0.5, 1.0) == 0.0
    assert abs(arms.tau(np.e, 1.0) - 1.0) < 1e-12
    # band s2/10 .. 10 s2 with sigma2 = 1, s2 = e^2: tau from sqrt(2 - ln 10)=0 to sqrt(2 + ln 10)
    v, lo, hi = arms.verdict(3.0, np.e ** 2, 1.0)
    assert v == "clears" and lo == 0.0 and abs(hi - np.sqrt(2 + np.log(10))) < 1e-12
    assert arms.verdict(1.0, np.e ** 2, 1.0)[0] == "depends"
    assert arms.verdict(0.5, np.e ** 4, 1.0)[0] == "fails"


def test_locked_set():
    t = np.linspace(0, 200, 2001)[:, None]
    locked = 1.0 * t + 0.1 * np.sin(np.arange(5))[None, :]
    drift = 1.5 * t + np.zeros((1, 2))
    rec = np.hstack([locked, drift])
    assert list(arms.locked_set(rec)) == [0, 1, 2, 3, 4]


def test_em_clamp_and_common_noise():
    f = lambda x: -x
    a = arms.em(f, np.zeros(3), 1.0, 0.01, 0.1, np.random.default_rng(5))
    vals = a[:, [1]] + 0.5
    b = arms.em(f, np.zeros(3), 1.0, 0.01, 0.1, np.random.default_rng(5), clamp=(np.array([1]), vals))
    assert np.allclose(b[:, 1], a[:, 1] + 0.5)
    c = arms.em(f, np.zeros(3), 1.0, 0.01, 0.1, np.random.default_rng(5))
    assert np.allclose(a, c)


def test_kink_position_on_continuum_profile():
    k = study.Kink(0.25)
    phi = np.tanh((k.x - 1.3) / np.sqrt(2))
    assert abs(arms.kink_X(k, phi)[0] - 1.3) < 0.05


def test_segments():
    k = study.Kink(0.5)
    G, m = arms.segment(k, 0.25, 6.0)
    assert m == 12 and len(G) == 12 and np.all(np.diff(G) == 1)
    vac = arms.vacuum_segments(k, 0.25, m)
    assert len(vac) > 0 and all(np.min(np.abs(k.x[s] - 0.25)) > 5 for s in vac)
