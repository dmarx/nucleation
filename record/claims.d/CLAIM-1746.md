---
number: 1746
status: Proposed
formerly:
- CLAIM-tmpdl9xj
title: 'The change in a learner''s coverage splits into a readiness gain and a shift in which questions it meets, so apparent competence can fall as its frontier expands and rise with no gain'
short_label: "Learning can look worse"
statement: >-
  With coverage C(z, μ) = E_{q∼μ}[r(z, q)] on a common comparison space,
  the change in coverage when an acquisition moves a learner from (z, μ_z)
  to (z_a, μ_a) is exactly the readiness gain C(z_a, μ_a) − C(z, μ_a) plus
  the distribution shift C(z, μ_a) − C(z, μ_z); the second term can be
  negative while the first is positive, so a decline in observed success
  can accompany genuine development that exposes the learner to harder
  questions, and positive while the first is zero, so a learner can raise
  its observed success by redirecting inquiry toward questions it already
  answers well
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the telescoping identity; or a showing that, for the
  learners measured, readiness cannot be put on a common comparison space
  across the two distributions, so that the decomposition is undefined.
version: 1
tags:
- learning-theory
- psychometrics
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
rests_on:
- CLAIM-1575
uses:
- TERM-226
bears_on:
- QUESTION-558
summary: >-
  A's, from §7 of the second turn of the exchange on developmental active
  learning the owner pasted on 2026-12-04, with the safeguard of §8 of the
  first turn, and drawing an analogy with performative prediction
  ([LIT-1336](../literature.d/LIT-1336.md)). The identity is a telescoping sum. A's measurement
  principle: "A decline in apparent competence can accompany the expansion
  of an inquiry frontier." [CLAIM-1575](CLAIM-1575.md) already says a capability's utility
  is not the change in total coverage; this splits that change. The
  example is the assistant's, checked with python3 -I. The wording is A's;
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations TERM-226 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1746: The change in a learner's coverage splits into a readiness gain and a shift in which questions it meets, so apparent competence can fall as its frontier expands and rise with no gain

## The identity

ΔC = C(z_a, μ_a) − C(z, μ_z)
   = [C(z_a, μ_a) − C(z, μ_a)] + [C(z, μ_a) − C(z, μ_z)].

The first term is the readiness gain, measured at the new distribution. It
is [CLAIM-1575](CLAIM-1575.md)'s utility U and the integrand of [TERM-226](../terms.d/TERM-226.md). The second term is
the shift, valued at the old readiness. It needs readiness defined on
questions the old organization never met. Where no admissible procedure
could address them, that readiness is zero.

## A worked case (the assistant's, checked with python3 -I on 2026-12-04)

Take [CLAIM-1575](CLAIM-1575.md)'s setting: readiness (0.8, 0.7, 0) on three questions,
with μ_z = (0.5, 0.5, 0). An acquisition opens q3 with readiness 0.4 and
moves μ to (0.35, 0.35, 0.30).
- The readiness gain is +0.12.
- The shift is −0.225.
- Observed coverage falls from 0.75 to 0.645, though the learner gained.

If instead nothing is acquired and inquiry drifts to (0.8, 0.2, 0),
coverage rises by 0.03 with zero gain.

## What follows

Measure the difficulty and composition of the questions a learner meets,
not only the share it answers. This matters in self-play and pretraining,
where the learner partly chooses its questions.

## The analogy

In performative prediction ([LIT-1336](../literature.d/LIT-1336.md)) deploying a model shifts the
distribution it predicts. Here acquiring a capability shifts the
distribution it is used on. The decomposition does not depend on the
analogy.
