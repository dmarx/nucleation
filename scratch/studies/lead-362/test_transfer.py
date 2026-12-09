import math

import pytest

import transfer


def test_ns_confidence_two_sided_matches_theorem8():
    # Theorem 8 (NeurIPS) and Theorem 3.1 (NS15): (2 delta/eps) ln(2/eps).
    eps, delta = 0.05, 1e-6
    assert 2 * transfer.ns_confidence(eps, delta) == pytest.approx(
        2 * delta / eps * math.log(2 / eps), rel=1e-15)


def test_lemma35_budget_at_paper_values():
    # The paper's own accounting: each term within its share, total < eps.
    for eps in (1 / 13, 0.01, 1e-4):
        dmax = transfer.nontrivial_delta_max(eps)
        for delta in (dmax, dmax * 1e-3, dmax * 1e-9):
            t = transfer.lemma35_terms(eps, delta)
            assert t["no_bad"] <= eps / 2 * (1 + 1e-12)
            assert t["hoeff"] <= eps / 4
            assert t["expmech"] <= eps / 4 * (1 + 1e-12)
            assert t["total"] < eps * (1 + 1e-12)
            assert t["margin"] > 0


def test_lemma35_margin_fails_when_delta_near_eps():
    # The threshold step needs (ell + 1) delta < 2 eps; with delta close to
    # eps it fails, but there the theorem's bound exceeds 1 anyway.
    eps = 0.05
    delta = 0.9 * eps
    assert transfer.lemma35_terms(eps, delta)["margin"] < 0
    assert 2 * transfer.ns_confidence(eps, delta) > 1


def test_claim34_step_sign():
    eps = 0.01
    assert transfer.claim34_step(eps, 0.5) >= 0  # l d + 4 eps <= 1
    assert transfer.claim34_step(eps, 0.97) < 0  # l d + 4 eps > 1
    # The boundary: l d + 4 eps = 1 gives equality.
    assert transfer.claim34_step(eps, 1 - 4 * eps) == pytest.approx(0, abs=1e-15)


def test_lemma33_step_needs_eps_below_1_256():
    assert transfer.lemma33_step_ok(2 / 13)  # B's privacy 2 eps at eps = 1/13
    assert transfer.lemma33_step_ok(1.25)
    assert not transfer.lemma33_step_ok(1.26)


def test_lemma24_params_give_beta_and_tau():
    for tau, beta in ((0.1, 0.05), (0.003, 1e-8)):
        eps, delta = transfer.lemma24_ns_params(tau, beta)
        assert 13 * eps == pytest.approx(tau, rel=1e-15)
        assert 2 * transfer.ns_confidence(eps, delta) == pytest.approx(beta, rel=1e-12)


def test_n_priv_makes_lemma23_eps_tau_over_13():
    B, sigma, tau, beta = 50, 1e-4, 0.01, 1e-5
    n_priv, _ = transfer.ns_route_required_n(B, sigma, tau, beta)
    _, delta = transfer.lemma24_ns_params(tau, beta)
    assert transfer.lemma23_eps(B, sigma, n_priv, delta) == pytest.approx(tau / 13, rel=1e-12)


def test_thm25_small_B_covered_large_B_short():
    # For B up to 1e4 at tau = beta = 0.05 the stated n is covered (n0 is
    # the smaller branch); at B = m = 1e6 n1 is chosen and falls short.
    for B in (1, 10, 100, 1000, 10_000):
        assert transfer.thm25_route_check(B, 1000 * B, 0.05, 0.05)["gap"] == pytest.approx(1.0)
    r = transfer.thm25_route_check(10 ** 6, 10 ** 6, 0.05, 0.05)
    assert r["n1"] < r["n0"]
    assert 1.0 < r["gap"] < 1.1


def test_remark32_delta_overshoots_beta():
    # ln(12/alpha) where ln(26/alpha) is needed: confidence exceeds beta.
    for alpha in (0.5, 0.1, 0.01):
        r = transfer.remark32_confidence(alpha, 0.01) / 0.01
        assert r == pytest.approx(math.log(26 / alpha) / math.log(12 / alpha), rel=1e-12)
        assert 1.0 < r < 1.4
        assert transfer.remark32_n_ok(alpha, 0.01)
