"""LEAD-399: check the siphon and RAF correspondences for CLAIM-516's model.

CLAIM-516's model: capacities c_i >= 0 with dc_i/dt = P_i(c) - d_i c_i, P_i
depending only on c_i's parents in a production graph and vanishing as they
do; no basal production. Written as a reaction network:

  - production, "or" semantics: one catalytic reaction per edge j -> i,
    C_j -> C_j + C_i, so P_i = sum_j k_ji c_j vanishes only when every parent
    does (CLAIM-516's hypothesis read literally);
  - production, "and" semantics: one reaction per capacity with parents,
    sum_j C_j -> sum_j C_j + C_i, vanishing when any parent does;
  - decay: C_i -> 0; optional crowding 2 C_i -> C_i, which bounds solutions.

Checks (each over random graphs):
  1. Siphons (Angeli, De Leenheer and Sontag, Def. 3.3) under "or" are exactly
     the nonempty ancestor-closed sets; under "and" every ancestor-closed set
     is a siphon, and some siphons are not ancestor-closed.
  2. No P-semiflow exists, so ADS Theorem 2's hypotheses never hold.
  3. Every nonempty set is critical and drainable (Deshpande and
     Gopalkrishnan, Def. 3.1); a minimal siphon is self-replicable iff it
     contains a production cycle (a self-loop included).
  4. Mass-action runs: acyclic graphs go extinct; at every end state the set
     of vanished capacities is a siphon (ADS Prop. 5.4); a cyclic graph
     persists or not with the production rate (cycle necessary, not
     sufficient).
  5. The RAF algorithm (Hordijk 2023, Algorithm 1) on the translated
     catalytic reaction system F -> C_i, catalysed by C_i's parents, returns
     exactly the capacities with a cycle among their ancestors (self
     included), the set CLAIM-516 does not rule out.

Run: python3 -I crn_check.py  (writes crn_check_results.json beside it)
"""
from __future__ import annotations

import itertools
import json
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linprog

# ---------------------------------------------------------------- graphs


def random_graph(n, p, rng, allow_self=True):
    """Adjacency A[j, i] = 1 when j produces i (j is a parent of i)."""
    A = (rng.random((n, n)) < p).astype(int)
    if not allow_self:
        np.fill_diagonal(A, 0)
    return A


def random_dag(n, p, rng):
    A = np.triu((rng.random((n, n)) < p).astype(int), k=1)
    perm = rng.permutation(n)
    return A[np.ix_(perm, perm)]


def parents(A, i):
    return set(np.nonzero(A[:, i])[0].tolist())


def ancestors(A, i):
    """Ancestors of i, i itself included."""
    seen, stack = {i}, [i]
    while stack:
        k = stack.pop()
        for j in parents(A, k):
            if j not in seen:
                seen.add(j)
                stack.append(j)
    return seen


def on_cycle(A, i):
    """True when i lies on a directed cycle (a self-loop counts)."""
    if A[i, i]:
        return True
    return any(i in ancestors(A, j) for j in parents(A, i))


def has_cycle_ancestor(A, i):
    return any(on_cycle(A, j) for j in ancestors(A, i))


def ancestor_closed(A, Z):
    return all(parents(A, i) <= Z for i in Z)


def contains_cycle(A, Z):
    """True when the subgraph induced on Z has a directed cycle."""
    Z = set(Z)
    sub = A[np.ix_(sorted(Z), sorted(Z))]
    return any(on_cycle(sub, k) for k in range(len(Z)))


# ---------------------------------------------------------------- networks


def build_crn(A, semantics="or", crowding=False):
    """Reactions as (reactant vector, product vector) over n species."""
    n = A.shape[0]
    R = []
    if semantics == "or":
        for j in range(n):
            for i in range(n):
                if A[j, i]:
                    a = np.zeros(n); a[j] = 1
                    b = a.copy(); b[i] += 1
                    R.append((a, b))
    elif semantics == "and":
        for i in range(n):
            ps = parents(A, i)
            if ps:
                a = np.zeros(n); a[list(ps)] = 1
                b = a.copy(); b[i] += 1
                R.append((a, b))
    else:
        raise ValueError(semantics)
    for i in range(n):
        a = np.zeros(n); a[i] = 1
        R.append((a, np.zeros(n)))
        if crowding:
            a2 = np.zeros(n); a2[i] = 2
            R.append((a2, a.copy()))
    return R


