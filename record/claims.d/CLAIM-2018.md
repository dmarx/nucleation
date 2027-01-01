---
number: 2018
status: Active
formerly:
- CLAIM-tmpgj3yx
title: 'Capacity lost to a feud outlasts the feud only if the capacity is sustained by use'
short_label: "When feud damage lasts"
statement: >-
  In A8's coupled model of antagonism b and capacity for relational
  transformation c, ċ = ρ(C − c) − ηbc, capacity returns to C from any
  depletion once hostility stops, so the model cannot show capacity loss
  outlasting hostility; with capacity instead learned by use and decaying
  with disuse, ċ = λ·min(τc, 1)·c(1 − c) − δc − ηbc, a truce restores it
  only if hostility ended before c fell below the unstable level c_low, and
  after that the capacity decays to zero with hostility gone, a
  recoverability deadline; and in both forms lower capacity lowers the
  threshold an injury must cross to reignite the feud
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the script or the algebra below: a trajectory of A8's model
  with b = 0 that does not return to C, or of the use-dependent variant
  in which a truce after c has fallen below c_low is followed by recovery,
  at the stated parameters; a result for other parameters bears on its
  scope, not on this claim.
tags:
- complex-systems
- social-science
- mathematics
date: '2026-12-14'
line:
- readiness
- transient-support
- formal-apparatus
rests_on:
- CLAIM-1310
grounds:
- CASE-364
complements:
- CLAIM-1561
- CLAIM-1288
- CLAIM-950
bears_on:
- QUESTION-635
summary: >-
  A run of the model A8 §7 of the exchange "Wars of the Roses" (ChatGPT,
  2026-12-14) proposed, "an illustrative new model, not a result already
  demonstrated in the repository", to let "the conflict alter the system's
  capacity to escape it". As written it cannot give A8 §6's "The second can
  outlast the first"; with [CASE-364](../cases.d/CASE-364.md)'s use-dependent capacity it does, with a
  deadline. The construction, run and correction are the assistant's
  (Claude, in this session).
---

# CLAIM-2018: Capacity lost to a feud outlasts the feud only if the capacity is sustained by use

## What A8 proposed

A8 §7, extending [CLAIM-1310](CLAIM-1310.md)'s fold: ḃ = μb + κb² − b³ − γcb + m(t) and
ċ = ρ(C − c) − ηbc, "Where b represents antagonism and c represents the
capacity for relational transformation. High antagonism consumes
transformative capacity. Low transformative capacity weakens the processes
that could reduce antagonism." A8 §6 had claimed of the feud: "Active
reproduction" and "Destruction of alternatives", and "The second can
outlast the first", after [CLAIM-1561](CLAIM-1561.md).

## Result 1: as written, capacity always comes back

With b = 0 the second equation is ċ = ρ(C − c), so c(t) = C − (C − c₀)e^(−ρt)
whatever c₀ and whatever the history: no depletion outlasts hostility. Run
(μ = −0.5, κ = 2, γ = 0.4, ρ = 0.5, C = 1, η = 1; a pulse m = 1.5 for one
time unit, hostility left for T, then a truce sets b = 0): hostility
settles near b = 1.64 and capacity near ρC/(ρ + ηb) = 0.234; after the
truce, for T = 2, 5, 10, 20 and 40, c returns to 1.0000 within 60 time
units. A8's model shows hostility depleting capacity, not capacity loss
that outlasts hostility.

## Result 2: capacity sustained by use has a deadline

Replace the recovery with [CASE-364](../cases.d/CASE-364.md)'s ([CLAIM-605](CLAIM-605.md)'s) capacity, learned by
doing and decaying with disuse: ċ = λ·min(τc, 1)·c(1 − c) − δc − ηbc, with
λ = 1, τ = 1.5, δ = 0.3. With b = 0 its steady states are c = 0 (stable),
c_low = (1 − √(1 − 4δ/(λτ)))/2 = 0.276 (unstable) and c_high = 1 − δ/λ =
0.700 (stable). Starting at c_high:

| Hostility lasts T | c at the truce | c 60 units after |
|---|---|---|
| 1.0 | 0.340 | 0.700 |
| 1.1 | 0.289 | 0.700 |
| 1.2 | 0.246 | 0.000 |
| 1.5 | 0.148 | 0.000 |
| 3.0 | 0.009 | 0.000 |
| 10.0 | 0.000 | 0.000 |

The recoverability deadline is T_dead = 1.129, where c at the truce is
0.277 = c_low. After it, the capacity decays to zero with hostility gone:
the truce ends the active reproduction and not the destruction of
alternatives. This is [CASE-364](../cases.d/CASE-364.md)'s deadline, reached through hostility
rather than restriction, and it is the condition under which [CLAIM-1561](CLAIM-1561.md)'s
"lifting the restriction does not recreate perspectives that have ceased
to be reproduced" holds in this model.

## Result 3: lost capacity lowers the reignition threshold

In both forms capacity enters the fold as μ_eff = μ − γc, so the unstable
threshold an injury must cross, b₋ = (κ − √(κ² + 4μ_eff))/2, falls as c
falls: 0.684 at c = 1, 0.531 at c = 0.700, 0.376 at c = 0.276, 0.293 at
c = 0. A truce after the deadline leaves a population both without the
capacity and easier to set off again.

