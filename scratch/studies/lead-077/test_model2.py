import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import World, fit_operator, Router  # noqa: E402
from model2 import (nash_maxent, alpharank, Gov2, Router2, GovGame,  # noqa: E402
                    roster_proposals, spearman, denoise_rows)
import study2  # noqa: E402

RPS = np.array([[0, 1, -1], [-1, 0, 1], [1, -1, 0.]])


def test_nash_uniform_on_cycle_and_invariant_to_a_clone():
    assert np.allclose(nash_maxent(RPS), 1 / 3, atol=1e-4)
    # rock duplicated: the two copies share rock's mass, the others keep theirs
    A = np.array([[0, 1, -1, 0], [-1, 0, 1, -1], [1, -1, 0, 1], [0, 1, -1, 0.]])
    p = nash_maxent(A)
    assert np.isclose(p[0] + p[3], 1 / 3, atol=1e-3) and np.allclose(p[1:3], 1 / 3, atol=1e-3)


def test_nash_puts_no_mass_on_a_dominated_member():
    P = np.array([[.5, .8, .9], [.2, .5, .7], [.1, .3, .5]])
    p = nash_maxent(P - P.T)
    assert p[0] > 0.99


def test_alpharank_transitive_and_moved_by_a_clone():
    P = np.array([[.5, .8, .9], [.2, .5, .7], [.1, .3, .5]])
    assert alpharank(P)[0] > 0.99
    C = np.array([[.5, .3, .7], [.7, .5, .3], [.3, .7, .5]])
    assert np.allclose(alpharank(C), 1 / 3, atol=1e-6)
    C2 = np.array([[.5, .3, .7, .5], [.7, .5, .3, .7], [.3, .7, .5, .3], [.5, .3, .7, .5]])
    pi = alpharank(C2)
    assert pi[0] + pi[3] > 1 / 3 + 0.02          # duplication moves alpha-Rank (NOTE-1156)


def test_gamegov_moves_grants_to_the_equilibrium():
    g = GovGame(1, 3, 'nash')
    for _ in range(30):
        g.update_duels([(0, 1, 0, False)] * 3 + [(0, 2, 1, False)] * 3 + [(0, 0, 2, False)] * 3)
    assert np.allclose(g.g[0], 1 / 3, atol=0.02)


def test_gov2_ignores_zero_weight_and_reset():
    gov = Gov2(1, 2)
    S = np.array([[0.1, 0.9], [9.0, 9.0]])
    W = np.array([[1.0, 1.0], [0.0, 0.0]])
    for _ in range(20):
        gov.update_w(np.array([0, 0]), S, W)
    assert np.isclose(gov.c[0, 0], 0.1) and np.argmax(gov.g[0]) == 0
    gov.reset_grants()
    assert np.allclose(gov.g, 0.5)


def test_router2_unit_weights_match_router():
    rng = np.random.default_rng(0)
    F, S = rng.standard_normal((40, 5)), rng.standard_normal((40, 3))
    S[rng.random(S.shape) < 0.3] = np.nan
    a, b = Router(5, 3), Router2(5, 3)
    a.update(F, S); b.update_w(F, S, np.ones_like(S))
    assert all(np.allclose(x, y) for x, y in zip(a.w, b.w))


def test_goodhart_member_matches_on_audited_coordinates_only():
    rng = np.random.default_rng(1)
    w = World(rng, 4)
    ops = [fit_operator(w.sample(rng, k, 3000), 4) for k in range(4)]
    X = w.sample(rng, 2, 200)
    Y = X + 0.35 * rng.standard_normal(X.shape)
    mask = (np.arange(16) < 8).astype(float)
    P = roster_proposals(ops, [0, 1, 2, 3, -1], Y, 0.35, mask)
    right = denoise_rows(ops[2], Y, 0.35)
    same = np.all(np.isclose(P[:, 4, :8], right[:, :8]), 1)
    assert same.mean() > 0.9 and np.all(P[:, 4, 8:] == 0)
    aud = lambda k: np.mean((P[:, k, :8] - X[:, :8]) ** 2)
    full = lambda k: np.mean((P[:, k] - X) ** 2)
    # tied exactly on most probes; worse on average only by its few misroutes
    assert aud(4) < 1.5 * aud(2) and full(4) > 2 * full(2)


