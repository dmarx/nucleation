import math

import pytest

import bounds


def test_binom_moment_low_orders():
    n, p = 50, 0.3
    assert bounds.binom_moment(n, p, 1) == pytest.approx(p, rel=1e-12)
    assert bounds.binom_moment(n, p, 2) == pytest.approx(p * p + p * (1 - p) / n, rel=1e-12)


def test_lemma30_fails_analytically_at_k2():
    # E[U^2] = p^2 + p(1-p)/n exceeds p^2 + (2 ln n + 1)(2/n)^2 for large n.
    n, p = 10_000, 0.5
    exact = p * p + p * (1 - p) / n
    assert exact > bounds.lemma30_bound(n, p, 2)
    assert bounds.binom_moment(n, p, 2) > bounds.lemma30_bound(n, p, 2)


def test_n0_value():
    # n0 at (tau/8, beta/2m) with sigma = tau/(96 ln(4m/beta)) is
    # 1536 B ln(4m/beta)/tau^2 when the budget term dominates.
    B, m, tau, beta = 10, 1000, 0.05, 0.05
    _, n0, _ = bounds.n_thm25(B, m, tau, beta)
    assert n0 == pytest.approx(1536 * B * math.log(4 * m / beta) / tau ** 2, rel=1e-12)


def test_noise_union_below_half_beta():
    for B, m in ((1, 1), (10, 1000), (1000, 10 ** 6)):
        assert bounds.noise_union(B, m, 0.05, 0.05) <= 0.025


def test_forms_order():
    # The record's form and the SM's dominate the derived one (looser but
    # sufficient); the NeurIPS form falls below it once m is large.
    B, tau, beta = 10 ** 6, 0.05, 0.05
    for m in (10 ** 6, 10 ** 12):
        d = bounds.form_derived(B, m, tau, beta)
        assert bounds.form_record(B, m, tau, beta) >= d
        assert bounds.form_sm(B, m, tau, beta) >= d
        assert bounds.form_neurips(B, m, tau, beta) < d


def test_threshold_for_constant_80():
    tau = 0.01
    x = bounds.tau_beta_threshold_for_80(tau)
    beta = x / tau
    delta = beta * tau / (26 * math.log(26 / tau))
    lhs = 80 ** 2 * math.log(1 / x)
    rhs = 13 ** 2 * 32 * math.log(2 / delta)
    assert lhs == pytest.approx(rhs, rel=1e-9)


def test_thm10_first_term_small_at_checked_values():
    for tau, beta in ((0.2, 0.1), (0.1, 0.05)):
        L = math.ceil(1 / tau)
        for ell in range(1, L + 1):
            assert bounds.thm10_first_term(tau, beta, ell) <= beta / 2
            assert bounds.thm10_delta_term(tau, beta, ell) <= beta / 4
