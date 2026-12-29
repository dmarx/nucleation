---
number: 127
status: Open
formerly:
- QUESTION-tmpm1wok
title: 'Beyond the common-descent verdict and a Euclidean-budgeted residual on the orbits of symmetries that are diffeomorphisms of the parameters, which diagnoses of frustration among a learner''s demands survive quotienting by function-preserving symmetries, which belong only to an update geometry, and which only to a particular training organization with its optimizer?'
short_label: "Frustration invariants?"
version: 4
history:
- version: 2
  date: '2026-10-27'
  note: >-
    Narrowed under ADR-049 at the status review of 2026-10-27. The
    part about smooth changes of chart is QUESTION-286, Answered
    by CLAIM-366. This question keeps function-preserving symmetries
    and trajectories.
- version: 3
  date: '2026-11-11'
  note: >-
    A note of 2026-11-11 records the partial answers filed since the
    body was written: CLAIM-629, on whether common descent and a
    Euclidean residual are constant on the orbits of the three
    symmetries the body names, and CLAIM-555, which says the
    compatibility complex is unchanged by quotienting and that it
    "answers QUESTION-127 for this diagnosis" (a defect listed in the
    curation entry of 2026-11-10). Both are Proposed, so under ADR-049
    the question is not split and its status stays Open. No other
    change.
- version: 4
  date: '2026-11-20'
  note: >-
    Split under ADR-049 at the status review's ruling (the owner delegated
    these rulings), now that CLAIM-629 is Active. The answered part, whether
    the common-descent verdict and a Euclidean-budgeted residual are
    constant on the orbits of a symmetry that is a diffeomorphism of the
    parameters, is QUESTION-499, answered by CLAIM-629. This question
    narrows to the rest. The old title was "Which diagnoses of frustration
    among a learner's demands survive quotienting by function-preserving
    symmetries, which belong only to an update geometry, and which only to
    a particular training organization with its optimizer?"
tags:
- information-geometry
- loss-landscapes
- representation-learning
date: '2026-10-18'
line: learned-structure
summary: >-
  A34 §6G of the exchange of 2026-10-17: "When do two functionally
  equivalent parameterizations yield equivalent frustration diagnoses?"
  The owner, at U35: "interesting question, double click on this." A35
  answered the first-order coordinate case, filed as [CLAIM-366](../claims.d/CLAIM-366.md): the
  common-descent test is chart-invariant, gradient cosines are not, and a
  budgeted test needs the metric pulled back. The rest is open: function-
  preserving symmetries, which are not charts of one space, and training
  trajectories, where "same current function ≠ same learning dynamics".
  An answer sorts each diagnosis by what it is a property of.
---

# QUESTION-127: Beyond the common-descent verdict and a Euclidean-budgeted residual on the orbits of symmetries that are diffeomorphisms of the parameters, which diagnoses of frustration among a learner's demands survive quotienting by function-preserving symmetries, which belong only to an update geometry, and which only to a particular training organization with its optimizer?

## Why it is a question

A34 §6G: "A raw parameter gradient, gradient angle, or norm value can
depend on the chosen coordinates." "An architecture-sensitive modular norm
is more informative than an arbitrary Euclidean parameter norm, but it is
still a specified geometry; it is not automatically invariant under every
function-preserving reparameterization." A34: "Without it, some supposed
differences in organizational strain may reflect coordinate choices rather
than different learning dynamics." The owner, at U35: "interesting
question, double click on this."

A35 §2 sorted five diagnostics:

| Diagnostic | A35's expected invariance |
|---|---|
| Pairwise Euclidean gradient angles | Not invariant under general reparameterization |
| Common strict first-order descent, all tangent directions allowed | Invariant under smooth invertible coordinate changes |
| Budgeted feasibility, update geometry transported | Locally invariant under the same changes |
| Actual finite-step trajectories | Not necessarily invariant unless the update rule and its state transform too |
| Feasibility of specified changes to the represented function | Invariant under function-preserving parameterization, with the function class and allowed changes fixed |

[CLAIM-366](../claims.d/CLAIM-366.md) proves the first three rows. It does not answer the
question, for two reasons.

