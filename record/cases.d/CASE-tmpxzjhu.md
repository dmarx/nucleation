---
status: Proposed
title: 'Pre-registration: necessity and sufficiency of the block test, with noise'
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
  The pre-registration of [LEAD-083](../leads.d/LEAD-083.md)'s next run, under [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md). It
  follows the owner's split of [CLAIM-157](../claims.d/CLAIM-157.md) into a necessity claim and a
  sufficiency claim, and tests three things. Is an absolute gap at
  [CLAIM-154](../claims.d/CLAIM-154.md)'s threshold necessary for a combined form? Is relative
  separation on realized interaction necessary ([CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md))? Is a gap
  sufficient ([CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md))? It reruns [CASE-334](CASE-334.md)'s kink, Kuramoto cluster
  and block control with weak noise, so that the interaction is estimated
  and τ is defined, and it adds a diffusive block as the test of
  sufficiency. Each arm fixes its rule, its controls and its prediction in
  advance. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-334 CLAIM-157 CLAIM-904 CLAIM-167 CLAIM-tmplvfgm CLAIM-tmpktvg0 ADR-tmpzir9r — Proposed or new; the study this revises, the claims it tests or uses as a control, and the decision it applies -->

# CASE-tmpxzjhu: Pre-registration: necessity and sufficiency of the block test, with noise

## Why a second design

