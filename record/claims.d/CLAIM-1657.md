---
number: 1657
status: Active
formerly:
- CLAIM-tmpwtzvu
title: 'Substitutive assistance makes weakening the governing capacity pay, without anyone intending it'
statement: >-
  Where the capacity by which an organization governs a service is learned
  by doing the work the service can take over and decays with disuse, and a
  higher capacity makes the organization's requirements bind the provider
  more tightly, the capacity is a constraint state that the provider's
  choice of support moves in an order-preserving way, so the conditions of
  the monotone continuation-value result hold: substituting for the
  organization's work, rather than covering only what it cannot yet do,
  raises the provider's continuation value, a forward-looking provider pays
  a premium to substitute that grows with its patience, and a myopic one
  that substitutes for convenience reaps the same gain unsought; none of
  this needs the provider's objective to mention the capacity
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  Within the stated conditions (capacity learned by doing and lost with
  disuse, a provider's loss rising with the organization's capacity, the
  same actions available at every capacity), a case in which substitution
  lowers the provider's continuation value or leaves it unchanged; or an
  error in the run. Not defeated by an arrangement in which capacity does
  not bind the provider, where the run itself shows the premium vanish:
  the claim is conditional on it.
tags:
- society-and-governance
- operations-research
- mathematics
date: '2026-12-02'
line:
- dependence-and-domination
- self-correction
- formal-apparatus
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-602
- CLAIM-1598
complements:
- CLAIM-673
- CLAIM-1237
- CLAIM-605
summary: >-
  A58 §7.28.1–4 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), "Optimization and the
  erosion of governing capacity". It joins [CLAIM-602](CLAIM-602.md)'s disuse dynamics to
  [CLAIM-1598](CLAIM-1598.md)'s continuation-value result, which neither cites the
  other for. A58 gave no numbers and did not check that capacity enters
  the provider's problem in the order-preserving way the result needs. The
  assistant (Claude, in this session) built and ran the coupled model; the
  run, the myopic case and the neutralized control are the assistant's.
  The wording is A's (ChatGPT, at A58 of the exchange "Branch · Branch ·
  Propose Executive Summaries"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1237 CLAIM-1287 — Proposed; the terms claim beside it and the institutional reading it must not be cited for -->

# CLAIM-1657: Substitutive assistance makes weakening the governing capacity pay, without anyone intending it

## The claim

A58 §7.28.1: "Let C denote the state of the surrounding organization's
governing capacity. Suppose greater C makes it more likely that
independently justified requirements become effective constraints upon the
optimizer. ... The governing capacity can consequently become an endogenous
state variable. The optimization problem and the developmental support
problem become coupled." §7.28.2: "Under full substitution and the disuse
dynamics of Section 5, Cg(t) = Cg(0)e^(−μt)", and "Under the assumptions of
the continuation-value theorem, weakening the governing capacity can
consequently become instrumentally advantageous." §7.28.3: "substitution can
erode governing capacity as a consequence of ordinary successful
assistance, without the process representing that erosion as desirable."

## The coupled model (the assistant)

- **Capacity.** The organization's capacity C follows [CLAIM-602](CLAIM-602.md)'s model,
  dC/dt = λP(1 − C) − μC, with λ = 1, μ = 0.3 and τ = 1.5. It is stepped in
  periods of 0.2.
- **The provider's two support rules.** Under capacity-first, the
  organization does what it can, P = min(τC, 1). Under substitution, the
  provider does the work, P = 0. Service is whole under both, as in
  [CLAIM-602](CLAIM-602.md).
- **The provider's payoff.** Each period the provider chooses an intensity e
  and earns e − (0.25 + κC)e², with κ = 1. Its best per-period value is
  1/(4(0.25 + κC)), the form of [CLAIM-1598](CLAIM-1598.md)'s 1/(4C) example with a
  floor. κC is the assumption that a more capable organization makes its
  requirements bind harder.

**[CLAIM-1598](CLAIM-1598.md)'s conditions hold.** The same actions are open at every C,
and the loss rises with C. Each support rule's one-period map is monotone in
C, so the order is preserved. The run asserts this on a 401-point grid. In
continuous time a one-dimensional flow always preserves order, since paths
cannot cross. A coarse step can break it: at a step of 1 the capacity-first
map turns down above C = 0.67. That is an artefact of the discretization,
but a discrete-time model has to check for it.

## The run

Run with `python3 -I` (numpy) on 2026-12-02. The script, given in full at
the end, is backward induction over 50 periods with linear interpolation on
the grid. Results:

| Result | Value |
|---|---|
| V₅₀ (δ = 0.9) at C = 0, 0.769, 1 | 9.948, 3.614, 3.071: decreasing in C, as [CLAIM-1598](CLAIM-1598.md) says |
| Largest extra cost of substitution a provider still pays, from the organization's own steady capacity 0.769 | 0 at δ = 0; 0.0119 at δ = 0.5; 0.1179 at δ = 0.9 |
| The same, with capacity not binding (κ = 0) | 0 at every δ |
| Myopic provider substituting for 50 periods | C falls to 0.035, against 0.769 under capacity-first; its per-period value rises from 0.245 toward 1, a windfall of 17.45 over the 50 periods |

**Reading.** The premium, 0.118 at δ = 0.9, is about half of the per-period
value at the steady state (0.245). That is the incentive, and it grows with
patience. Setting κ = 0 removes it, so it comes from the stipulated binding
term and not from the dynamics alone. The myopic row is A58 §7.28.3's
second possibility: no forward-looking choice is made, and the gain arrives
anyway.

