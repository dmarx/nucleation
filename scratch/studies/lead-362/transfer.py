"""LEAD-362, second run (2026-12-09): arithmetic on Nissim and Stemmer's
approximate-privacy transfer theorem and on its use in Thresholdout.

Sources (read 2026-12-09):
  NS15    = Nissim and Stemmer, arXiv:1504.05800v1 (22 Apr 2015; v2 of
            10 Nov 2015 is a withdrawal notice), Theorem 1.2 = Theorem 3.1,
            Lemma 3.3, Claim 3.4, Lemma 3.5.
  NeurIPS = Dwork et al., arXiv:1506.02629v2, Theorem 8 (NS15 as they
            state it), Lemma 23, Lemma 24, Theorem 25.

Run:  python3 -I transfer.py > transfer_results.txt
Test: python3 -I -m pytest -q -p no:cacheprovider test_transfer.py
"""
import math

import numpy as np

# ---------------------------------------------------------------------------
# NS15 Lemma 3.5: the probability budget of its proof.
# ---------------------------------------------------------------------------


def ns_confidence(eps, delta):
    """One tail of NS15 Theorem 3.1: (delta/eps) ln(2/eps)."""
    return delta / eps * math.log(2.0 / eps)


def ns_min_n(eps, delta):
    """NS15's sample-size condition n >= (2/eps^2) ln(8/delta)."""
    return 2.0 / eps ** 2 * math.log(8.0 / delta)


def lemma35_terms(eps, delta, n=None):
    """Failure probabilities in the proof of NS15 Lemma 3.5, with the
    number of copies ell = ceil(eps/delta) (the paper writes ell = eps/delta)
    and n at its minimum unless given.

    no_bad  : P[no copy overfits by 13 eps] <= exp(-p ell), p the assumed
              overfitting probability (delta/eps) ln(2/eps); needs <= eps/2.
    hoeff   : P[some |h_i(T) - h_i(D)| > eps] <= 2 ell exp(-2 eps^2 n);
              needs <= eps/4.
    expmech : P[exponential mechanism loses more than eps n]
              <= ell exp(-eps^2 n / 2) (Proposition 2.2, |F| = ell,
              sensitivity 1, privacy eps); needs <= eps/4.
    margin  : 10 eps - ((ell + 1) delta + 8 eps): Claim 3.4 applied to
              algorithm B, which is (2 eps, delta)-private on ell + 1
              databases, needs B's output to exceed h(D) + (ell+1) delta
              + 4 (2 eps); the proof delivers h_i(S_i) > 10 eps + h_i(D).
    total   : no_bad + hoeff + expmech; Claim 3.4 at privacy 2 eps is
              contradicted if B succeeds with probability > 1 - 2 eps.
    """
    if n is None:
        n = ns_min_n(eps, delta)
    ell = math.ceil(eps / delta)
    p = ns_confidence(eps, delta)
    no_bad = math.exp(-p * ell)
    hoeff = 2.0 * ell * math.exp(-2.0 * eps ** 2 * n)
    expmech = ell * math.exp(-eps ** 2 * n / 2.0)
    margin = 10.0 * eps - ((ell + 1) * delta + 8.0 * eps)
    return dict(ell=ell, no_bad=no_bad, hoeff=hoeff, expmech=expmech,
                total=no_bad + hoeff + expmech, margin=margin)


def lemma35_holds(eps, delta):
    """All the proof's conditions at (eps, delta), at the minimum n."""
    t = lemma35_terms(eps, delta)
    return (t["no_bad"] <= eps / 2.0 * (1 + 1e-12)
            and t["hoeff"] <= eps / 4.0 * (1 + 1e-12)
            and t["expmech"] <= eps / 4.0 * (1 + 1e-12)
            and t["total"] < 2.0 * eps
            and t["margin"] > 0.0)


def claim34_step(eps, ell_delta):
    """Claim 3.4's last step: (1 - eps)(l d + 4 eps) - eps >= l d + 2 eps,
    returned as the difference; it is >= 0 iff l d + 4 eps <= 1."""
    return (1.0 - eps) * (ell_delta + 4.0 * eps) - eps - (ell_delta + 2.0 * eps)


def lemma33_step_ok(eps):
    """Lemma 3.3's last step, e^eps E[h(D)] <= 2 eps + E[h(D)] for any
    E[h(D)] in [0, 1], i.e. e^eps - 1 <= 2 eps."""
    return math.exp(eps) - 1.0 <= 2.0 * eps


def nontrivial_delta_max(eps):
    """Largest delta at which the two-sided bound (2 delta/eps) ln(2/eps)
    is below 1; above it Theorem 3.1 says nothing."""
    return eps / (2.0 * math.log(2.0 / eps))


