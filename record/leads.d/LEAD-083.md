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
summary: >-
  The direct defeat test of [CLAIM-157](../claims.d/CLAIM-157.md). Named in [QUESTION-218](../questions.d/QUESTION-218.md) and
  [QUESTION-219](../questions.d/QUESTION-219.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: CASE-tmpcoxc6 CLAIM-tmpe4geg CLAIM-tmpeiyb7 — new; the threshold study of 2026-12-09 and its two alternative verdicts -->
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

## Note of 2026-12-09: τ, and a measured closure

The second run took the self-contained part of what remained: setting τ,
and a measured closure for both modes ([CASE-tmpcoxc6](../cases.d/CASE-tmpcoxc6.md)). The record defines
τ by τ² = ln(s²/σ²) ([CLAIM-154](../claims.d/CLAIM-154.md), [TERM-046](../terms.d/TERM-046.md)). That needs a posterior, which a
noise-free model lacks, and a prior, which [CLAIM-154](../claims.d/CLAIM-154.md) calls an input. So the
record does not fix τ here, and choosing it is the owner's. The two-block
control does not fix it: any τ between 0.68 and 40 classifies it rightly,
and the cluster's 0.81 lies inside that range. Two principled readings
are filed as alternatives. A ([CLAIM-tmpe4geg](../claims.d/CLAIM-tmpe4geg.md)): an absolute
unit-information threshold, τ² = ln n, as [CASE-347](../cases.d/CASE-347.md) priced its own test.
The cluster's 0.81 then fails at every n ≥ 2, and at h = 0.25 the kink is
not singled out for any n. B ([CLAIM-tmpeiyb7](../claims.d/CLAIM-tmpeiyb7.md)): a threshold against member
sets of the same size. The cluster then stands out from all of 2000 random
sets (0.81 against at most 0.33), and the kink stands out from vacuum
segments by a factor that does not shrink with h. A linear-Gaussian
transfer entropy finds neither mode closed: 0.13 nats into the cluster's
order parameter from the drifting oscillators, and 0.09 into the kink's
position from its shape. Neither is lower than the contrasts.

What remains: the flux arm ([QUESTION-219](../questions.d/QUESTION-219.md)); entrainment for a field
excitation (a breather or an underdamped shape mode); sweeps of noise,
load size and coupling; and the owner's choice between A and B. The
lead's status and stage are the owner's.
