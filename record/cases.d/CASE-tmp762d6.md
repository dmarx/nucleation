---
status: Proposed
title: 'Three arms of the block test with noise: necessity and sufficiency'
statement: >-
  The pre-registered three-arm rerun of the block test with weak noise and
  an estimated interaction matrix: every arm is inconclusive under its own
  rule, because a positive control failed in each. Estimated from one
  window of 200 time units, the block test does not let a known two-block
  control or a one-way drive clear the threshold, while the kink, whose
  interaction is estimated well, fails the absolute test and is separated
  from the vacuum
version: 1
standing: documented
kind: executed-study
tags:
- individuation
- complex-systems
- mathematical-statistics
date: '2026-12-09'
line:
- distributed-agency
variant_of:
- CASE-334
bears_on:
- QUESTION-218
- QUESTION-035
summary: >-
  [LEAD-083](../leads.d/LEAD-083.md)'s run of [CASE-tmpxzjhu](CASE-tmpxzjhu.md), the pre-registration the owner
  reviewed on 2026-12-09, under [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md). Weak noise was added to
  [CASE-334](CASE-334.md)'s kink, cluster and two-block control, and to a one-way drive
  and a diffusive block. The interaction matrix was estimated from one
  window of 200 time units, which gives the block ratio ρ̂ a variance and
  [CLAIM-154](../claims.d/CLAIM-154.md)'s threshold τ a value. Every arm is inconclusive, because a
  positive control failed in each. The two-block control compensates
  (κ ≈ 1.00 in 36 of 36 runs) but clears τ in 1 of 36. The one-way drive
  clears in none. The block control is separated from random groups in
  only 4 of 12 seeds at the lowest noise. On the oscillator models,
  estimation noise inflates the cross-coupling norm ε̂ about fifty-fold.
  The kink's interaction is estimated well (ρ̂ ≈ 0.09 at h = 0.25, as
  [CASE-334](CASE-334.md)'s noise-free 0.11). It fails τ ≈ 3 in every seed, and it is
  separated from the vacuum in at least 10 of 12 seeds at both lengths
  and every noise level. These results decide nothing, since the controls
  failed. The study and its wording are the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-334 CASE-tmpxzjhu ADR-tmpzir9r CLAIM-157 CLAIM-tmplvfgm CLAIM-tmpktvg0 — Proposed, Superseded or new; the study this reruns, its pre-registration and the decision it applies, and the claims tested or used as controls -->

# CASE-tmp762d6: Three arms of the block test with noise: necessity and sufficiency

## The case

**What was run.** [CASE-tmpxzjhu](CASE-tmpxzjhu.md), as written, with its Review recording the
owner's approval of 2026-12-09. It has three arms:
- **Arm 1:** [CLAIM-157](../claims.d/CLAIM-157.md)'s necessity half, read absolutely against
  [CLAIM-154](../claims.d/CLAIM-154.md)'s threshold.
- **Arm 2:** [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md), relative separation against random groups.
- **Arm 3:** [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md), a diffusive block that should clear the
  threshold without compensating.

The pre-registration fixed the models, the noise criteria, the estimate,
the prior band, the null, the seeds, the decision rules and the controls.
Everything below follows them. Where they left a parameter open, the
choice was stated in `PROGRESS.md` before any outcome statistic was seen
(listed under "Choices and deviations").

**Models.**
- The Kuramoto cluster: N = 200 at K = 1.9, with natural frequencies
  drawn from N(0, 1) for each seed.
- The φ⁴ kink: h = 1, 0.5 and 0.25 on [−20, 20].
- The two-block control: blocks of 50, coupled 4/N inside and 0.1/N
  across.
- A one-way drive: ten oscillators driving ten others.
- The negative control: the 156 oscillators nearest the median frequency
  in a population at K = 0.5.
- A diffusive block: 20 units, coupled 4/N inside and 0.1/N to 20
  outside units, with no restoring force.

**Noise levels, set by a pilot** that read only the locked count and the
kink's wander:
- **Oscillator models** (from the cluster): D = 0.0128, 0.0032 and
  0.0008. At 0.0128, [CASE-334](CASE-334.md)'s population kept 144 to 147 of its 156
  locked oscillators; at 0.0256 one pilot seed kept 135, below the
  floor of 141.
- **Kink** (all three spacings): D = 0.0008, 0.0002 and 0.00005. At
  0.0016 one pilot seed at h = 1 wandered 2.83 units.

**Measures.** Each model ran with 12 seeds at each level, 288 runs in
all, in about 14 minutes on 4 cores.
- **The estimate.** Each member's increment was regressed on all
  members' states over 200 time units, giving the estimate Â.