def test_pick_agreement_counts_ties():
    D = np.array([[1.0, 1.0, 3.0], [2.0, 1.0, 3.0], [np.nan, 1.0, 0.5]])
    T = np.array([[0.1, 0.2, 0.3], [0.1, 0.2, 0.3], [0.1, 0.2, 0.05]])
    assert np.allclose(study2.pick_agreement(D, T), [0.5, 0.0, 1.0])


def test_spearman():
    assert np.isclose(spearman(np.array([1., 2, 3, 4]), np.array([10., 20, 30, 40])), 1)
    assert np.isnan(spearman(np.array([1., np.nan, 3]), np.array([1., 2, 3])))


class _S(dict):
    pass


def _eval_case(regime, m, used_r, revised=False):
    rng = np.random.default_rng(2)
    w = World(rng, 4)
    ops = [fit_operator(w.sample(rng, k, 3000), 4) for k in range(4)]
    Xp = w.sample(rng, 0, 8)
    sg = np.full(8, 0.35)
    Yp = Xp + 0.35 * rng.standard_normal(Xp.shape)
    mask = (np.arange(16) < 8).astype(float)
    P = roster_proposals(ops, [0, 1, 2, 3, -1], Yp, sg, mask)
    St = np.mean((P - Xp[:, None]) ** 2, 2)
    s_ = dict(revised=revised, trust=0.5)
    gov = Gov2(1, 5)
    u = np.full((8, 5), 0.01)          # the evaluator draw lands on the largest share
    return study2.eval_records('eval_' + regime, m, s_, 0, Xp, Yp, sg, P, St, u, used_r, None, None, gov), St


def test_contested_evaluator_favours_its_member_and_recuses_when_revised():
    used = np.array([0.0, 0.0, 0.0, 1.0, 0.0])            # member 3 funds every evaluator
    (S, W, ag), St = _eval_case('contested', 'gov_naive', used)
    assert np.allclose(S[:6, 3], St[:6, 3] * 0.5) and np.allclose(S[:6, 0], St[:6, 0] * 1.5)
    assert np.allclose(S[6:], St[6:])                      # the independent slots
    (S, W, ag), St = _eval_case('contested', 'gov_naive', used, revised=True)
    assert np.all(np.isnan(S[:6, 3]))


def test_budget_is_matched_with_challenge():
    used = np.array([0.0, 0.0, 0.0, 1.0, 0.0])
    for m in ('gov_naive', 'gov_chal', 'gov_org', 'router_gold', 'gov_meta'):
        (S, W, ag), St = _eval_case('contested', m, used)
        gold = np.all(np.isclose(S, St) | (np.isnan(S) & False), 1)
        assert len(S) == 8 and len(ag) == study2.N_GOLD
        assert gold.sum() >= study2.N_GOLD
    (S, W, ag), St = _eval_case('contested', 'gov_meta', used)
    assert np.allclose(W[:6], 0.5) and np.allclose(W[6:], 1.0)
    (S, W, ag), St = _eval_case('contested', 'gov_gold', used)
    assert np.allclose(W[:6], 0.0)


def test_run_items_smoke():
    for arm in ('cycles_dup', 'mnar', 'zero', 'full_reset', 'eval_incomplete', 'train_novel_r0.2_c4'):
        rec = study2.run_item(arm, 0, 0.3)
        if 'oracle' in rec:
            assert rec['oracle']['post'] < rec['fixed']['post'] or arm.startswith('cycles')
    assert rec['gov']['top_return'] is not None
