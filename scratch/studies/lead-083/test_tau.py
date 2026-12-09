import numpy as np

import study
import tau


def _var(n, c, seed=0):
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    y = np.zeros(n)
    for t in range(1, n):
        x[t] = 0.5 * x[t - 1] + rng.standard_normal()
        y[t] = 0.5 * y[t - 1] + c * x[t - 1] + rng.standard_normal()
    return x, y


def test_te_zero_without_coupling():
    x, y = _var(20000, 0.0)
    te = tau.lin_te_cv(y[1:, None], y[:-1, None], x[:-1, None])
    assert abs(te) < 0.005


def test_te_matches_gaussian_value_with_coupling():
    c = 0.8
    x, y = _var(40000, c)
    te = tau.lin_te_cv(y[1:, None], y[:-1, None], x[:-1, None])
    # exact: residual variance without x is 1 + c^2 var(x | y past) > 1;
    # the estimate must be clearly positive and below 0.5 ln(1 + c^2 var x)
    var_x = 1 / (1 - 0.25)
    assert 0.1 < te < 0.5 * np.log(1 + c ** 2 * var_x) + 0.01


def test_kink_position_reads_the_centre():
    k = study.Kink(0.25)
    for X in (-3.0, 0.0, 2.5):
        phi = np.tanh((k.x - X) / np.sqrt(2))
        assert abs(tau.kink_position(k, phi)[0] - X) < 0.02


def test_emp_p_and_quantiles():
    null = np.arange(99.0)
    assert tau.emp_p(1000.0, null) == 1 / 100
    assert tau.emp_p(-1.0, null) == 1.0
    q = tau.quantiles(null)
    assert q["max"] == 98.0 and q["min"] == 0.0


def test_lagged_aligns_rows():
    x = np.arange(10.0)[:, None]
    L = tau.lagged(x, 2)
    assert L.shape == (8, 2)
    assert L[0].tolist() == [1.0, 0.0]


def test_comoving_reads_the_profile_in_the_kink_frame():
    k = study.Kink(0.5)
    X = np.array([-2.0, 3.0])
    rec = np.array([np.tanh((k.x - x) / np.sqrt(2)) for x in X])
    off = np.array([-1.0, 0.0, 1.0])
    co = tau.comoving(k, rec, X, off)
    want = np.tanh(off / np.sqrt(2))
    assert np.allclose(co[0], want, atol=0.02) and np.allclose(co[1], want, atol=0.02)


def test_te_pca_reduction_keeps_a_real_source():
    c = 0.8
    x, y = _var(20000, c, seed=1)
    rng = np.random.default_rng(2)
    # 60 junk columns of rank 5 plus faint noise: the leading 10 principal
    # components hold the junk's 5 directions and x's own
    latent = rng.standard_normal((len(x) - 1, 5))
    junk = latent @ rng.standard_normal((5, 60)) + 0.01 * rng.standard_normal((len(x) - 1, 60))
    src = np.column_stack([x[:-1], junk])
    te_full = tau.lin_te_cv(y[1:, None], y[:-1, None], x[:-1, None])
    te_pca = tau.lin_te_cv(y[1:, None], y[:-1, None], src, max_src=10)
    assert abs(te_pca - te_full) < 0.02
