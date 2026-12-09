---
number: 83
status: Open
formerly:
- LEAD-tmpehwvz
title: 'Measure compensation and entrainment in a mode that is dynamically closed but not a weakly coupled block, to see whether the block test misses a unit'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: metadata
stage: idea
delegation: agent
urgency: high
method:
- empirical
- formal
tags:
- individuation
- complex-systems
- novelty-unchecked
date: '2026-11-19'
line:
- distributed-agency
advances:
- QUESTION-218
- QUESTION-219
- CLAIM-157
- CLAIM-tmplvfgm
- CLAIM-tmpktvg0
operationalized_in:
- CASE-tmpxzjhu
summary: >-
  The direct defeat test of [CLAIM-157](../claims.d/CLAIM-157.md). Named in [QUESTION-218](../questions.d/QUESTION-218.md) and
  [QUESTION-219](../questions.d/QUESTION-219.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: CASE-334 CLAIM-904 — new; LEAD-083's study and claim of 2026-11-22 -->
<!-- inactive-ok-file: CASE-269 CLAIM-157 — Proposed; cited in the backlog audit of 2026-11-19 -->

# LEAD-083: Measure compensation and entrainment in a mode that is dynamically closed but not a weakly coupled block, to see whether the block test misses a unit

## What it would do

Find or simulate a system with a closed mode that is not a gap-isolated
block (a flux pattern or a field excitation), perturb it, and measure
whether it compensates and entrains; [CASE-269](../cases.d/CASE-269.md)'s field testbed could carry
the arm for [QUESTION-219](../questions.d/QUESTION-219.md).

Where the record names it:

- [QUESTION-218](../questions.d/QUESTION-218.md): "If the mode compensates and entrains and the block test
  misses it, that meets [CLAIM-157](../claims.d/CLAIM-157.md)'s defeated_if"
- [QUESTION-219](../questions.d/QUESTION-219.md): "to a system where the block test fails"

## What would count

Compensation and entrainment where the block test sees no unit meets
[CLAIM-157](../claims.d/CLAIM-157.md)'s defeated_if. Their absence says the block is the better unit
and closure tracks something else.

## Note of 2026-11-22: the study run

[CASE-334](../cases.d/CASE-334.md) ran the lead's core arms, about twenty minutes of CPU. A
φ⁴ lattice kink (the field excitation, [CASE-269](../cases.d/CASE-269.md)'s first model) and the locked
cluster of a uniformly coupled Kuramoto population (a collective mode
with an environment) were each loaded and detuned, beside a two-block
control. Members compensate in all three (κ 1.00, 0.97, 1.00), and the
cluster's members entrain (0.91). The block test on members picks out
only the control: the kink's best segment ratio falls as the square of
the lattice spacing, and on coupling constants the cluster scores as
every set of its size does. [CLAIM-904](../claims.d/CLAIM-904.md) states the result.

What remains: the flux arm ([QUESTION-219](../questions.d/QUESTION-219.md)); entrainment for a field
excitation, which needs one with timing, such as an underdamped kink's
shape mode or a breather; noise, other load sizes and coupling
strengths; a measured closure (transfer entropy) for both modes; and
setting τ, without which the cluster's realized ratio of 0.81 has no
verdict. The lead's status and stage are the owner's.

## Note of 2026-12-09: the design pre-registered

<!-- inactive-ok-block: CASE-tmpxzjhu ADR-tmpzir9r — new; the pre-registration, the decision it applies, and the split claims it tests -->
The run of this date (pull request dmarx/nucleation#1082, not yet merged) found
that τ is undefined for [CASE-334](../cases.d/CASE-334.md)'s noise-free models, and could only offer two
thresholds after the ratios were in. Its pre-registration for the next run,
under [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md), is [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md). It adds weak noise, so that [CLAIM-154](../claims.d/CLAIM-154.md)'s
threshold is measured rather than chosen, and it fixes the prior band, the
decision rule and the controls before the run.

On the owner's split of [CLAIM-157](../claims.d/CLAIM-157.md) into a necessity claim and a sufficiency
claim, the pre-registration has three arms:
- absolute necessity, read with [CLAIM-154](../claims.d/CLAIM-154.md)'s threshold;
- relative necessity, [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md), with a negative control for
  emptiness;
- sufficiency, [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md), with a diffusive block that should clear the
  threshold without compensating.

The owner reviews it before the run. Status and stage unchanged.

## Note of 2026-12-09: the three arms run

<!-- inactive-ok-block: CASE-tmp762d6 CASE-tmpxzjhu CLAIM-tmplvfgm CLAIM-tmpktvg0 — new; the executed study, its pre-registration and the claims it tests, filed by the lead's run of 2026-12-09 -->
[CASE-tmp762d6](../cases.d/CASE-tmp762d6.md) ran [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md) as written, in about 14 minutes on
4 cores. It covered 288 runs: eight model settings, 12 seeds and three
noise levels set by the pilot. Every arm is inconclusive under its own
rule, because a positive control failed in each. The two-block control
compensates in every run but clears [CLAIM-154](../claims.d/CLAIM-154.md)'s τ in 1 of 36, and the
one-way drive clears in none. Estimated from one window of 200 time units,
the oscillator models' interaction matrices are noise-dominated, and that
noise inflates the cross-coupling norm about fifty-fold. The kink's
interaction is estimated well. It fails τ in every seed and is separated
from the vacuum at both lengths, but those numbers decide nothing, since
the controls failed. Nothing here moves [CLAIM-tmplvfgm](../claims.d/CLAIM-tmplvfgm.md) or [CLAIM-tmpktvg0](../claims.d/CLAIM-tmpktvg0.md).

What remains:
- A design whose controls can pass, such as a longer window or an
  estimate that uses the model's structure. That needs a new
  pre-registration and the owner's review.
- The exploratory items the design listed: transfer entropy, the flux
  arm of [QUESTION-219](../questions.d/QUESTION-219.md), and the kink's shape-mode timing.

Status and stage unchanged.
