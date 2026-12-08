"""Tests for recheck_readings.py (LEAD-182 readings run of 2026-12-08)."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cbd  # noqa: E402
import recheck_readings as rr  # noqa: E402


def test_snow_queen_correct_reproduces_published_value():
    assert abs(float(cbd.delta_c(rr.SNOW_CORRECT)) - 0.452) < 0.002


def test_snow_queen_all_close_to_published_value():
    # published 0.279; the table's proportions are rounded to three places
    assert abs(float(cbd.delta_c(rr.SNOW_ALL)) - 0.279) < 0.005


def test_tables_are_distributions():
    for t in (rr.SNOW_CORRECT, rr.SNOW_ALL):
        assert np.allclose(t.sum(axis=1), 1, atol=0.002)


def test_lp_agrees_with_formula_on_snow_queen():
    assert not rr.cbd_coupling_exists(rr.SNOW_CORRECT)


def test_ideal_four_facet_coin_is_noncontextual():
    # all marginals 1/2, every pair perfectly anticorrelated: an even cycle,
    # so the alternating assignment (+,-,+,-) is a global section
    cells = rr.faces_cells(0.5, 0.5, 0.5, 0.5)
    e, delta = cbd.system_moments(cells)
    assert np.allclose(e, -1) and abs(float(delta)) < 1e-12
    assert abs(float(cbd.delta_c(cells))) < 1e-12   # s_odd = 2 = n - 2
    assert rr.cbd_coupling_exists(cells)


def test_odd_cycle_flip_makes_perfect_correlations_contextual():
    # three perfectly correlated pairs and one anticorrelated, no signalling:
    # the PR-box-like cyclic system, maximally contextual
    cells = np.array([[0.5, 0, 0, 0.5]] * 3 + [[0, 0.5, 0.5, 0]])
    assert abs(float(cbd.delta_c(cells)) - 2.0) < 1e-12
    assert not rr.cbd_coupling_exists(cells)


def test_lp_matches_formula_on_random_systems():
    rng = np.random.default_rng(7)
    for _ in range(40):
        cells = rng.dirichlet(np.ones(4) * 0.4, size=4)
        dc = float(cbd.delta_c(cells))
        if abs(dc) < 1e-6:
            continue
        assert rr.cbd_coupling_exists(cells) == (dc <= 0)


def test_their_faces_statistic_reproduces_table_5():
    for coin, p0, p1, p2, p3, d, v in rr.FACES:
        d2, v2 = rr.their_faces_statistic(p0, p1, p2, p3)
        if coin == 15:          # their table prints 0.26 / 0.74; the p's give 0.28 / 0.72
            assert abs(d2 - 0.28) < 1e-9
            continue
        assert abs(d2 - d) < 0.011 and abs(v2 - v) < 0.011


def test_every_faces_coin_is_noncontextual():
    for coin, p0, p1, p2, p3, *_ in rr.FACES:
        cells = rr.faces_cells(p0, p1, p2, p3)
        assert float(cbd.delta_c(cells)) <= 1e-12
        assert rr.cbd_coupling_exists(cells)
