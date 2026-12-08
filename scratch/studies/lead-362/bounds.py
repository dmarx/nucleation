"""Numeric checks of the reusable-holdout bounds (LEAD-362).

Sources (read 2026-12-08):
  NeurIPS = Dwork et al., arXiv:1506.02629v2, Lemma 23, Lemma 24, Theorem 25
            (= Theorem 11 of the Science Supplementary Material, Theorem 9 of
            the NeurIPS 2015 proceedings).
  STOC    = Dwork et al., arXiv:1411.2664v3, Theorem 10, Lemmas 29-31.

Run:  python3 -I bounds.py          (prints the tables in results.txt)
Test: python3 -I -m pytest -q test_bounds.py
"""
import math

import numpy as np
from scipy import stats

# ---------------------------------------------------------------------------
# Theorem 25 (NeurIPS) / Theorem 11 (SM): the exact sufficient sample sizes.
# ---------------------------------------------------------------------------


def sigma_thm25(tau, beta, m):
    """Noise rate fixed by Theorem 25: sigma = tau / (96 ln(4m/beta))."""
    return tau / (96.0 * math.log(4.0 * m / beta))


def n0_lemma24(B, sigma, tau, beta):
    """Lemma 24: n0 = max{2B/(sigma tau), ln(6/beta)/tau^2}."""
    return max(2.0 * B / (sigma * tau), math.log(6.0 / beta) / tau ** 2)


def n1_lemma24(B, sigma, tau, beta):
    """Lemma 24: n1 = 80 sqrt(B ln(1/(tau beta))) / (tau sigma)."""
    return 80.0 * math.sqrt(B * math.log(1.0 / (tau * beta))) / (tau * sigma)


def n_thm25(B, m, tau, beta):
    """Theorem 25's condition: n >= min{n0, n1} at (tau/8, beta/(2m))."""
    s = sigma_thm25(tau, beta, m)
    a = n0_lemma24(B, s, tau / 8.0, beta / (2.0 * m))
    b = n1_lemma24(B, s, tau / 8.0, beta / (2.0 * m))
    return min(a, b), a, b


# The O(.) forms of the bound, as each text prints it (constants dropped).
def form_record(B, m, tau, beta):
    """The record (NOTE-848, LIT-964, THEORY-318, QUESTION-196):
    ln(m/beta)/tau^2 * min{B, sqrt(B ln(m/beta))/tau}."""
    L = math.log(m / beta)
    return L / tau ** 2 * min(B, math.sqrt(B * L) / tau)


def form_sm(B, m, tau, beta):
    """The SM, p.7: ln(m/beta)/tau^2 * min{B, sqrt(B ln(m/beta)/tau)}."""
    L = math.log(m / beta)
    return L / tau ** 2 * min(B, math.sqrt(B * L / tau))


def form_neurips(B, m, tau, beta):
    """NeurIPS arXiv v2 Thm 25 and proceedings Thm 9:
    ln(m/beta)/tau^2 * min{B, sqrt(B ln(ln(m/beta)/tau))}."""
    L = math.log(m / beta)
    return L / tau ** 2 * min(B, math.sqrt(B * math.log(L / tau)))


def form_derived(B, m, tau, beta):
    """What Lemma 24's n0, n1 give at (tau/8, beta/2m) with Thm 25's sigma:
    ln(m/beta)/tau^2 * min{B, sqrt(B ln(m/(tau beta)))}."""
    L = math.log(m / beta)
    return L / tau ** 2 * min(B, math.sqrt(B * math.log(m / (tau * beta))))


# ---------------------------------------------------------------------------
# Lemma 24's second route: Nissim-Stemmer (NeurIPS Thm 8) via Lemma 23.
# ---------------------------------------------------------------------------


def n_required_ns15(B, sigma, tau, beta):
    """n that the route in Lemma 24's proof actually needs:
    eps = sqrt(32 B ln(2/delta))/(sigma n) = tau/13,
    delta = beta tau / (26 ln(26/tau))."""
    delta = beta * tau / (26.0 * math.log(26.0 / tau))
    return 13.0 * math.sqrt(32.0 * B * math.log(2.0 / delta)) / (sigma * tau)


def ns15_side_condition(sigma, tau, beta):
    """NS15 (NeurIPS Thm 8) also requires n >= 2 ln(8/delta)/eps^2
    with eps = tau/13; Lemma 24 does not state it."""
    delta = beta * tau / (26.0 * math.log(26.0 / tau))
    eps = tau / 13.0
    return 2.0 * math.log(8.0 / delta) / eps ** 2