def stoich(R):
    """Gamma, species by reactions."""
    return np.array([b - a for a, b in R]).T


def is_siphon(R, Z):
    """ADS Def. 3.3 / DG Def. 3.1: every reaction producing a member of Z
    has a reactant in Z."""
    Z = list(Z)
    for a, b in R:
        if np.any(b[Z] > 0) and not np.any(a[Z] > 0):
            return False
    return True


def siphons(R, n):
    out = []
    for r in range(1, n + 1):
        for Z in itertools.combinations(range(n), r):
            if is_siphon(R, Z):
                out.append(frozenset(Z))
    return out


def minimal(sets):
    return [s for s in sets if not any(t < s for t in sets)]


def p_semiflow_exists(G):
    """Is there c >= 0, c != 0, with c Gamma = 0 (ADS Def. 3.1)?"""
    n = G.shape[0]
    res = linprog(np.zeros(n), A_eq=np.vstack([G.T, np.ones((1, n))]),
                  b_eq=np.r_[np.zeros(G.shape[1]), 1.0], bounds=[(0, None)] * n,
                  method="highs")
    return res.status == 0


def critical(G, T):
    """DG Def. 3.1.2: no positive conservation law with support in T."""
    T = list(T)
    sub = G[T, :]
    m = len(T)
    res = linprog(np.zeros(m), A_eq=np.vstack([sub.T, np.ones((1, m))]),
                  b_eq=np.r_[np.zeros(G.shape[1]), 1.0], bounds=[(0, None)] * m,
                  method="highs")
    return res.status != 0


def _cone_hits(G, T, sign):
    """Is there b >= 0 with sign * (Gamma b)_i >= 1 for every i in T?
    With dilutions any such combination is a reaction pathway (DG Sec. 5)."""
    T = list(T)
    sub = G[T, :]
    res = linprog(np.zeros(G.shape[1]), A_ub=-sign * sub, b_ub=-np.ones(len(T)),
                  bounds=[(0, None)] * G.shape[1], method="highs")
    return res.status == 0


def self_replicable(G, T):
    return _cone_hits(G, T, +1)


def drainable(G, T):
    return _cone_hits(G, T, -1)


# ---------------------------------------------------------------- dynamics


def mass_action_rhs(R, k):
    reactants = np.array([a for a, _ in R])
    G = stoich(R)

    def f(_t, x):
        x = np.maximum(x, 0.0)
        rates = k * np.prod(np.power(x[None, :], reactants), axis=1)
        return G @ rates
    return f


def run(R, k, x0, T=400.0):
    sol = solve_ivp(mass_action_rhs(R, k), (0, T), x0, method="LSODA",
                    rtol=1e-8, atol=1e-12)
    return sol.y[:, -1]


def rates_for(R, A, rng, prod_scale):
    """Production rates scaled by prod_scale, decay 1, crowding 1."""
    k = np.empty(len(R))
    for idx, (a, b) in enumerate(R):
        k[idx] = prod_scale * rng.uniform(0.5, 1.5) if b.sum() > a.sum() else 1.0
    return k


# ---------------------------------------------------------------- RAF


def closure(food, reactions):
    """Hordijk 2023, Algorithm 2."""
    W = set(food)
    change = True
    while change:
        change = False
        for A_, B_ in reactions:
            if A_ <= W and not B_ <= W:
                W |= B_
                change = True
    return W


def max_raf(food, reactions, catalysts):
    """Hordijk 2023, Algorithm 1. reactions: dict name -> (A, B);
    catalysts: dict name -> set of catalyst molecules."""
    Rp = dict(reactions)
    change = True
    while change:
        change = False
        cl = closure(food, Rp.values())
        for r in list(Rp):
            A_, _ = Rp[r]
            if not (catalysts.get(r, set()) & cl) or not A_ <= cl:
                del Rp[r]
                change = True
    return set(Rp)


def crs_from_graph(A):
    """Capacity i made from food 'f' by reaction 'r<i>', catalysed by i's
    parents."""
    n = A.shape[0]
    reactions = {f"r{i}": (frozenset({"f"}), frozenset({f"c{i}"})) for i in range(n)}
    catalysts = {f"r{i}": {f"c{j}" for j in parents(A, i)} for i in range(n)}
    return {"f"}, reactions, catalysts


