---
number: 2024
status: Active
formerly:
- CLAIM-tmpnshue
title: "In two processes that promote each other's production, a transient seed leaves a maintained organization only when mutual promotion exceeds twice the turnover and the seed carries both past an unstable threshold"
short_label: "Seeding mutual promotion"
statement: >-
  In the model ẋ = s_x + k y²/(1+y²) − d x, ẏ = s_y + k x²/(1+x²) − d y,
  with sources s_x, s_y that seed the processes and are then withdrawn,
  a maintained positive state exists after withdrawal only when k ≥ 2d,
  at x = y = (k ± √(k² − 4d²))/2d, and for k > 2d the upper equilibrium
  is stable, the lower a saddle and the empty state stable, so a seed
  leaves a maintained organization only by carrying the pair across the
  saddle's threshold, a briefer or one-sided seed needing more; lowering
  k below 2d after establishment collapses it; so the conditions that form
  the organization and those that sustain it differ, and neither follows
  from calling the result an individual
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or in the run below, for this model as A27
  §3 states it. Not defeated by a richer model: the claim is about this
  one.
tags:
- mathematics
- complex-systems
- individuation
date: '2026-12-14'
line:
- transient-support
- formal-apparatus
complements:
- CLAIM-1310
uses:
- TERM-100
summary: >-
  A27 §3 of the exchange "Wars of the Roses" (ChatGPT, 2026-12-14), a model
  A "constructed to illustrate the distinction" between precariousness and
  formation, answering the owner's U21. The equilibria, their stability,
  the seed threshold and its dependence on the seed's duration and
  symmetry, and the collapse when k falls were checked by script (python3
  -I); the stability analysis, the threshold's dependence and the
  asymmetric seed are the assistant's additions (Claude, in this session).
  The wording is A's (ChatGPT, at A27 of the exchange "Wars of the
  Roses").
---

<!-- pattern-ok-file: retired-citations DISTINCTION-020 — Proposed; the record's split of how a structure is kept in being, used to place the model -->

# CLAIM-2024: In two processes that promote each other's production, a transient seed leaves a maintained organization only when mutual promotion exceeds twice the turnover and the seed carries both past an unstable threshold

## The claim

A27 §3: "Suppose two processes have concentrations \(x\) and \(y\),
experience turnover at rate \(d\), and promote one another's production
with strength \(k\)", with external sources that "can temporarily
establish the processes and then be withdrawn." After withdrawal, "a
positive symmetric equilibrium requires x=y=\frac{k\pm\sqrt{k^2-4d^2}}{2d}.
A stable positive branch exists for \(k>2d\), but its existence does not
guarantee that the organization will reach it." What A takes from it: "A
condition under which self-maintenance becomes possible. A threshold
separating formation from failure. A distinction between formative and
sustaining conditions. A mechanism of collapse when mutual support is
weakened. None of these follows definitionally from calling the resulting
organization an individual." And: "Precariousness characterizes the
resulting organization. Nucleation explains how such an organization
becomes realizable."

## Derivation

With the sources off, an equilibrium has x = (k/d) g(y), y = (k/d) g(x),
g(u) = u²/(1+u²). On the diagonal, x ≠ 0 gives d x² − k x + d = 0, A's
roots, real iff k ≥ 2d. The Jacobian is [[−d, k g′(y)], [k g′(x), −d]],
g′(u) = 2u/(1+u²)², with eigenvalues −d ± k √(g′(x) g′(y)). At the
origin both are −d: the empty state is stable. A scan of the fixed points
of x ↦ (k/d) g((k/d) g(x)) finds no equilibria off the diagonal for k/d
from 2.5 to 20, so the three are all there are.

## The run

Script (python3 -I), Euler steps of 0.025 as in A's widget, seeds on for
t < T_seed, d = 1 unless stated:

```python
def f(x,y,k,d,sx=0.0,sy=0.0):
    return sx + k*y*y/(1+y*y) - d*x, sy + k*x*x/(1+x*x) - d*y
def run(k,d,sx,sy,T_seed=2.0,T=30.0,dt=0.025,x0=0.0,y0=0.0):
    x,y=x0,y0
    for i in range(int(round(T/dt))):
        s=1.0 if i*dt<T_seed else 0.0
        fx,fy=f(x,y,k,d,s*sx,s*sy); x+=dt*fx; y+=dt*fy
    return x,y
# thresholds by bisection on seed strength, "maintained" = x > 1 at T_seed+60
```

| k, d | equilibria (x = y) | eigenvalues |
|---|---|---|
| 1.5, 1 | 0 only | (−1, −1) |
| 2.0, 1 | 0; 1 (double) | (−2, 0) at the fold |
| 2.5, 1 | 0; 0.5; 2.0 | (−2.6, 0.6) saddle; (−1.4, −0.6) stable |
| 3.0, 1 | 0; 0.382; 2.618 | (−2.745, 0.745); (−1.255, −0.745) |
| 5.0, 2 | 0; 0.5; 2.0 | (−5.2, 1.2); (−2.8, −1.2) |

Residuals at each equilibrium ≤ 1.1e−16.

- A's widget (symmetric seed for t < 2, x at t = 30): k = 1.5 and 1.9,
  0 for every seed from 0.1 to 2; k = 2.5, 0 for seeds 0.1 to 0.3 and
  2.0000 for 0.5 to 2; k = 3, 2.618 from seed 0.3. At k = 2 a seed of 1
  leaves x = 1.067 at t = 30, still creeping toward the fold point 1.
- Threshold at k = 2.5: symmetric seed strength 1.069, 0.570, 0.322,
  0.200, 0.143 for durations 0.5, 1, 2, 4, 8. A seed on x alone for
  t < 2 needs 0.600.
- Collapse: started at (2, 2), with k lowered to 1.9 the pair goes to
  0.00000 by t = 60; with k = 2.1 it settles at 1.37016, the upper
  equilibrium 1.3702.

Every number A gives checks. What A left out and the run adds: the lower
branch is a saddle, so in two dimensions the threshold is its stable
manifold, not a level, and a one-sided seed must be stronger than a
symmetric one; a briefer seed must be stronger, as in [CLAIM-1310](CLAIM-1310.md).

## Relation to the record

A27: "This is closely related to Nucleation's existing seeded-fold model
in [CLAIM-1310](CLAIM-1310.md)." It is the same lesson in a different architecture.
[CLAIM-1310](CLAIM-1310.md)'s model is one variable whose upkeep depends on its own level,
[DISTINCTION-020](../distinctions.d/DISTINCTION-020.md)'s self-maintaining structure; here two processes each
produce the other, its organizationally closed one. The formation and
sustaining conditions are [TERM-100](../terms.d/TERM-100.md)'s formation and maintenance provenance:
the seed forms the organization, the mutual promotion maintains it.

## What it does not say

- Not which organization a seed nucleates, nor anything about feuds,
  communities or cells: the processes are concentrations, and the model
  is A's illustration.
- Not that k ≥ 2d is a general law of mutual support: it is this Hill
  function's (exponent 2, half-saturation 1).
