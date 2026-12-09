---
status: Proposed
title: 'Pre-registration: closed-mode test with noise'
version: 1
standing: stipulated
kind: proposed-study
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
  The pre-registration of [LEAD-083](../leads.d/LEAD-083.md)'s next run, under [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md). It reruns
  [CASE-334](CASE-334.md)'s kink, Kuramoto cluster and block control with weak noise, so
  that [CLAIM-154](../claims.d/CLAIM-154.md)'s threshold τ² = ln(s²/σ²) is defined: the interaction
  matrix is estimated from the noisy trajectories, which gives the posterior
  [CASE-334](CASE-334.md) lacked. The prior variance s² is fixed in advance, and a verdict
  counts only if it holds across a hundredfold band around it. [CLAIM-157](../claims.d/CLAIM-157.md)
  predicts that a form which compensates clears τ; the rival, [CLAIM-904](../claims.d/CLAIM-904.md)'s,
  that the cluster and the kink compensate and do not. A two-block control
  and a one-way drive must pass, and an incoherent population must fail.
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: CASE-334 CLAIM-157 CLAIM-904 CLAIM-167 ADR-tmpzir9r — Proposed; the study this revises, the claims it tests or uses as a control, and the decision it applies -->

# CASE-tmpxzjhu: Pre-registration: closed-mode test with noise

## Why a second design

[CASE-334](CASE-334.md) measured κ and the block ratio ρ on noise-free models. [CLAIM-157](../claims.d/CLAIM-157.md)
asks whether ρ clears τ, and [CLAIM-154](../claims.d/CLAIM-154.md) defines τ through the variance of an
estimate, τ² = ln(s²/σ²). A noise-free model has no estimate, so τ was
undefined, and the run of 2026-12-09 (pull request dmarx/nucleation#1082)
had to propose two thresholds after the ratios were known. Adding weak
noise and estimating the interaction from the trajectories makes σ²
measured rather than chosen. Only s², the prior variance, is left to fix,
and it is fixed here before the run.

## Claim tested

[CLAIM-157](../claims.d/CLAIM-157.md): a combined form is a gap-isolated block, read through its
`defeated_if`: "forms that do compensate and entrain but never clear" the
threshold.

## Competing account

[CLAIM-904](../claims.d/CLAIM-904.md), and [QUESTION-218](../questions.d/QUESTION-218.md)'s collective mode: a form can be closed as a
function of the whole state, compensating and entraining, while no grouping
of its members is set off by its interactions.

## Prediction under each

The statistics are, for each form, κ ([CASE-334](CASE-334.md)'s compensation measure) and
the estimated block ratio ρ̂ = δ̂/ε̂ against τ.

| Form | [CLAIM-157](../claims.d/CLAIM-157.md) predicts | [CLAIM-904](../claims.d/CLAIM-904.md) predicts |
|---|---|---|
| Kuramoto locked cluster | κ ≥ 0.5 and ρ̂ > τ | κ ≥ 0.5 and ρ̂ ≤ τ |
| φ⁴ kink, h = 0.25 | κ ≥ 0.5 and ρ̂ > τ | κ ≥ 0.5 and ρ̂ ≤ τ |
| Two-block control | κ ≥ 0.5 and ρ̂ > τ | the same |

The cutoff κ ≥ 0.5 is [CLAIM-904](../claims.d/CLAIM-904.md)'s own, "less than half" being its defeat.

## Fixed in advance

- **Models.** [CASE-334](CASE-334.md)'s three, with its parameters: N = 200 Kuramoto
  oscillators at K = 1.9; the overdamped φ⁴ lattice on [−20, 20] at
  h = 1, 0.5 and 0.25; the two-block control at 4/N inside and 0.1/N
  across.
- **Noise.** Additive white noise of strength D on each member's equation.
  Three levels, chosen in the pilot so that the cluster keeps between 90%
  and 100% of its noise-free locked count (156), and the kink's centre
  wanders less than 2 units over the window. The pilot reads only those
  two quantities.
- **Estimate.** The realized interaction matrix, the Jacobian
  Kᵢⱼ cos(θⱼ − θᵢ) for the oscillators and the lattice's linearization for
  the kink, is estimated by least-squares regression of each member's
  increment on the others' states over a window of 200 time units. Its
  posterior covariance comes from the residual noise. δ̂, ε̂ and their
  variance σ² follow by the delta method, checked against a parametric
  bootstrap of 200 draws.
- **Prior.** s² is the variance of the estimated pairwise coefficients
  across all pairs of the population, an empirical-Bayes prior. The band
  is s²/10 to 10·s².
- **Replicates.** 12 seeds per model and noise level. A seed draws the
  noise and, for the oscillators, natural frequencies from a unit Gaussian
  in place of [CASE-334](CASE-334.md)'s quantiles.
- **Budget.** Under one hour of CPU in all.

## Decision rule

For each form, a seed's verdict is:
- **clears**: ρ̂ > τ at every s² in the band;
- **fails**: ρ̂ ≤ τ at every s² in the band;
- **depends on the prior**: otherwise.

Over the 12 seeds at all three noise levels:
- **[CLAIM-157](../claims.d/CLAIM-157.md)'s `defeated_if` is met** if, for the cluster or for the kink
  at h = 0.25, κ ≥ 0.5 and the verdict is fails in at least 10 of 12 seeds
  at every noise level.
- **[CLAIM-157](../claims.d/CLAIM-157.md) is supported for that form** if κ ≥ 0.5 and the verdict is
  clears in at least 10 of 12 seeds at every noise level.
- **Otherwise the form is inconclusive.** This includes the case where the
  verdict depends on the prior, or changes with the noise level.

**The owner's alternative.** The run of 2026-12-09 offers a second reading
of the threshold: relative to random sets of the same size. If the owner
adopts it before this run, the decision rule is instead "ρ̂ above the 99th
percentile of 2000 random member sets of the form's size, in 10 of 12
seeds", with the noise arms kept as above. Under that rule s² is not used.
The owner picks one rule before the run. The other is computed and
reported as secondary, and it decides nothing.

## Positive control

- **The two-block control** must clear τ in at least 10 of 12 seeds, and
  compensate.
- **A one-way drive** must also clear τ. This is ten oscillators driving
  ten others with no return coupling, which [CLAIM-157](../claims.d/CLAIM-157.md) says passes rightly
  ([CLAIM-167](../claims.d/CLAIM-167.md)).

If either fails, the run is inconclusive for [CLAIM-157](../claims.d/CLAIM-157.md). The estimate or the
threshold cannot find a block that is there.

## Negative control

The same population at K = 0.5, below the locking threshold, with a random
set of 156 members in place of the cluster. It must show κ < 0.5 and fail τ
in at least 10 of 12 seeds. If it clears τ or compensates, the test is
finding forms where there are none, and the run is inconclusive.

## Exploratory

Reported, and deciding nothing:
- transfer entropy as a closure measure;
- the flux arm of [QUESTION-219](../questions.d/QUESTION-219.md);
- the kink's shape mode as a timing for entrainment.

The table above stands whatever these show.

## What is not decided here

The choice between the two threshold rules, before the run, is the owner's.
So is the status of the claims afterwards.