- **The ratio.** ρ̂ = δ̂/ε̂ is [CASE-334](CASE-334.md)'s block test applied to Â. Its
  variance σ² came by the delta method, checked against a parametric
  bootstrap of 200 draws.
- **The prior.** s² is the variance of Â's off-diagonal entries.
- **The threshold.** τ² = ln(s²/σ²), computed at s²/10 and 10·s².
- **The null.** 2000 random groups of the form's size; for the kink,
  every vacuum segment of the same length more than 5 units from its
  centre.
- **Compensation.** κ as in [CASE-334](CASE-334.md), under a sustained load, with the
  loaded and unloaded runs sharing their noise.

Code, tests and results are in `scratch/studies/lead-083/` (`arms.py`,
`test_arms.py`, `arms_pilot.jsonl`, `arms_levels.json`,
`arms_results.jsonl`, `arms_summary.py`, `arms_summary.txt`).

## Results

Counts are of 12 seeds at the three noise levels, highest first. Values
are medians over seeds.

| form | ρ̂ | τ (s²/10 to 10 s²) | verdict, arm 1 | separated, arm 2 | κ ≥ 0.5 |
|---|---|---|---|---|---|
| two-block control | 0.45, 0.34, 0.12 | 0 to 1.9–2.3 | clears 1, 0, 0 | 11, 11, 4 | 12, 12, 12 |
| one-way drive | 0.72, 0.70, 0.43 | 0 to 1.9–2.2 | clears 0, 0, 0 | not run | not run |
| locked cluster | 0.014, 0.005, 0.006 | 1.7–2.6 to 2.8–3.4 | fails 12, 12, 12 | 4, 2, 0 | 10, 12, 12 |
| kink, h = 0.25, 6 units | 0.093, 0.095, 0.097 | 2.9 to 3.6 | fails 12, 12, 12 | 10, 11, 12 | 12, 12, 12 |
| kink, h = 0.25, 12 units | 0.086, 0.084, 0.090 | 2.9 to 3.6 | fails 12, 12, 12 | 12, 12, 12 | 12, 12, 12 |
| negative control (K = 0.5) | 0 (δ̂ = 0) | — | fails 11, 11, 12 | 0, 0, 0 | 3, 7, 5 |
| diffusive block | 1.20, 1.18, 1.13 | 0 to 1.4 | clears 4, 2, 2 | not run | 0, 0, 0 (κ = −15.8) |

**Arm 1: inconclusive.** Both positive controls fail. The two-block
control clears in 1, 0 and 0 seeds and the one-way drive in none, against
10 needed at every level. The block compensates in every run (κ ≈ 1.00),
so the failure is in the threshold test, not in the form. Had the controls
passed, the condition for defeating necessity would have been met: the
cluster has κ ≥ 0.5 and fails in 10, 12 and 12 seeds, and the kink at
h = 0.25 in 12, 12 and 12 at both lengths. With the controls failed, this
decides nothing. The same test also fails a known block.

**Arm 2: inconclusive.** The positive control fails, since the block is
separated in 11, 11 and 4 seeds. The negative control also fails on its
κ condition: the near-median group at K = 0.5 has κ < 0.5 in only 9, 5
and 7 seeds. Its base coherence is about 0.09, so κ there is a ratio of
small differences. It passes its separation condition, being separated in
no seed.

The forms, reported only:
- The kink is separated at both lengths in at least 10 of 12 seeds at
  every level. Its ρ̂ is 1.4 times the vacuum's 99th percentile at 6 units
  and 3.2 times at 12.
- The cluster is not separated in most seeds: ρ̂ ≈ 0.01 against a
  99th percentile of 0.02 to 0.05.

**Arm 3: inconclusive.** Its positive control is arm 1's two-block
control, which clears and compensates in 1, 0 and 0 seeds. The diffusive
block does what [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md) predicts on compensation: κ = −15.8 in
every run, as the free members drift toward the held one. But on the
estimate it clears τ in only 4, 2 and 2 seeds. Its noise-free ρ is 40.
Read under the arm's own rule, it is "not supported by this arm", and
with the control failed even that reading decides nothing.

## Why the controls failed (read after the results; decides nothing)

The oscillator estimates are noise-dominated:
- **The cross-coupling norm.** The two-block control's ε̂ is 2.6 to 5.1,
  where its noise-free ε is 0.05. The diffusive block's is about 1.4
  against 0.05, and the cluster's 10 to 38.
- **Why.** With 200 time units, each of the N² coefficients carries a
  standard error of 0.15 or more, larger than the couplings (0.0025 to
  0.2). The prior s², the variance of Â's entries, is 0.03 to 0.46 on
  these models, nearly all of it estimation noise.
  The spectral norm of a noisy cross block grows with its size. That
  error does not shrink with weaker noise, since the states' spread
  shrinks with it.
