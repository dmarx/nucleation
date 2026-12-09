---
status: Proposed
title: 'The block test''s verdict on a kink and a Kuramoto cluster under candidate thresholds'
statement: >-
  The block ratios of a phi4 lattice kink and of the locked cluster of a
  uniformly coupled Kuramoto population, read against each candidate value
  of the Occam threshold tau the record's definition admits for a noise-free
  model, with a two-block control and a measured transfer entropy into each
  form's macro variable: under an absolute threshold of the unit-information
  kind the test misses the cluster at every sample size and the kink on the
  fine lattices, and against member sets of the same size it picks out both
version: 1
standing: documented
kind: executed-study
tags:
- individuation
- complex-systems
- model-comparison
date: '2026-12-09'
line:
- distributed-agency
bears_on:
- QUESTION-218
- QUESTION-035
summary: >-
  [LEAD-083](../leads.d/LEAD-083.md)'s second run, on its note of 2026-11-22: the locked cluster's
  realized ratio of 0.81 "has no verdict" until τ is set. The record
  defines τ by τ² = ln(s²/σ²), the prior-to-posterior variance ratio of an
  estimated parameter ([CLAIM-154](../claims.d/CLAIM-154.md), [TERM-046](../terms.d/TERM-046.md)). A noise-free simulation has
  no posterior, and the prior is an input, so the record does not fix τ
  here and the choice is the owner's. Two principled readings give opposite
  verdicts. Under a unit-information prior, τ² = ln n, which
  [CASE-347](CASE-347.md) chose for itself: the cluster's 0.81 fails for every n ≥ 2, and
  segments holding the kink fail at h = 0.25 for every n. Against 2000
  random member sets of the same size the cluster stands out on realized
  interaction (0.81 against at most 0.33; p = 0.0005). Against vacuum
  segments of the same length the kink stands out by the same factor at
  every lattice spacing. Transfer entropy into each form's macro variable
  does not pick out either mode. The study and its wording are the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-334 CLAIM-904 CLAIM-157 CASE-311 — Proposed; the study rerun here, its claim, the criterion it tests, and the Life case that left tau open -->
<!-- inactive-ok-file: CLAIM-tmpe4geg CLAIM-tmpeiyb7 — new; the two alternative verdicts filed with this case -->

# CASE-tmpcoxc6: The block test's verdict on a kink and a Kuramoto cluster under candidate thresholds

## The case

**What was asked.** [LEAD-083](../leads.d/LEAD-083.md)'s note of 2026-11-22 leaves "setting τ,
without which the cluster's realized ratio of 0.81 has no verdict".
[CASE-334](CASE-334.md) reports block ratios ρ = δ/ε for a φ⁴ kink and a Kuramoto
locked cluster, and compares them with τ = 1 for want of a set value.

**Where τ is defined.** [CLAIM-157](../claims.d/CLAIM-157.md) point 2: "δ/ε > τ, with τ² the log
prior-to-posterior variance ratio ([CLAIM-154](../claims.d/CLAIM-154.md))". [CLAIM-154](../claims.d/CLAIM-154.md) derives it
for "one candidate direction w, with a Gaussian prior of variance s² and
a Laplace posterior with mean μ and variance σ²", and says "The prior
variance s² and the candidate direction are inputs." [TERM-046](../terms.d/TERM-046.md) says
the spectral and Bayesian senses of δ/ε are joined only when "the
spectral gap of a coupling matrix" is "first ... expressed as an
estimated parameter with a posterior", and that this "is an assumption
of the criterion, stated here, and it is not shown in general".

**Why it cannot be derived here.** Both models are noise-free and their
interaction matrices are known exactly, so there is no posterior and no
σ². τ then rests on two choices the record leaves open: the prior s²,
and how much data the verdict is priced on. [CASE-347](CASE-347.md) priced its own
lagged block test at ln n per coefficient and called that prior "a
choice made here, not the record's". [CASE-311](CASE-311.md) left τ "not set for
Life". The two-block control does not fix it either: it is classified
rightly by any τ between 0.68, the largest ratio of 2000 random sets of
its size, and 40, its own ratio on coupling constants. The cluster's
0.81 lies inside that range.

**The candidates.** Each has a principle behind it, and they are filed
as alternatives:

- **A. An absolute Occam threshold, unit-information prior.** τ² = ln n,
  with n the number of observations the verdict is priced on.
  [CASE-347](CASE-347.md) uses it. τ = 1, the value [CASE-334](CASE-334.md) compared against, is
  this rule at n = e. Since n ≥ 2, τ ≥ 0.83. A ratio ρ passes for
  n < exp(ρ²).
- **B. A threshold relative to the form's alternatives.** τ is the upper
  tail of ρ over member sets of the form's size: random sets for the
  cluster, and segments of the same length in the vacuum for the kink.
  This reads "single out" in [CLAIM-157](../claims.d/CLAIM-157.md)'s `defeated_if` as a test against
  other groupings. It is not [CLAIM-154](../claims.d/CLAIM-154.md)'s τ.

**Method.** Same models, seeds and code as [CASE-334](CASE-334.md)
(`scratch/studies/lead-083/study.py`). New code in `tau.py`, seven
passing tests in `test_tau.py`, results in `tau_results.jsonl`, and
tables in `tau_summary.txt`. About fifteen minutes of CPU, run on
2026-12-09.

- **Null of ρ.** ρ of the form against 2000 random member sets of its
  size, on the three readings of interaction [CASE-334](CASE-334.md) uses:
  coupling constants, the realized Jacobian Kᵢⱼ cos(θⱼ − θᵢ) averaged
  over 200 time units, and its absolute value.
- **Swaps.** ρ of the cluster with k members replaced by k drifting
  oscillators, 40 draws for each k.
- **Spread.** ρ on each half of the realized window.
- **Kink against vacuum.** The best ratio of a segment holding the kink,
  against the best segment of the same length more than 5 units from it,
  taken from [CASE-334](CASE-334.md)'s run.
- **Closure.** Weak noise is added: phase noise of intensity D = 0.005
  and 0.05 for the oscillators, and field noise at temperature 0.02 and
  0.05 for the kink (h = 0.5). Each runs 2000 time units, sampled every
  0.5 (and every 0.1 for the kink). The macro variable is the form's
  order parameter (R, Δψ) for the oscillators and the kink's position
  X = −(h/2)Σφᵢ for the kink. The measure is linear-Gaussian transfer
  entropy into the macro variable from the rest of the system, given two
  steps of its own past. It is fitted on the first half and scored on
  the second, with the source reduced to its leading 40 principal
  components (fitted on the first half). The rest's features are the
  cos and sin of each outside oscillator's phase relative to ψ, and for
  the kink the field and its cube in the kink's own frame. Contrasts:
  random member sets of the form's size, the field one unit from the
  kink's centre, and the integral of the field over a segment that stays
  in the vacuum.

## Results

**1. The cluster.**

| reading | cluster ρ | random sets of 156 (2000): median, 95%, max | p | passes τ² = ln n for |
|---|---|---|---|---|
| coupling constants | 1.88 | 1.88, 1.88, 1.88 | 0.65 | n ≤ 34, as every set does |
| realized, signed | 0.81 | 0.25, 0.29, 0.33 | 0.0005 | no n ≥ 2 |
| realized, absolute | 1.46 | 1.23, 1.28, 1.33 | 0.0005 | n ≤ 8; random sets pass for n ≤ 5 |

On the two halves of the window the signed ratio is 0.79 and 0.84, and
the absolute ratio 1.45 and 1.46. Swapping members for drifting
oscillators lowers the signed ratio sharply. With one swapped the median
is 0.05 (max 0.18), with five 0.09, and with all 44 swapped 0.29. A
weakly held member adds a slow mode of its own and closes the gap. On
the signed reading the cluster is a sharp local maximum among member
sets.

**2. The control.** Its block scores 40, 10,781 and 46.7 on the three
readings, against random maxima of 0.66, 0.68 and 0.67. Under A it
passes for every n ≥ 2 on every reading, and under B with p = 0.0005.

**3. The kink.**