## The script

Run with `python3 -I`; forward Euler, dt = 10⁻³; it asserts results 1 and
2.

```python
"""A8's two-variable feud model, and a use-dependent variant.

A8 (exchange "Wars of the Roses", 2026-12-14):
  db/dt = mu*b + kappa*b^2 - b^3 - gamma*c*b + m(t)
  dc/dt = rho*(C - c) - eta*b*c
Variant (capacity learned by doing, decays with disuse, as CLAIM-605 / CASE-364):
  dc/dt = lam*min(tau*c,1)*c*(1-c) - delta*c - eta*b*c
A "truce" sets b = 0 at time T (exogenous suppression); then m = 0 and we watch c.
Forward Euler, dt = 1e-3.
"""
import math

MU, KAPPA, GAMMA = -0.5, 2.0, 0.4
RHO, CMAX, ETA = 0.5, 1.0, 1.0
LAM, TAU, DELTA = 1.0, 1.5, 0.3
DT = 1e-3

def dc_a8(b, c):
    return RHO * (CMAX - c) - ETA * b * c

def dc_use(b, c):
    return LAM * min(TAU * c, 1.0) * c * (1 - c) - DELTA * c - ETA * b * c

def db(b, c, m):
    return MU * b + KAPPA * b * b - b ** 3 - GAMMA * c * b + m

def run(dcf, c0, T_hostile, T_after=60.0, pulse=1.5, pulse_len=1.0):
    b, c, t = 0.0, c0, 0.0
    bmax = 0.0
    while t < T_hostile:
        m = pulse if t < pulse_len else 0.0
        b, c = b + DT * db(b, c, m), c + DT * dcf(b, c)
        b = max(b, 0.0); c = min(max(c, 0.0), 1.0)
        bmax = max(bmax, b); t += DT
    c_at_truce, b_at_truce = c, b
    b = 0.0  # truce
    s = 0.0
    while s < T_after:
        b, c = b + DT * db(b, c, 0.0), c + DT * dcf(b, c)
        b = max(b, 0.0); c = min(max(c, 0.0), 1.0); s += DT
    return b_at_truce, c_at_truce, b, c

def threshold(c):
    mu_eff = MU - GAMMA * c
    disc = KAPPA ** 2 + 4 * mu_eff
    return None if disc < 0 else (KAPPA - math.sqrt(disc)) / 2

print("free steady states of the variant (b=0): c=0 stable, c_low, c_high")
c_low = (1 - math.sqrt(1 - 4 * DELTA / (LAM * TAU))) / 2
c_high = 1 - DELTA / LAM
print(f"  c_low = {c_low:.3f}, c_high = {c_high:.3f}")

print("\n1. A8 as written: hostility of duration T, then truce, 60 time units later")
for T in [2, 5, 10, 20, 40]:
    bt, ct, bf, cf = run(dc_a8, 1.0, T)
    print(f"  T={T:>3}: b at truce {bt:.3f}, c at truce {ct:.4f}, b after {bf:.3f}, c after {cf:.4f}")
    assert cf > 0.999, "A8: capacity should return to C"

print("\n2. Variant with use-dependent recovery, c0 = c_high")
res = {}
for T in [1.0, 1.1, 1.2, 1.5, 3.0, 10.0]:
    bt, ct, bf, cf = run(dc_use, c_high, T)
    res[T] = cf
    print(f"  T={T:>4}: b at truce {bt:.3f}, c at truce {ct:.4f}, b after {bf:.3f}, c after {cf:.4f}")

lo, hi = 1.0, 10.0
for _ in range(40):
    mid = (lo + hi) / 2
    if run(dc_use, c_high, mid)[3] > 0.5: lo = mid
    else: hi = mid
print(f"  recoverability deadline T_dead = {lo:.3f} (c at truce there = {run(dc_use, c_high, lo)[1]:.3f})")
assert res[1.0] > 0.69 and res[1.1] > 0.69 and res[1.2] < 1e-3 and res[10.0] < 1e-3

print("\n3. Reignition threshold on b (unstable equilibrium), mu_eff = mu - gamma*c")
for c in [1.0, c_high, c_low, 0.0]:
    print(f"  c={c:.3f}: threshold b_- = {threshold(c):.3f}")
```

## What it does not show

That any feud has these parameters, or that capacity for relational
transformation is learned by use; the deadline's length depends on η and
the hostility level, chosen for illustration. Nor does it model a feud
ending by itself: in the bistable window hostility past the threshold
stays, so the truce here is exogenous. [LEAD-517](../leads.d/LEAD-517.md) holds what is open.

## Note of 2026-12-14: Pellis, Pas and Duineveld (2018), read

From [NOTE-2585](../notes.d/NOTE-2585.md) ([LIT-4198](../literature.d/LIT-4198.md)). **A parallel only.** The 2015–2017
invasions were read along the lines of those of 2004 and of the treaties
of 1904 and 1911 (Results, "Conflicts that 'Resonate'"), reignition along
old lines; the paper gives no measure of capacity or threshold, so it
neither tests nor illustrates the model. No change.