# ---------------------------------------------------------------- main


def main(out_path, seed=399, n_graphs=300):
    rng = np.random.default_rng(seed)
    res = {"seed": seed, "n_graphs": n_graphs}

    # 1-3: structure
    or_match = and_superset = and_strict_examples = 0
    no_semiflow = all_critical_drainable = minimal_selfrep_iff_cycle = 0
    raf_match = 0
    for _ in range(n_graphs):
        n = int(rng.integers(2, 8))
        A = random_graph(n, rng.uniform(0.1, 0.5), rng)
        ac = {frozenset(Z) for r in range(1, n + 1)
              for Z in itertools.combinations(range(n), r)
              if ancestor_closed(A, set(Z))}
        R_or = build_crn(A, "or")
        S_or = set(siphons(R_or, n))
        or_match += S_or == ac
        R_and = build_crn(A, "and")
        S_and = set(siphons(R_and, n))
        and_superset += ac <= S_and
        and_strict_examples += bool(S_and - ac)
        G = stoich(R_or)
        no_semiflow += not p_semiflow_exists(G)
        all_critical_drainable += all(critical(G, Z) and drainable(G, Z) for Z in S_or)
        ok = True
        for Z in minimal(list(S_or)):
            ok &= self_replicable(G, Z) == contains_cycle(A, Z)
        minimal_selfrep_iff_cycle += ok
        food, reactions, cats = crs_from_graph(A)
        raf = max_raf(food, reactions, cats)
        expect = {f"r{i}" for i in range(n) if has_cycle_ancestor(A, i)}
        raf_match += raf == expect
    res.update(siphons_or_equal_ancestor_closed=or_match,
               siphons_and_contain_ancestor_closed=and_superset,
               and_graphs_with_siphon_not_ancestor_closed=and_strict_examples,
               no_p_semiflow=no_semiflow,
               every_siphon_critical_and_drainable=all_critical_drainable,
               minimal_siphon_selfreplicable_iff_cycle=minimal_selfrep_iff_cycle,
               maxraf_equals_cycle_ancestry=raf_match)

    # 4: dynamics
    n_dyn = 60
    dag_extinct = zero_sets_are_siphons = 0
    for _ in range(n_dyn):
        n = int(rng.integers(2, 6))
        A = random_dag(n, 0.6, rng)
        R = build_crn(A, "or", crowding=True)
        x = run(R, rates_for(R, A, rng, 5.0), rng.uniform(0.5, 2.0, n))
        dag_extinct += bool(np.all(x < 1e-6))
    for _ in range(n_dyn):
        n = int(rng.integers(2, 6))
        A = random_graph(n, 0.4, rng)
        R = build_crn(A, "or", crowding=True)
        x = run(R, rates_for(R, A, rng, rng.uniform(0.2, 3.0)),
                rng.uniform(0.5, 2.0, n))
        Z = [i for i in range(n) if x[i] < 1e-6]
        zero_sets_are_siphons += (not Z) or is_siphon(R, Z)
    res.update(dynamics_runs=n_dyn, dag_all_extinct=dag_extinct,
               cyclic_zero_sets_are_siphons=zero_sets_are_siphons)

    # cycle necessary and not sufficient: two-cycle a <-> b, threshold in k
    A2 = np.array([[0, 1], [1, 0]])
    R2 = build_crn(A2, "or", crowding=True)
    sweep = []
    for scale in [0.5, 0.9, 1.1, 2.0]:
        k = np.array([scale if b.sum() > a.sum() else 1.0 for a, b in R2])
        x = run(R2, k, np.array([1.0, 1.0]), T=800.0)
        sweep.append({"production_rate": scale, "final": x.round(6).tolist()})
    res["two_cycle_sweep"] = sweep

    # RAF examples
    self_loop = max_raf({"f"}, {"r": (frozenset({"f"}), frozenset({"p"}))},
                        {"r": {"p"}})
    food_catalysed = max_raf({"f"}, {"r": (frozenset({"f"}), frozenset({"p"}))},
                             {"r": {"f"}})
    res["raf_single_self_catalysed_reaction"] = sorted(self_loop)
    res["raf_food_catalysed_reaction"] = sorted(food_catalysed)

    with open(out_path, "w") as fh:
        json.dump(res, fh, indent=1)
    return res


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "crn_check_results.json")
    print(json.dumps(main(out), indent=1))