def remark32_confidence(alpha, beta):
    """NS15 Remark 3.2 sets eps = alpha/13 and delta = alpha beta /
    (26 ln(12/alpha)); Theorem 3.1 then gives the two-sided confidence
    (2 delta/eps) ln(2/eps) = beta ln(26/alpha)/ln(12/alpha), not beta."""
    eps = alpha / 13.0
    delta = alpha * beta / (26.0 * math.log(12.0 / alpha))
    return 2.0 * ns_confidence(eps, delta)


def remark32_n_ok(alpha, beta):
    """Remark 3.2's n >= (676/alpha^2) ln(74/(alpha beta)) covers Theorem
    3.1's n >= (2/eps^2) ln(8/delta) at its eps and delta."""
    eps = alpha / 13.0
    delta = alpha * beta / (26.0 * math.log(12.0 / alpha))
    return 676.0 / alpha ** 2 * math.log(74.0 / (alpha * beta)) >= ns_min_n(eps, delta)


# ---------------------------------------------------------------------------
# NeurIPS Lemma 24: the route through Theorem 8 (NS15).
# ---------------------------------------------------------------------------


def lemma24_ns_params(tau, beta):
    """Lemma 24's choice: eps = tau/13, delta = beta tau / (26 ln(26/tau))."""
    return tau / 13.0, beta * tau / (26.0 * math.log(26.0 / tau))


def lemma23_eps(B, sigma, n, delta):
    """Lemma 23's approximate guarantee: eps = sqrt(32 B ln(2/delta))/(sigma n)."""
    return math.sqrt(32.0 * B * math.log(2.0 / delta)) / (sigma * n)


def ns_route_required_n(B, sigma, tau, beta):
    """The n the NS route of Lemma 24 needs: Lemma 23's eps at most tau/13
    (n_priv), and Theorem 8's side condition n >= 2 ln(8/delta)/eps^2
    (n_side), which Lemma 24 does not state."""
    eps, delta = lemma24_ns_params(tau, beta)
    n_priv = 13.0 * math.sqrt(32.0 * B * math.log(2.0 / delta)) / (sigma * tau)
    n_side = ns_min_n(eps, delta)
    return n_priv, n_side


def thm25_route_check(B, m, tau, beta):
    """At Theorem 25's parameters (Lemma 24 at tau/8, beta/(2m), with
    sigma = tau/(96 ln(4m/beta))): n0, n1, and what the NS route needs.
    gap > 1 means the stated n = min{n0, n1} is covered by neither route
    as written: the factor by which it falls short."""
    sigma = tau / (96.0 * math.log(4.0 * m / beta))
    t, b = tau / 8.0, beta / (2.0 * m)
    n0 = max(2.0 * B / (sigma * t), math.log(6.0 / b) / t ** 2)
    n1 = 80.0 * math.sqrt(B * math.log(1.0 / (t * b))) / (t * sigma)
    n_priv, n_side = ns_route_required_n(B, sigma, t, b)
    need_ns = max(n_priv, n_side)
    stated = min(n0, n1)
    covered = min(n0, need_ns)  # smallest n either route actually covers
    return dict(n0=n0, n1=n1, n_priv=n_priv, n_side=n_side,
                stated=stated, covered=covered, gap=covered / stated)


# ---------------------------------------------------------------------------
# Tables.
# ---------------------------------------------------------------------------