| segment length | ratio of kink to vacuum, h = 1 / 0.5 / 0.25 | kink's ρ, h = 1 / 0.5 / 0.25 | singled out under A for |
|---|---|---|---|
| 2 | 1.25 / 1.07 / 1.04 | 2.51 / 1.07 / 0.36 | h = 1: 55 ≤ n ≤ 534; h = 0.5: n = 3; h = 0.25: none |
| 4 | 1.66 / 1.49 / 1.39 | 1.66 / 0.52 / 0.14 | h = 1: 3 ≤ n ≤ 15; otherwise none |
| 6 | 2.84 / 2.56 / 2.39 | 1.58 / 0.44 / 0.11 | h = 1: 2 ≤ n ≤ 12; otherwise none |
| 8 | 4.51 / 4.24 / 4.02 | 1.57 / 0.43 / 0.11 | h = 1: 2 ≤ n ≤ 11; otherwise none |
| 12 | 9.15 / 9.07 / 8.77 | 1.56 / 0.43 / 0.11 | h = 1: 2 ≤ n ≤ 11; otherwise none |

The fall with h² that [CASE-334](CASE-334.md) reports is common to every segment,
the vacuum's included, since ε grows as 1/h² for all of them. Against
segments of the same length the kink's advantage is nearly the same at
every spacing, and it grows with the segment's length.

**4. Closure, measured.** Transfer entropy into the macro variable from
the rest, in nats:

| form | low noise | higher noise | contrasts |
|---|---|---|---|
| cluster, from the 44 drifting | 0.125 | 0.128 | random sets of 156, from their rest: −0.007 to 0.029 |
| control block, from the other block | 0.267 | 0.085 | random sets of 50: 0.22 to 0.61, and 0.11 to 0.57 |
| kink position, from the field around it | 0.097 (T = 0.02) | 0.086 (T = 0.05); 0.035 sampled at 0.1 | field one unit from the centre: −0.003 to 0.031; vacuum segment: −0.011 to 0.000 |

Neither mode is closed by this measure. The cluster takes 0.13 nats from
the drifting oscillators at both noise levels, about a fifth of its
residual variance. That is the finite-N shortfall of Ott–Antonsen closure
which [CASE-334](CASE-334.md) left unmeasured. The kink's position takes 0.09 nats
from its own shape, which is no less than a single field value or a
vacuum integral takes. The control's block is less coupled to its
surroundings than random sets of its size, by a margin that is narrow at
low noise. At higher noise 117 of the cluster's 156 members stayed
locked, so the macro variable there covers a cluster that is losing
members.

## What it can show

- **τ is not fixed by the record for these models.** Its definition
  needs a posterior, and a noise-free model has none. [TERM-046](../terms.d/TERM-046.md) names
  the missing step as an assumption "not shown in general".
- **The cluster's verdict is a choice of convention.** Under A, the
  absolute threshold of the kind [CASE-347](CASE-347.md) used, the signed realized
  ratio of 0.81 fails at every sample size. Under B it stands out from
  every one of 2000 random sets, and it is a sharp local maximum under
  swaps. The coupling constants do not pick it out under either.
- **The kink's verdict is the same choice.** Under A the block test
  misses the kink on fine lattices: at h = 0.25 no sample size singles
  it out. Under B it picks the kink out at every spacing, by a factor
  that does not depend on h. [CASE-334](CASE-334.md)'s "as the lattice approaches the
  field, the test's verdict on the kink goes to zero" holds for an
  absolute threshold only.
- **A measured closure does not supply the missing mark.** By
  linear-Gaussian transfer entropy neither mode is dynamically closed,
  and the closure measure does not set the mode off from variables that
  are not modes.

## What it cannot show

- **Which convention is right.** That is the owner's choice. Both
  alternatives are filed: [CLAIM-tmpe4geg](../claims.d/CLAIM-tmpe4geg.md) for A and [CLAIM-tmpeiyb7](../claims.d/CLAIM-tmpeiyb7.md) for B.
- **The value of n under A.** A noise-free simulation has no sample
  count. The verdict on the cluster's signed reading does not depend on
  n. The verdict on the absolute reading does: it singles the cluster
  out only for n from 6 to 8.
- **Transfer entropy beyond a linear estimate.** The estimate is linear
  and Gaussian on a stated embedding, and the source is reduced to 40
  principal components, which keep variance and not necessarily what
  predicts. It is a lower bound on the information flow. The first
  passes are kept in `tau_results.jsonl`. They used all features, and
  for the kink the lattice frame. The kink wandered over 19 units, so the
  lattice-frame regression was not stationary and its held-out scores
  were negative. Values in nats depend on the noise, which is a choice.
- **The flux arm, a breather's entrainment, and sweeps of noise, load and
  coupling.** Not run.
- **Why "documented".** Every number is a computation any reader can
  repeat from the code.