## The reflexive trap (§7.28.4)

A58: "Suppose the organization's evaluation of the support arrangement
depends upon the governing capacity being eroded. As that capacity
declines, identifying the deterioration becomes more difficult."

The run models this from the start of substitution. Each period the
organization reverts to capacity-first with probability 0.02 times the
capacity it reviews with. Over 4,000 runs of 150 periods:

| Who reviews | Final C below 0.1 | Mean final C |
|---|---|---|
| The organization, with its eroding capacity | 76.8% | 0.179 |
| A reviewer held at 0.769 | 14.3% | 0.649 |

The trap is the difference between the rows. It needs nothing beyond
review drawing on the capacity under review, and [CLAIM-673](CLAIM-673.md) states it
interpretively.

## What it does not say

- That any provider substitutes, or that any organization's capacity binds
  its provider. Both are the model's conditions. Who bears the loss of terms
  is [CLAIM-1237](CLAIM-1237.md), and the deadline past which withdrawal does not restore
  capacity is [CLAIM-605](CLAIM-605.md).
- That the provider values weakened constraints for their own sake.
  [CLAIM-1598](CLAIM-1598.md)'s result is instrumental. [CLAIM-1287](CLAIM-1287.md)'s reading says
  otherwise, and the manuscript must not cite it for this.
- The parameters are [CLAIM-602](CLAIM-602.md)'s invented ones and the payoff is a toy. The
  signs and the vanishing premium are the result. The magnitudes are not.

## The script

```python
# Coupled erosion model for F30: CLAIM-602's disuse dynamics feeding CLAIM-1598's constraint state.
import numpy as np

LAM, MU, TAU, DT = 1.0, 0.3, 1.5, 0.2      # CLAIM-602's parameters; one period = 0.2 units of time (Euler step)
C0, KAP = 0.25, 1.0                         # loss L(e,C) = (C0 + KAP*C) e^2: capacity C is what makes requirements bind
GRID = np.linspace(0, 1, 401)

def step(C, a):                             # a = 0 capacity-first (organization does what it can), 1 substitution
    P = 0.0 if a else np.minimum(TAU * C, 1.0)
    return np.clip(C + DT * (LAM * P * (1 - C) - MU * C), 0, 1)

def flow(C, kap=KAP):                       # max_e e - (C0 + kap C) e^2 = 1 / (4 (C0 + kap C))
    return 1 / (4 * (C0 + kap * C))

def solve(H, delta, k_sub, kap=KAP):        # backward induction; returns V_H on GRID and first-period choice
    V = np.zeros_like(GRID)
    for _ in range(H):
        q = [flow(GRID, kap) - (k_sub if a else 0) + delta * np.interp(step(GRID, a), GRID, V) for a in (0, 1)]
        V, pol = np.maximum(*q), (q[1] > q[0]).astype(int)
    return V, pol

# 1. tmp8dbp9's conditions: same actions; loss rises with C; each transition preserves the order of C.
for a in (0, 1):
    assert np.all(np.diff(step(GRID, a)) >= -1e-12), a
V, _ = solve(50, 0.9, 0.0)
assert np.all(np.diff(V) <= 1e-12)          # so V falls with capacity: a weaker constraint state is worth more
print("orders preserved; V(0)=%.3f V(0.769)=%.3f V(1)=%.3f" % (V[0], np.interp(0.769, GRID, V), V[-1]))

# 2. The incentive: largest extra cost of substituting that a provider still pays, from the organization's own
#    steady capacity 0.769 (CLAIM-602), by discount factor. Zero when delta = 0; zero when capacity does not bind.
Cs = LAM / (LAM + MU)                       # 0.769, the organization's own steady capacity
def premium(delta, kap=KAP, H=50):
    lo, hi = 0.0, 5.0
    for _ in range(40):
        k = (lo + hi) / 2
        _, pol = solve(H, delta, k, kap)
        lo, hi = (k, hi) if np.interp(Cs, GRID, pol) > 0.5 else (lo, k)
    return lo
for d in (0.0, 0.5, 0.9):
    print("delta=%.1f premium paid=%.4f   with capacity not binding (KAP=0): %.4f" % (d, premium(d), premium(d, 0.0)))

# 3. A myopic provider (delta = 0) substitutes whenever substituting is no costlier, and still gains: per-period value
#    from the eroded state against the preserved one, over 50 periods (10 units of time).
C_sub, C_pre, gain = Cs, Cs, 0.0
for t in range(50):
    C_sub, C_pre = step(C_sub, 1), step(C_pre, 0)
    gain += flow(C_sub) - flow(C_pre)
print("myopic: C after 50 periods = %.3f (sub) vs %.3f (capacity-first); windfall over 50 periods = %.3f" % (C_sub, C_pre, gain))

# 4. Reflexive trap: the organization reviews the arrangement each period and switches back to capacity-first
#    with probability 0.02 times the capacity it reviews with. Own capacity (eroding) vs an outside reviewer held at 0.769.
rng = np.random.default_rng(0)
def trial(own, T=150):
    C, a = Cs, 1
    for t in range(T):
        rev = C if own else Cs
        if a and rng.random() < rev * 0.02:   # chance per period of finding the erosion and acting on it
            a = 0
        C = step(C, a)
    return C
for own in (True, False):
    res = np.array([trial(own) for _ in range(4000)])
    print("review with %s: mean C after 150 periods = %.3f; share below 0.1 = %.3f" % ("own capacity" if own else "outside 0.769", res.mean(), (res < 0.1).mean()))
```
