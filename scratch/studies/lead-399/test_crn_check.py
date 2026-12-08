import numpy as np

import crn_check as cc


def test_siphon_textbook_examples():
    # ADS Example 1 siphon {E, ES0, ES1} in E + S0 <-> ES0 -> E + S1 (species E,S0,ES0,S1)
    n = 4
    E, S0, ES0, S1 = range(n)
    def v(**kw):
        x = np.zeros(n)
        for k, c in kw.items():
            x[{"E": E, "S0": S0, "ES0": ES0, "S1": S1}[k]] = c
        return x
    R = [(v(E=1, S0=1), v(ES0=1)), (v(ES0=1), v(E=1, S0=1)), (v(ES0=1), v(E=1, S1=1))]
    assert cc.is_siphon(R, {E, ES0})
    assert not cc.is_siphon(R, {E})


def test_dg_example_3_3():
    # X <-> 2Y, 2X <-> Y: {X, Y} siphon, critical, self-replicable, drainable
    x, y = np.array([1., 0]), np.array([0., 1])
    R = [(x, 2 * y), (2 * y, x), (2 * x, y), (y, 2 * x)]
    G = cc.stoich(R)
    assert cc.is_siphon(R, {0, 1}) and not cc.is_siphon(R, {0})
    assert cc.critical(G, [0, 1])
    assert cc.self_replicable(G, [0, 1]) and cc.drainable(G, [0, 1])


def test_conservation_law_blocks_critical():
    # X <-> Y has x + y conserved
    x, y = np.array([1., 0]), np.array([0., 1])
    G = cc.stoich([(x, y), (y, x)])
    assert cc.p_semiflow_exists(G)
    assert not cc.critical(G, [0, 1])


def test_ancestry_helpers():
    A = np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]])  # 0 -> 1 -> 2
    assert cc.ancestors(A, 2) == {0, 1, 2}
    assert not any(cc.on_cycle(A, i) for i in range(3))
    B = np.array([[1, 1], [0, 0]])  # self-loop on 0, 0 -> 1
    assert cc.on_cycle(B, 0) and cc.has_cycle_ancestor(B, 1)


def test_or_siphons_are_ancestor_closed():
    A = np.array([[0, 1, 0], [1, 0, 1], [0, 0, 0]])
    R = cc.build_crn(A, "or")
    ac = {frozenset(Z) for Z in [{0, 1}, {0, 1, 2}]}
    assert set(cc.siphons(R, 3)) == ac


def test_raf_examples():
    # after Hordijk 2023 Fig. 1 (reactants of r4 and r6 assumed): maxRAF {r1..r4}
    F = {"f1", "f2", "f3", "f4"}
    reactions = {
        "r1": (frozenset({"f1"}), frozenset({"p1"})),
        "r2": (frozenset({"f2"}), frozenset({"p2"})),
        "r3": (frozenset({"f3"}), frozenset({"p3"})),
        "r4": (frozenset({"p1", "p2"}), frozenset({"p4"})),
        "r5": (frozenset({"f4"}), frozenset({"p5"})),
        "r6": (frozenset({"p3"}), frozenset({"p6"})),
    }
    cats = {"r1": {"p2"}, "r2": {"p1"}, "r3": {"p4"}, "r4": {"p4"}, "r5": {"p6"}}
    assert cc.max_raf(F, reactions, cats) == {"r1", "r2", "r3", "r4"}


def test_dag_goes_extinct():
    A = np.array([[0, 1], [0, 0]])
    R = cc.build_crn(A, "or", crowding=True)
    k = np.array([5.0 if b.sum() > a.sum() else 1.0 for a, b in R])
    x = cc.run(R, k, np.array([1.0, 1.0]))
    assert np.all(x < 1e-6)
