---
number: 1859
status: Proposed
formerly:
- CLAIM-tmpz2mwg
title: 'Minimizing a resolution-weighted residual cost under a fixed budget allocates resolution in proportion to a power of the weight'
short_label: "Weight sets resolution"
statement: >-
  If a resource density ρ over a domain has fixed total B and the
  residual cost is ∫ a(x) ρ(x)^(−α) dx with a > 0 and α > 0, the
  allocation that minimizes it is ρ*(x) = B a(x)^(1/(α+1)) / ∫ a^(1/(α+1)),
  so the optimal allocation follows whatever the weight a encodes
  (frequency, local error, task sensitivity or prospective value), always
  less than proportionally; with a the density and α = 2 it is the
  high-resolution optimal point density of a scalar quantizer under
  squared error, proportional to the cube root of the density
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: a positive weight a and an α > 0 for which
  some allocation with the same total gives a smaller cost than
  ρ* = B a^(1/(α+1)) / ∫ a^(1/(α+1)).
tags:
- mathematical-statistics
- information-theory
- novelty-unchecked
date: '2026-12-05'
line:
- formal-apparatus
- learned-structure
grounds:
- LIT-3598
- THEORY-2542
summary: >-
  A8 §10 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), "a proposed generalization, not a claim that every listed
  technique optimizes precisely this functional", with its table of
  interpretations of a(x). The assistant checked the optimum numerically
  and the quantizer instance by Lloyd's algorithm. The wording is A's
  (ChatGPT, at A8 of the exchange "Universal Memory Schema Argument");
  adopting it is the owner's call.
---

# CLAIM-1859: Minimizing a resolution-weighted residual cost under a fixed budget allocates resolution in proportion to a power of the weight

## The result

A8 §10: with ∫_Ω ρ = B and J[ρ] = ∫_Ω a(x) ρ(x)^(−α) dx, "constrained
minimization gives" ρ*(x) = B a(x)^(1/(α+1)) / ∫_Ω a(u)^(1/(α+1)) du.
The stationarity condition αaρ^(−α−1) = λ gives it, and J is convex in
ρ, so it is the minimum. "Its significance is that the optimal allocation
depends upon what enters a(x)." A's table reads a(x) as probability
density (frequency-sensitive organization), local approximation error,
downstream task sensitivity, reconstructive computational cost, or
"Prospective capability value", giving development-sensitive
organization. A: "Nucleation's inquiry suggests generalizing the
coefficient beyond density or current error to include prospective
developmental value. That is potentially a distinctive contribution."

## The check

Run with python3 -I on 2026-12-05. The script is
`run_alloc.py`, short enough to give in outline.
(1) On a 40-point grid with a random positive weight, exponentiated-gradient
descent on the simplex was run to convergence. It agrees with the closed form
to within 7 × 10⁻¹⁶ (relative) for α = 0.5, 1, 2 and 4.
(2) Lloyd's algorithm with 128 levels on N(0, 1), converged to
10⁻¹¹. Over |x| < 2 the density of the levels, 1/(N Δq), divided by
f^(1/3)/∫f^(1/3), is 1.008 throughout (to three places): the cube-root law A
cites (α = 2), up to a constant the finite N leaves.

```python
# (1) a, alpha given; rho = B w / dx with w on the simplex
for _ in range(200000):
    g = -alpha*a*(B*w/dx)**(-alpha-1)
    w = w*np.exp(-0.05*g/np.max(np.abs(g))); w /= w.sum()
# (2) Lloyd: q <- E[X | X in cell of q], cells cut at midpoints
qn = (pdf(t[:-1]) - pdf(t[1:]))/(cdf(t[1:]) - cdf(t[:-1]))
```

## Notes and gaps

- **The allocation is sublinear in the weight.** It follows a^(1/(α+1)),
  not a. A region ten times as important gets 10^(1/3) ≈ 2.15 times the
  resolution at α = 2. A's table does not say so. The assistant's note.
- **Which technique is which instance.** Beyond the quantizer, A does
  not show any technique it lists optimizing this functional, and says
  so. In this model, Abramson's square-root law h ∝ f^(−1/2) for kernel
  bandwidths corresponds to ρ ∝ f^(1/2), that is a = f with α = 1.
  Abramson derived it from bias reduction, not from this functional. The
  assistant's observation, unexamined.
- **The development-sensitive row** needs a measure of prospective value
  to put in a(x). The record's candidate is coverage under a capability's
  own future ([CLAIM-1575](CLAIM-1575.md)). Nothing here says how to estimate it region
  by region.
- Novelty unchecked: the Lagrange calculation is standard in
  high-resolution quantization theory and mesh optimization.