def tau_beta_threshold_for_80(tau):
    """Largest tau*beta for which 80 sqrt(B ln(1/(tau beta))) >=
    13 sqrt(32 B ln(2/delta)), i.e. for which the constant 80 suffices."""
    c = (13.0 ** 2 * 32.0) / 80.0 ** 2  # = 0.845
    # need ln(1/x) >= c (ln(1/x) + ln(52 ln(26/tau)))
    k = math.log(52.0 * math.log(26.0 / tau))
    lnx_inv = c * k / (1.0 - c)
    return math.exp(-lnx_inv)


# ---------------------------------------------------------------------------
# Theorem 25's noise bounds (eq. 5).
# ---------------------------------------------------------------------------


def laplace_tail(t, scale):
    """P[|Lap(scale)| >= t] = exp(-t/scale)."""
    return math.exp(-t / scale)


def noise_union(B, m, tau, beta):
    """Union bound over the noise events the proof of Thm 25 controls:
    m draws of eta ~ Lap(4 sigma) beyond tau/12, B+1 draws of
    gamma ~ Lap(2 sigma) beyond tau/24, B draws of xi ~ Lap(sigma) beyond
    tau/48. The proof claims beta/2 for the first term of eq. (4)."""
    s = sigma_thm25(tau, beta, m)
    pe = m * laplace_tail(tau / 12.0, 4 * s)
    pg = (B + 1) * laplace_tail(tau / 24.0, 2 * s)
    px = B * laplace_tail(tau / 48.0, s)
    return pe + pg + px


# ---------------------------------------------------------------------------
# STOC Theorem 10 via Lemma 31: the moment bound, before rescaling.
# ---------------------------------------------------------------------------


def binom_moment(n, p, k):
    """M_k[B(n,p)] = E[(X/n)^k], X ~ Bin(n, p), computed exactly."""
    x = np.arange(n + 1)
    logpmf = stats.binom.logpmf(x, n, p)
    with np.errstate(divide="ignore"):
        logv = k * (np.log(x) - math.log(n))
    logv[0] = -np.inf
    terms = logpmf + logv
    mx = np.max(terms)
    return float(math.exp(mx) * np.sum(np.exp(terms - mx)))


def lemma30_bound(n, p, k):
    """Lemma 30: M_k <= p^k + (k ln n + 1)(k/n)^k."""
    return p ** k + (k * math.log(n) + 1.0) * (k / n) ** k


def thm10_first_term(tau, beta, ell, n=None, exact=True):
    """First term of eq. (14) in Lemma 31 as used in Theorem 10's proof,
    before rescaling: eps = tau/2, p = tau*ell, k = ceil(4 ell ln(4/beta)),
    n = 12 ln(4/beta)/tau^2 (the theorem's minimum) unless given.
    Lemma 31 is invoked with beta/2, so it must be <= beta/2."""
    eps = tau / 2.0
    p = min(tau * ell, 1.0)
    k = math.ceil(4.0 * ell * math.log(4.0 / beta))
    if n is None:
        n = math.ceil(12.0 * math.log(4.0 / beta) / tau ** 2)
    mk = binom_moment(n, p, k) if exact else lemma30_bound(n, p, k)
    return math.exp(eps * k) * mk / (p + tau) ** k


def thm10_delta_term(tau, beta, ell):
    """The delta term in Theorem 10's proof:
    delta e^{(k-1) eps} 4L / (beta ((ell+1) tau)^k), with
    delta = exp(-2 ln(4/beta)/tau); the proof claims <= beta/4."""
    eps = tau / 2.0
    L = math.ceil(1.0 / tau)
    k = math.ceil(4.0 * ell * math.log(4.0 / beta))
    logd = -2.0 * math.log(4.0 / beta) / tau
    val = logd + (k - 1) * eps + math.log(4 * L / beta) - k * math.log((ell + 1) * tau)
    return math.exp(val)


# ---------------------------------------------------------------------------
# Practical scale: Thm 25's sufficient n against fresh data per query.
# ---------------------------------------------------------------------------


def n_fresh_per_query(m, tau, beta):
    """A fresh holdout of ln(2m/beta)/(2 tau^2) points for each of m queries
    (Hoeffding plus a union bound), the baseline the SM's section 4 compares."""
    return m * math.log(2.0 * m / beta) / (2.0 * tau ** 2)


