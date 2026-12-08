"""Recheck the CbD numbers of two works read for LEAD-182 (readings run of 2026-12-08).

1. Cervantes and Dzhafarov (2018), "Snow Queen" (LIT-3099): recompute the
   left-hand side of their Inequality 2 from the proportions of their Tables
   2 and 3, and rerun a percentile bootstrap from counts rebuilt from those
   proportions and their Table 1 sample sizes.
2. Bruza, Lee and Hoyte (2025), real and fake faces (LIT-3100): recompute
   each of the 20 "coins" of their Table 5 under the cyclic-system criterion
   (Kujala and Dzhafarov), with +/-1 coding, and check the verdict a second,
   independent way: a linear programme asking whether a CbD coupling
   (contexts as observed, every connection maximally coupled) exists.

Run from the repository root:

    python3 -I scratch/studies/lead-182/recheck_readings.py

Contents q0..q3, context k = (q_k, q_{k+1 mod 4}), cells (++, +-, -+, --),
as in cbd.py.
"""
from __future__ import annotations

import itertools
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cbd  # noqa: E402

# --- Snow Queen -----------------------------------------------------------
# q0 = alpha1 (Gerda +1 / Troll -1), q1 = beta1 (Beautiful +1 / Unattractive -1),
# q2 = alpha2 (Snow Queen +1 / Old Finn Woman -1), q3 = beta2 (Kind +1 / Evil -1).
# c0 = (alpha1, beta1) = their Context 1; c1 = (beta1, alpha2) = Context 3;
# c2 = (alpha2, beta2) = Context 4; c3 = (beta2, alpha1) = Context 2.
SNOW_CORRECT = np.array([
    [0.887, 0.000, 0.000, 0.113],   # Context 1: Gerda-Beautiful, Troll-Unattractive
    [0.837, 0.000, 0.000, 0.163],   # Context 3 as (beta1, alpha2)
    [0.000, 0.626, 0.374, 0.000],   # Context 4: SQ-Evil (+,-), OFW-Kind (-,+)
    [0.841, 0.000, 0.000, 0.159],   # Context 2 as (beta2, alpha1)
])
SNOW_ALL = np.array([
    [0.843, 0.020, 0.029, 0.107],   # Context 1 (alpha1, beta1)
    [0.769, 0.070, 0.011, 0.150],   # Context 3 as (beta1, alpha2): (B,OFW)=.070, (U,SQ)=.011
    [0.135, 0.536, 0.320, 0.009],   # Context 4 (alpha2, beta2)
    [0.797, 0.018, 0.035, 0.150],   # Context 2 as (beta2, alpha1): (Kind,Troll)=.018, (Evil,Gerda)=.035
])
# Table 1 sample sizes, reordered to c0..c3 = Contexts 1, 3, 4, 2.
SNOW_N_CORRECT = np.array([425, 410, 388, 429])
SNOW_N_ALL = np.array([447, 446, 453, 453])

# --- Faces: Table 5 of Bruza, Lee and Hoyte (p0..p3, their Delta, their CbD value)
FACES = [
    (1, .56, .46, .42, .46, .28, .72), (2, .62, .72, .60, .60, .24, .76),
    (3, .32, .30, .78, .72, .96, .04), (4, .32, .78, .36, .12, 1.32, -.32),
    (5, .76, .80, .38, .20, 1.20, -.20), (6, .64, .54, .36, .36, .56, .44),
    (7, .66, .30, .38, .64, .72, .28), (8, .76, .84, .55, .66, .58, .42),
    (9, .28, .58, .52, .30, .60, .40), (10, .50, .66, .30, .22, .88, .12),
    (11, .80, .62, .28, .22, 1.16, -.16), (12, .72, .74, .50, .54, .48, .52),
    (13, .16, .34, .26, .18, .36, .64), (14, .50, .32, .84, .66, 1.04, -.04),
    (15, .42, .48, .56, .44, .26, .74), (16, .48, .62, .36, .36, .52, .48),
    (17, .50, .26, .24, .42, .52, .48), (18, .40, .70, .54, .14, 1.12, -.12),
    (19, .40, .38, .76, .88, 1.00, 0.0), (20, .18, .22, .52, .50, .68, .32),
]