- **Function-preserving symmetries are not charts.** Permuting hidden
  units, rescaling across a ReLU, or the orthogonal map on a transformer's
  residual stream ([THEORY-112](../theory.d/THEORY-112.md)) relate distinct points that compute the
  same function. Quotienting by them ([CLAIM-263](../claims.d/CLAIM-263.md)'s protocol) is not a
  diffeomorphism of one parameter space, and at singular points the Fisher
  metric that would supply a principled geometry is degenerate
  ([THEORY-082](../theory.d/THEORY-082.md); [CLAIM-305](../claims.d/CLAIM-305.md): a blow-up adds no observation). Whether a
  frustration verdict is constant on symmetry orbits is open.
- **Trajectories carry the optimizer.** A35: "two parameterizations can
  compute the same current function while yielding different future
  trajectories under SGD, Adam, weight decay, or another fixed optimizer."
  And: "If we are evaluating an actual training system, optimizer
  dependence is part of what we're trying to explain—not necessarily a
  nuisance to quotient away."

A39 §5 restated it as an open question: "Which frustration diagnoses
survive reparameterization or quotienting by function-preserving
symmetries?" A40 §3.5 split it into three invariances: coordinates,
function-preserving symmetries, and future learning dynamics.

## What would count as an answer

For each diagnosis in use (the compatibility complex of [CLAIM-347](../claims.d/CLAIM-347.md),
the residual Φ_r of [CLAIM-365](../claims.d/CLAIM-365.md), governance regret, modular
localization), a statement of which group it is invariant under, with a
proof or a counterexample, and so whether it is a property of the
represented function, of a chosen update geometry, or of one training
organization with its optimizer. A40 §3.5 named the target: "Determine
which frustration diagnoses are properties of the represented function,
which belong to an update geometry, and which belong to a particular
training organization."

## Note of 2026-10-27: the coordinate part split off

The status review of this date split this question under [ADR-049](../decisions.d/ADR-049.md). Changes
of chart are [QUESTION-286](QUESTION-286.md), Answered by [CLAIM-366](../claims.d/CLAIM-366.md). This question keeps
what is still open: function-preserving symmetries, which are not charts
of one space, and trajectories, which carry the optimizer.

## Note of 2026-11-11: partial answers filed since

Two claims filed after this body was written answer part of what it
leaves open, for the function-preserving symmetries and not for
trajectories.

- [CLAIM-629](../claims.d/CLAIM-629.md) (Proposed, demonstrated) takes up "Whether a frustration
  verdict is constant on symmetry orbits" for the three symmetries named
  above, each a linear isomorphism of the parameters. The common-descent
  verdict is constant on their orbits. A frustration residual budgeted in
  a fixed Euclidean norm is constant along permutations and orthogonal
  maps and changes along rescalings across a ReLU. It does not cover a
  symmetry that is not a diffeomorphism, such as a blow-up ([CLAIM-305](../claims.d/CLAIM-305.md)).
- [CLAIM-555](../claims.d/CLAIM-555.md) (Proposed) adds that the compatibility complex is unchanged
  by any bijection of the parameters, so by quotienting function-preserving
  symmetries, and says this "answers QUESTION-127 for this diagnosis".

Neither speaks to trajectories, which carry the optimizer, or to
governance regret or modular localization. Both are Proposed, so under
[ADR-049](../decisions.d/ADR-049.md) the question is not split and stays Open.

## Note of 2026-11-20: the orbit part split off

[CLAIM-629](../claims.d/CLAIM-629.md) went Active at the status review of this date, so the part of
this question it answers is split off under [ADR-049](../decisions.d/ADR-049.md) as [QUESTION-499](QUESTION-499.md):
on the orbits of a function-preserving symmetry that is a diffeomorphism of
the parameters, the common-descent verdict is constant, and a residual
budgeted in a fixed Euclidean norm is constant where the symmetry's
derivative is orthogonal and can change along rescalings. What stays here:
symmetries that are not diffeomorphisms, such as blow-ups ([CLAIM-305](../claims.d/CLAIM-305.md)); the
compatibility complex ([CLAIM-555](../claims.d/CLAIM-555.md), still Proposed), governance regret and
modular localization; and trajectories, which carry the optimizer.