def main():
    out = []
    p = out.append
    tau, beta = 0.05, 0.05
    p("Theorem 25 sufficient n (tau=0.05, beta=0.05) and the four O-forms")
    p("B m n_thm25 n0 n1 n/record n/sm n/neurips n/derived")
    for B in (10, 100, 1000):
        for m in (10 ** 3, 10 ** 6, 10 ** 9, 10 ** 12):
            if m < B:
                continue
            n, a, b = n_thm25(B, m, tau, beta)
            p(f"{B} {m:.0e} {n:.3e} {a:.3e} {b:.3e} "
              f"{n / form_record(B, m, tau, beta):.0f} "
              f"{n / form_sm(B, m, tau, beta):.0f} "
              f"{n / form_neurips(B, m, tau, beta):.0f} "
              f"{n / form_derived(B, m, tau, beta):.0f}")
    p("")
    p("n1 / form at B = 10^6, tau = 0.05, beta = 0.05, as m grows "
      "(bounded ratio: the O-form holds; growing ratio: it does not)")
    p("m n1/record n1/sm n1/neurips n1/derived")
    B = 10 ** 6
    for m in (10 ** 6, 10 ** 9, 10 ** 12, 10 ** 18, 10 ** 30, 10 ** 60):
        _, _, b = n_thm25(B, m, tau, beta)
        p(f"{m:.0e} {b / form_record(B, m, tau, beta):.0f} "
          f"{b / form_sm(B, m, tau, beta):.0f} "
          f"{b / form_neurips(B, m, tau, beta):.0f} "
          f"{b / form_derived(B, m, tau, beta):.0f}")
    p("")
    p("Lemma 24's constant 80: largest tau*beta for which it suffices")
    for t in (0.1, 0.01, 0.001):
        p(f"tau={t}: tau*beta <= {tau_beta_threshold_for_80(t):.2e}")
    p("In Theorem 25 Lemma 24 is applied at tau/8, beta/(2m); m needed "
      "for constant 80 at tau=beta=0.05:")
    t8 = tau / 8.0
    thr = tau_beta_threshold_for_80(t8)
    p(f"  m >= {t8 * beta / 2.0 / thr:.2e}")
    p("Ratio n_required(NS15 route)/n1 at Theorem 25's parameters:")
    for m in (10 ** 3, 10 ** 6, 10 ** 12):
        s = sigma_thm25(tau, beta, m)
        r = n_required_ns15(10, s, t8, beta / (2 * m)) / n1_lemma24(10, s, t8, beta / (2 * m))
        side = ns15_side_condition(s, t8, beta / (2 * m))
        p(f"  m={m:.0e}: ratio {r:.3f}; NS15 side condition n >= {side:.3e} "
          f"vs n1(B=1) {n1_lemma24(1, s, t8, beta / (2 * m)):.3e}")
    p("")
    p("Theorem 25 noise union (claimed <= beta/2 = 0.025):")
    for B, m in ((10, 10 ** 3), (1000, 10 ** 6)):
        p(f"  B={B}, m={m:.0e}: {noise_union(B, m, tau, beta):.3e}")
    p("")
    p("STOC Theorem 10 via Lemma 31, before rescaling (need first <= beta/2,"
      " delta term <= beta/4); n at the theorem's minimum")
    p("tau beta ell first_exact first_lemma30 delta_term")
    for t, bt in ((0.2, 0.1), (0.1, 0.05), (0.05, 0.01)):
        L = math.ceil(1.0 / t)
        for ell in sorted({1, 2, L // 2, L}):
            fe = thm10_first_term(t, bt, ell, exact=True)
            fl = thm10_first_term(t, bt, ell, exact=False)
            dt = thm10_delta_term(t, bt, ell)
            p(f"{t} {bt} {ell} {fe:.2e} {fl:.2e} {dt:.2e}")
    p("")
    p("STOC Lemma 30 (M_k <= p^k + (k ln n + 1)(k/n)^k) against the exact"
      " binomial moment and a Monte Carlo estimate (2e6 draws, seed 0)")
    p("n p k k/(np) exact MC lemma30 exact/lemma30")
    rng = np.random.default_rng(0)
    for n, pp, k in ((1107, 0.2, 15), (1107, 0.5, 15), (200, 0.05, 15),
                     (100, 0.5, 5), (50, 0.02, 40)):
        ex = binom_moment(n, pp, k)
        lb = lemma30_bound(n, pp, k)
        mc = float(np.mean((rng.binomial(n, pp, 2_000_000) / n) ** k))
        p(f"{n} {pp} {k} {k / (n * pp):.3f} {ex:.4e} {mc:.4e} {lb:.4e} "
          f"{ex / lb:.3f}")
    p("")
    p("Thm 25 sufficient n vs fresh data per query (tau=0.05, beta=0.05)")
    p("B m n_thm25 n_fresh ratio")
    for B in (1, 10, 100):
        for m in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 9):
            if m < B:
                continue
            n, _, _ = n_thm25(B, m, tau, beta)
            f = n_fresh_per_query(m, tau, beta)
            p(f"{B} {m:.0e} {n:.2e} {f:.2e} {n / f:.2f}")
    return "\n".join(out)


if __name__ == "__main__":
    print(main())