- **The kink.** Its couplings are 1/h² = 1 to 16, so the kink's Â is
  close to the true linearization (ε̂ ≈ 18 at h = 0.25).

So on these models the test as pre-registered measures mainly the
estimate's noise. That is why its verdicts on the kink are the only ones
the controls do not undercut, and even those decide nothing.

## Choices and deviations

The pre-registration left these open. Each was fixed in `PROGRESS.md`
before the pilot (items 1–15 there):
- Euler–Maruyama with noise √(2D) on each member, the kink included
  (not scaled by 1/h). dt = 0.01 for the oscillators and the diffusive
  block, 0.2h² for the kink.
- The regression uses every step. The oscillators' states are unwrapped
  phases detrended by their own mean frequency.
- A member is locked if its phase relative to the order parameter changes
  by less than π over the window.
- **τ = 0 when s² ≤ σ²**, since the data add nothing. This makes "clears"
  mean only ρ̂ > 0 at the low end of the band.
- The kink's group is the segment centred on its mean position, not the
  best-placed segment, and its 6 and 12 units are two instances: either
  suffices for defeat, both are needed for support. Kink decisions use
  h = 0.25; h = 1 and 0.5 are reported only.
- κ uses common random numbers. The load is 5 members by 0.8 rad on the
  oscillators, the core site by ±0.3 on the kink (read at t = 40 to 50),
  and one member by 1.0 on the diffusive block (read at t = 25 to 50).
- The block control and the one-way drive draw frequencies from
  0.5·N(0, 1) ∓ 1.5.
- **The one-way drive** has N = 40: two units of 10 drivers and 10
  driven, pairwise coupling 0.2, across 0.0025.
- **The diffusive block's outside units** are coupled among themselves
  at 4/N.
- The kink's noise levels are shared across spacings. The pilot's
  quantile population was used for the 156 criterion. D_max/16 for the
  kink lay below the pilot grid and was piloted separately.

**Deviation found during the run.** 40 of 288 runs crashed: 11 of the
cluster, 26 of the negative control and 3 of the block control. In each,
the two slowest eigenvalues of Â[G,G] were a complex-conjugate pair, so
δ̂ = 0 under [CASE-334](CASE-334.md)'s definition and the delta-method variance was 0.
The fix sets τ = ∞ when σ² = 0, and the runs were repeated unchanged. It
cannot move a verdict: ρ̂ = 0 fails under any τ and is never above a
null's percentile. The definition of δ was not changed.

**Residual ambiguities, noted rather than filed as alternatives.**
- **s² and σ² do not share units.** s² is the variance of coefficients,
  in rate squared. σ² is the variance of a dimensionless ratio. So τ
  depends on the time unit. The pre-registration fixes both as written,
  and they were used so.
- **The delta method and the bootstrap disagree** on the oscillator
  models: the bootstrap variance is 0.05 to 0.7 of the delta method's.
  On the kink at h = 0.25 they agree (0.8 to 1.1); at h = 1 the ratio
  is about 0.4. Exploratory: with the bootstrap
  variance in place of the delta method's, no form or control clears in
  any seed.

## Exploratory (decides nothing)

- **The kink at coarser spacings.** At h = 0.5 it fails τ in 12 of 12
  seeds and is separated in 8 to 12. At h = 1 its verdict "depends on
  the prior" in 11 or 12, and it is separated in 11 or 12.
- **The best-placed segment.** The best kink segment containing the
  centre scores 0.11 to 0.12 at h = 0.25, about [CASE-334](CASE-334.md)'s 0.11.
- **Not run.** Transfer entropy, the flux arm of [QUESTION-219](../questions.d/QUESTION-219.md) and the
  kink's shape-mode timing, all of which the pre-registration listed as
  exploratory.

## What it can show

- **Within these controls, a negative.** The pre-registered test cannot
  confirm that a known two-block control, or a one-way drive, is a block.
  Its verdicts on necessity and sufficiency are therefore inconclusive
  for [CLAIM-157](../claims.d/CLAIM-157.md)'s necessity half, [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md) and [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md).
- **The kink, measured.** Its block ratio on estimated interaction
  matches its noise-free value, which is far below [CLAIM-154](../claims.d/CLAIM-154.md)'s τ. Yet it
  stands out from the vacuum. Those are the numbers arms 1 and 2 would
  have read had the controls passed.

## What it cannot show

- **Any verdict on the three claims.** Every arm failed a control, and
  under [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md) a failed control makes the run inconclusive. Nothing
  here moves a status.
- **That the block test fails on blocks in general.** The failure is that
  of one estimator, one window length and N² free coefficients. A longer
  window, or a structured estimate, would change it. Either would be a
  new design for the owner to review, not a rerun of this one.
- **Why "documented".** Every number is a computation any reader can
  repeat from the code.