def main():
    out = []
    p = out.append

    p("1. NS15 Lemma 3.5's probability budget at the minimum n, ell = ceil(eps/delta)")
    p(f"{'eps':>9} {'delta':>9} {'ell':>9} {'no_bad/eps':>11} {'hoeff/eps':>10} "
      f"{'expm/eps':>9} {'total/eps':>10} {'margin/eps':>11}")
    for eps in (0.0769, 0.05, 0.01, 1e-3):
        dmax = nontrivial_delta_max(eps)
        for delta in (dmax, dmax / 10, 1e-6, 1e-12):
            if delta > dmax:
                continue
            t = lemma35_terms(eps, delta)
            p(f"{eps:9.4g} {delta:9.3g} {t['ell']:9.3g} {t['no_bad']/eps:11.4f} "
              f"{t['hoeff']/eps:10.3g} {t['expmech']/eps:9.4f} "
              f"{t['total']/eps:10.4f} {t['margin']/eps:11.4f}")
    grid_fail = 0
    count = 0
    for eps in np.geomspace(1e-5, 1.0 / 13.0, 60):
        dmax = nontrivial_delta_max(eps)
        for delta in np.geomspace(dmax * 1e-15, dmax, 60):
            count += 1
            grid_fail += not lemma35_holds(float(eps), float(delta))
    p(f"grid: {count} (eps, delta) pairs, eps in [1e-5, 1/13], delta up to the "
      f"nontrivial limit; conditions failing at {grid_fail}")
    p("")

    p("1b. NS15 Remark 3.2: the confidence its delta actually gives, over beta")
    for alpha in (0.5, 0.1, 0.01, 1e-4):
        p(f"alpha={alpha:g}: {remark32_confidence(alpha, 0.01) / 0.01:.4f}  "
          f"(n condition covers Theorem 3.1's: {remark32_n_ok(alpha, 0.01)})")
    p("")

    p("2. Lemma 24's NS parameters reproduce beta exactly")
    for tau, beta in ((0.1, 0.05), (0.01, 1e-6), (0.00625, 2.5e-5)):
        eps, delta = lemma24_ns_params(tau, beta)
        p(f"tau={tau:g} beta={beta:g}: 13 eps={13*eps:.6g}  "
          f"(2 delta/eps) ln(2/eps)={2*ns_confidence(eps, delta):.6g}")
    p("")

    p("3. Theorem 25: stated n = min{n0, n1} against what the routes need")
    p(f"{'tau':>6} {'beta':>6} {'B':>8} {'m':>8} {'n0':>10} {'n1':>10} "
      f"{'n_priv':>10} {'n_side':>10} {'gap':>7}")
    for tau, beta in ((0.05, 0.05), (0.1, 0.1), (0.01, 0.01)):
        for B in (1, 10, 100, 1000, 10 ** 4, 10 ** 6):
            for m in (B, 10 ** 3 * B, 10 ** 6 * B):
                r = thm25_route_check(B, m, tau, beta)
                p(f"{tau:6g} {beta:6g} {B:8.0e} {m:8.0e} {r['n0']:10.3e} "
                  f"{r['n1']:10.3e} {r['n_priv']:10.3e} {r['n_side']:10.3e} "
                  f"{r['gap']:7.4f}")
    s = grid_summary()
    p("grid tau in [1e-4, 0.999], beta in [1e-9, 0.999], B = 1 .. 1e12, "
      "m/B in {1, 10, 1e3, 1e6, 1e12}:")
    p(f"  largest shortfall factor of the stated n: {s['worst_gap']:.4f} "
      f"at (tau, beta, B, m) = {s['worst_gap_at']}")
    p(f"  smallest B with any shortfall: {s['min_B_short']:.0e}")
    p(f"  constant that n1 needs in place of 80 wherever n1 < n0: "
      f"{s['const_needed']:.2f} at {s['const_at']}")
    p(f"  largest n_side/n_priv (side condition binding when > 1): "
      f"{s['side_ratio']:.3f} at {s['side_at']}; shortfall there: none "
      f"(n0 < n1)" if s['side_binding_short'] == 0 else
      f"  side condition causes shortfall at {s['side_binding_short']} points")
    return "\n".join(out)


def grid_summary():
    """Scan Theorem 25's parameter range for where its stated n falls
    short of what Lemma 24's two routes actually cover."""
    worst, worst_at = 1.0, None
    const, const_at = 0.0, None
    side, side_at = 0.0, None
    min_b = None
    side_short = 0
    for tau in np.geomspace(1e-4, 0.999, 40):
        for beta in np.geomspace(1e-9, 0.999, 40):
            for B in [10 ** k for k in range(13)]:
                for mf in (1, 10, 10 ** 3, 10 ** 6, 10 ** 12):
                    at = (round(float(tau), 4), round(float(beta), 4), B, B * mf)
                    r = thm25_route_check(B, B * mf, float(tau), float(beta))
                    if r["gap"] > worst:
                        worst, worst_at = r["gap"], at
                    if r["gap"] > 1 + 1e-12:
                        min_b = B if min_b is None else min(min_b, B)
                        if r["n_side"] > r["n_priv"]:
                            side_short += 1
                    if r["n1"] < r["n0"]:
                        c = 80.0 * max(r["n_priv"], r["n_side"]) / r["n1"]
                        if c > const:
                            const, const_at = c, at
                    if r["n_side"] / r["n_priv"] > side:
                        side, side_at = r["n_side"] / r["n_priv"], at
    return dict(worst_gap=worst, worst_gap_at=worst_at, min_B_short=min_b,
                const_needed=const, const_at=const_at, side_ratio=side,
                side_at=side_at, side_binding_short=side_short)


if __name__ == "__main__":
    print(main())