[CASE-334](CASE-334.md) measured κ and the block ratio ρ on noise-free models. [CLAIM-157](../claims.d/CLAIM-157.md)
asks whether ρ clears τ, and [CLAIM-154](../claims.d/CLAIM-154.md) defines τ through the variance of an
estimate, τ² = ln(s²/σ²). A noise-free model has no estimate, so τ was
undefined. The run of 2026-12-09 (pull request dmarx/nucleation#1082) had
to propose two thresholds after the ratios were known.

Adding weak noise and estimating the interaction from the trajectories
makes σ² measured rather than chosen. Only s², the prior variance, is left
to fix, and it is fixed here before the run.

**Why this pre-registration replaces a single verdict with three arms.**
The two thresholds of 2026-12-09 answer different questions. On 2026-12-09
the owner split [CLAIM-157](../claims.d/CLAIM-157.md) into a necessity claim and a sufficiency claim,
on the ground that a passive witness can judge only necessity ([CLAIM-414](../claims.d/CLAIM-414.md),
[CLAIM-1175](../claims.d/CLAIM-1175.md)). Each threshold now has its own claim and its own arm.

## Claims tested

- **Arm 1:** [CLAIM-157](../claims.d/CLAIM-157.md)'s necessity half, read absolutely. A combined form
  clears [CLAIM-154](../claims.d/CLAIM-154.md)'s threshold on its realized interaction.
- **Arm 2:** [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md). A combined form is more separated on realized
  interaction than random groups of its size.
- **Arm 3:** [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md). Clearing the threshold is not sufficient: a
  gap-isolated block can fail to compensate.

The competing accounts are the negations, and [CLAIM-904](../claims.d/CLAIM-904.md)'s reading for
arm 1.

## Fixed in advance

**Models.**
- [CASE-334](CASE-334.md)'s three, with its parameters:
  - N = 200 Kuramoto oscillators at K = 1.9;
  - the overdamped φ⁴ lattice on [−20, 20] at h = 1, 0.5 and 0.25;
  - the two-block control, at 4/N inside and 0.1/N across.
- For arm 3, a **diffusive block**: 20 units with first-order dynamics.
  - Coupling: diffusive, 4/N inside the block and 0.1/N to 20 outside
    units.
  - No restoring force: the dynamics have no term that pulls the units
    back to a set state.
  - Task variable: the block's mean deviation from its unloaded state.

**Noise.** Additive white noise of strength D on each member's equation.
Three levels are set in a pilot, which reads only these quantities:
- the cluster keeps between 90% and 100% of its noise-free locked count of
  156;
- the kink's centre wanders less than 2 units over the window.

**Estimate.**
- The realized interaction matrix is estimated by least-squares regression
  of each member's increment on the others' states, over a window of 200
  time units. For the oscillators it is the Jacobian Kᵢⱼ cos(θⱼ − θᵢ); for
  the kink, the lattice's linearization.
- Its posterior covariance comes from the residual noise. δ̂, ε̂ and the
  variance σ² of ρ̂ = δ̂/ε̂ follow by the delta method, checked against a
  parametric bootstrap of 200 draws.

**Prior and threshold (arm 1).**
- s² is the variance of the estimated pairwise coefficients across all
  pairs of the population, an empirical-Bayes prior.
- τ is computed across the band s²/10 to 10·s².

**Null (arm 2).** 2000 random member groups of the form's size, drawn
from the same population. For the kink, the segments are 6 and 12 units
long, set here because [CASE-334](CASE-334.md)'s short segments and the longer ones of
2026-12-09 disagreed. Each segment is compared with the vacuum segments of
the same length.

**Compensation.** κ as in [CASE-334](CASE-334.md), with "compensates" meaning κ ≥ 0.5.
That is [CLAIM-904](../claims.d/CLAIM-904.md)'s cutoff.

**Replicates.** 12 seeds per model and noise level. A seed draws the noise
and, for the oscillators, natural frequencies from a unit Gaussian in place
of [CASE-334](CASE-334.md)'s quantiles.

**Budget.** Under one hour of CPU in all.

## Arm 1: is an absolute gap necessary?

**Rule.** A seed's verdict for a form is:
- **clears**: ρ̂ > τ at every s² in the band;
- **fails**: ρ̂ ≤ τ at every s² in the band;
- **depends on the prior**: otherwise.

**Decision.**
- **Necessity is defeated** if, for the cluster or the kink at h = 0.25,
  κ ≥ 0.5 and the verdict is fails in at least 10 of 12 seeds at every
  noise level.
- **Necessity is supported** for a form if κ ≥ 0.5 and the verdict is
  clears in at least 10 of 12 seeds at every noise level.
- **Otherwise** the arm is inconclusive for that form.

**Predicted.** [CLAIM-904](../claims.d/CLAIM-904.md)'s reading predicts defeat for the cluster. From
its noise-free ratio of 0.81 the cluster clears τ only if s²/σ² < 1.9, and
a window of 200 time units should shrink σ² far below that.

**Positive controls.** Both must clear in at least 10 of 12 seeds, and the
two-block control must also compensate. If either fails, the arm is
inconclusive.
- the two-block control;
- a one-way drive: ten oscillators driving ten others with no return
  coupling, which [CLAIM-157](../claims.d/CLAIM-157.md) lets pass ([CLAIM-167](../claims.d/CLAIM-167.md)).

## Arm 2: is relative separation necessary?

**Rule.** For each seed, a form "is separated" if its ρ̂ lies above the
99th percentile of the null.

**Decision.**
- **[CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md) is defeated** if the cluster or the kink at either
  segment length has κ ≥ 0.5 and is not separated, in at least 10 of 12
  seeds at every noise level.
- **It is supported** if both forms are separated in at least 10 of 12
  seeds at every noise level, and the negative control passes.
- **Otherwise** the arm is inconclusive.

**Negative control: is the condition empty?** In the population at
K = 0.5, below the locking threshold, take the 156 oscillators nearest in
natural frequency. They are selected by a dynamic criterion and are not a
form. They must show κ < 0.5, and must fail to be separated in at least 10
of 12 seeds. If they are separated as often as the forms, the condition
rules nothing out. Then [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md) is withdrawn as uninformative, not
defeated, as its own `defeated_if` says.

**Positive control.** The two-block control must be separated in at least
10 of 12 seeds.

## Arm 3: is a gap sufficient?

**Rule.** The diffusive block is a counterexample to sufficiency if it
clears τ (arm 1's rule) and has κ < 0.5.

**Decision.**
- **[CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md) is supported** if the diffusive block is a
  counterexample in at least 10 of 12 seeds at every noise level.
- **It is not supported by this arm** if the block compensates or fails to
  clear τ. That does not defeat it, since one model class cannot show
  sufficiency.

**Positive control.** The two-block control clears τ and compensates. This
is the case where a block is also a form, and it shows the two measures can
agree.

**Predicted.** κ ≤ 0. With one member held displaced, diffusion pulls the
others toward it.

## Exploratory

Reported, and deciding nothing:
- transfer entropy as a closure measure;
- the flux arm of [QUESTION-219](../questions.d/QUESTION-219.md);
- the kink's shape mode as a timing for entrainment.

## What is not decided here

The claims' statuses afterwards are the owner's. So is whether [CLAIM-157](../claims.d/CLAIM-157.md) is
superseded by [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md) and [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md).

## Review

Reviewed by the owner on 2026-12-09: "the three arms look fine, go ahead
and supersede claim-157 and launch the new experiment". The main run may
start. Under [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md), the executed study cites this design and
reports every deviation from it.

## Note of 2026-12-09: run, all three arms inconclusive

<!-- inactive-ok-block: CASE-tmp762d6 — new; the executed study, filed by the lead's run of 2026-12-09 -->
[CASE-tmp762d6](CASE-tmp762d6.md) is the run of this design. Each arm's positive control failed:
- **Arm 1.** The two-block control clears in 1, 0 and 0 seeds of 12, and
  the one-way drive in 0, 0 and 0.
- **Arm 2.** The block control is separated in 11, 11 and 4 seeds. The
  negative control's κ < 0.5 holds in 9, 5 and 7.
- **Arm 3.** Its control is arm 1's block.

So under this design's rules every arm is inconclusive. The open
parameters were fixed before the run, and the executed study lists them.
One crash was fixed and the crashed runs repeated: a conjugate eigenvalue
pair gives δ̂ = 0, and that fix cannot move a verdict.

The run also brought two features of the design to light. Neither was
changed:
- s² and σ² are in different units, so τ depends on the time unit.
- One 200-unit window leaves each coefficient of an N × N estimate with
  more noise than the oscillators' couplings carry.
