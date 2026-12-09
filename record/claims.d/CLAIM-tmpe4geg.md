---
status: Proposed
title: 'Under an absolute Occam threshold the block test misses the Kuramoto cluster and the fine-lattice kink'
statement: >-
  Read with an absolute Occam threshold of the unit-information kind,
  tau squared equal to ln n for any sample size n of at least 2, the block
  test on members misses the locked Kuramoto cluster on every reading of
  interaction that tells it from other sets of its size, and misses the
  phi4 kink at lattice spacings of 0.25 and 0.5, while it passes the
  two-block control at every n; so both modes are forms that compensate,
  and the cluster also entrains, that the test does not clear
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A correct rerun of the computation in which, with tau squared equal to
  ln n and n at least 2, the cluster's block ratio on the realized signed
  Jacobian clears tau, or a segment holding the kink at h = 0.25 clears
  it while every vacuum segment of its length fails. Not defeated by
  choosing a threshold relative to other groupings, which is the other
  alternative filed with this one, nor by a value of n below 2.
tags:
- individuation
- complex-systems
- model-comparison
date: '2026-12-09'
line:
- distributed-agency
bears_on:
- QUESTION-218
grounds:
- CASE-tmpcoxc6
- CASE-334
rests_on:
- CLAIM-154
complements:
- CLAIM-904
summary: >-
  Alternative A of two for the threshold that [LEAD-083](../leads.d/LEAD-083.md)'s note of
  2026-11-22 left unset. The record defines τ as the square root of a
  prior-to-posterior variance ratio ([CLAIM-154](CLAIM-154.md)). A noise-free model has no
  posterior, so the record does not fix τ there. Pricing the verdict with a
  unit-information prior gives τ² = ln n, the price [CASE-347](../cases.d/CASE-347.md) chose for
  itself. Then τ ≥ 0.83 for every n ≥ 2, and the cluster's realized ratio
  of 0.81 fails at every n. Its absolute reading of 1.46 singles it out only
  for n from 6 to 8. At h = 0.25 no segment holding the kink is singled out
  for any n. The control passes at every n. On this reading the
  two modes meet the "never clear it" half of [CLAIM-157](CLAIM-157.md)'s `defeated_if`,
  at one setting each. Alternative B is [CLAIM-tmpeiyb7](CLAIM-tmpeiyb7.md). Which is
  right is the owner's choice. The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-tmpcoxc6 CLAIM-tmpeiyb7 — new; the study and the other alternative filed with this claim -->
<!-- inactive-ok-file: CASE-334 CLAIM-904 CLAIM-157 — Proposed; the first run, its claim, and the criterion tested -->

# CLAIM-tmpe4geg: Under an absolute Occam threshold the block test misses the Kuramoto cluster and the fine-lattice kink

*Alternative A of two. Alternative B is [CLAIM-tmpeiyb7](CLAIM-tmpeiyb7.md).*

## The claim

[CLAIM-154](CLAIM-154.md) prices a candidate at τ² = ln(s²/σ²). For a parameter
estimated from n observations under a unit-information prior, s²/σ² = n,
so τ² = ln n. This is the price [CASE-347](../cases.d/CASE-347.md) set on its lagged block test. Read
this way, a ratio ρ passes when n < exp(ρ²), and τ ≥ √(ln 2) = 0.83 for
any n ≥ 2. In [CASE-tmpcoxc6](../cases.d/CASE-tmpcoxc6.md):

1. **The cluster.** Its ratio on the realized signed Jacobian is 0.81,
   and 0.79 and 0.84 on each half of the window. It fails at every n ≥ 2.
   On the absolute reading it scores 1.46, which passes for n ≤ 8, but
   random sets of its size pass for n ≤ 5. So it is singled out only for
   n from 6 to 8. On coupling constants every set scores 1.88, so the
   test cannot single any set out at any n.
2. **The kink.** At h = 0.25 no segment holding it is singled out at any
   n. At h = 0.5 it is singled out only at n = 3 (segments of 2 units)
   and n = 55 (two sites, by 0.3%). At h = 1 it is singled out for n from
   2 to 30 by segments of 3 to 12 units, and for n from 55 to 534 by the
   pair of sites it straddles.
3. **The control.** Its block passes at every n on every reading, and
   random sets of its size fail for n ≥ 2.

So the test misses both modes on this reading, in the continuum limit for
the kink. Both modes compensate, and the cluster also entrains
([CLAIM-904](CLAIM-904.md)). They are cases of the kind [CLAIM-157](CLAIM-157.md)'s `defeated_if`
names, two models at one setting each.

## What it does not say

- **That this is the right threshold.** It is the threshold the
  unit-information prior gives. [CASE-347](../cases.d/CASE-347.md) calls that prior "a choice made
  here, not the record's". [TERM-046](../terms.d/TERM-046.md) says the spectral ratio has to be
  "expressed as an estimated parameter with a posterior" before τ applies,
  and that this is "not shown in general".
- **That [CLAIM-157](CLAIM-157.md) is defeated.** Its `defeated_if` asks for systematic
  failures, and this is one setting of each model.
- **What n is for a noise-free simulation.** The cluster's signed verdict
  does not depend on n, and the kink's verdict at h = 0.25 does not either.
  The other verdicts depend on n, as stated above.