def faces_cells(p0: float, p1: float, p2: float, p3: float) -> np.ndarray:
    """Their Tables 1-4 as a cyclic system; +1 = 'judged fake'.

    q0 = F0, q1 = R1, q2 = F2, q3 = R3; c0 = (F0,R1), c1 = (R1,F2),
    c2 = (F2,R3), c3 = (R3,F0). Exactly one face of a pair is judged fake.
    """
    return np.array([
        [0, p0, 1 - p0, 0],        # C0: P(F0 fake, R1 real) = p0
        [0, 1 - p1, p1, 0],        # C1: P(R1 fake, F2 real) = 1 - p1
        [0, p2, 1 - p2, 0],        # C2: P(F2 fake, R3 real) = p2
        [0, 1 - p3, p3, 0],        # C3: P(R3 real, F0 fake) = p3
    ])


def their_faces_statistic(p0, p1, p2, p3) -> tuple[float, float]:
    """Their eq. (8) Delta (probability differences) and their eq. (4) value with s_odd = 3."""
    d = abs(p0 - p3) + abs(p0 - p1) + abs(p1 - p2) + abs(p2 - p3)
    return d, 3 - 2 - d


def cbd_coupling_exists(cells: np.ndarray) -> bool:
    """True iff a CbD coupling exists: noncontextual. Independent of the cyclic formula.

    Variables: R_q^c for the 8 (content, context) pairs; a joint distribution
    over 2^8 atoms must reproduce each context's 2x2 distribution and give
    each content's two variables their maximal probability of equality.
    """
    from scipy.optimize import linprog

    # variable index: (context k, position 0/1) -> content (k + position) % 4
    var = [(k, j) for k in range(4) for j in (0, 1)]
    atoms = list(itertools.product((1, -1), repeat=8))
    A, b = [], []
    order = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    for k in range(4):
        i0, i1 = var.index((k, 0)), var.index((k, 1))
        for cell, (x, y) in enumerate(order):
            A.append([1.0 if (a[i0] == x and a[i1] == y) else 0.0 for a in atoms])
            b.append(cells[k, cell])
    m_a, m_b, _ = cbd.moments(cells)
    for q in range(4):
        # content q: first variable of context q, second of context q-1
        i_first, i_second = var.index((q, 0)), var.index(((q - 1) % 4, 1))
        pa = (1 + m_a[q]) / 2
        pb = (1 + m_b[(q - 1) % 4]) / 2
        max_eq = 1 - abs(pa - pb)
        A.append([1.0 if a[i_first] == a[i_second] else 0.0 for a in atoms])
        b.append(max_eq)
    A.append([1.0] * len(atoms))
    b.append(1.0)
    res = linprog(np.zeros(len(atoms)), A_eq=np.array(A), b_eq=np.array(b),
                  bounds=[(0, None)] * len(atoms), method="highs")
    return res.status == 0


def snow_bootstrap(cells, n, B=200_000, seed=20261208):
    counts = np.rint(cells * n[:, None]).astype(int)
    rng = np.random.default_rng(seed)
    q = cbd.bootstrap_bounds(counts[None], rng, B, [0.00005, 0.99995])
    return counts, q[:, 0]


def main():
    out = {}
    for name, cells, n in (("snow_correct", SNOW_CORRECT, SNOW_N_CORRECT),
                           ("snow_all", SNOW_ALL, SNOW_N_ALL)):
        dc = float(cbd.delta_c(cells))
        counts, ci = snow_bootstrap(cells, n)
        out[name] = {"delta_c_from_table": round(dc, 4),
                     "rebuilt_counts": counts.tolist(),
                     "bootstrap_99_99": [round(float(x), 3) for x in ci],
                     "lp_coupling_exists": cbd_coupling_exists(cells)}
    faces = []
    for coin, p0, p1, p2, p3, their_d, their_v in FACES:
        cells = faces_cells(p0, p1, p2, p3)
        e, delta = cbd.system_moments(cells)
        d_prob, v = their_faces_statistic(p0, p1, p2, p3)
        faces.append({
            "coin": coin,
            "their_delta": their_d, "their_value": their_v,
            "their_delta_recomputed": round(d_prob, 2),
            "correlations": [round(float(x), 3) for x in e],
            "s_odd": round(float((e[None, :] * cbd.ODD_SIGNS).sum(-1).max()), 3),
            "delta_pm1": round(float(delta), 3),
            "delta_c": round(float(cbd.delta_c(cells)), 3),
            "lp_coupling_exists": cbd_coupling_exists(cells),
        })
    out["faces"] = faces
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
