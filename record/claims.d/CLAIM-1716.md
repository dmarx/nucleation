---
number: 1716
status: Proposed
formerly:
- CLAIM-tmp4119m
title: 'Adding tests that probe directions an evaluation already probes cannot raise its resolution of causal models'
short_label: "Retesting adds no detail"
statement: >-
  The resolution with which a family of developmental tests tells causal
  models apart is fixed by its separation modulus, the least predictive
  difference it shows between models at a given causal distance; a test
  whose predictions, across the model class, are determined by tests
  already in the family cannot raise that modulus, so an evaluation can be
  enlarged and made more precise without resolving any further causal
  distinction, and the number of its items is not its resolution
role: thesis
warrant: demonstrated
defeated_if: >-
  A model class, a family of tests and an added test whose predictions are
  a function of the family's for every model in the class, such that
  adding it raises the separation modulus at some causal distance.
version: 1
tags:
- causality
- cognition
- mathematical-statistics
date: '2026-12-04'
line:
- learning-and-inquiry
- formal-apparatus
rests_on:
- CLAIM-1776
bears_on:
- QUESTION-575
summary: >-
  A's §§3, 4 and 6 in the second turn of the exchange whose first turn was
  filed on 2026-12-03, pasted by the owner on 2026-12-04: "Increasing the
  number of test questions does not necessarily increase the resolution
  with which we interrogate the learner's causal understanding. We may
  simply be probing the same directions repeatedly." The statement makes
  A's tomography analogy exact. In the linear case, tests in the span of
  those already given leave the least eigenvalue of the intervention
  second moment unchanged (checked). The wording is A's, made exact by the
  assistant (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1776 — Proposed; the bound this claim's modulus comes from -->

# CLAIM-1716: Adding tests that probe directions an evaluation already probes cannot raise its resolution of causal models

## A's argument

"An evaluation apparatus can be poorly conditioned for distinguishing
causal models, even when it produces extremely precise behavioral
measurements." Poorly conditioned evaluation: "Many similar probes leave
causal alternatives indistinguishable." Well conditioned: "Complementary
probes constrain different causal distinctions." The relevant issue is
"whether the tests span the consequential distinctions of interest".

A draws a reversal from it. A model "exceptionally accurate when
predicting the consequences of experiences similar to the ones it already
encounters" may show "excellent developmental prediction within a narrow
subspace" and little about its wider causal understanding. "The
experimenter's job is therefore to select formative interventions that
expose otherwise unresolved causal directions", which is an active-learning
problem whose object "is the learner's acquired causal organization".
There are "two simultaneous inquiries": the learner's into its world, and
the researcher's into the model the learner acquires.

## Why it holds

The separation modulus is
ω_T(r) = inf { d_T(M₁, M₂) : d_causal(M₁, M₂) ≥ r }
([CLAIM-1776](CLAIM-1776.md), version 2). Suppose an added test's predictions are a
function of the family's for every model. Then two models that agree on
the family agree on it too. And the d_T of models within δ on the family
grows only by however that function amplifies δ. For the linear case,
with tests as intervention directions: three collinear tests in two
dimensions give λ_min(Σ_u) = 0, and so no bound (checked with `python3 -I`,
2026-12-04).

## What it does not say

That precision is worthless. A measurement's noise still enters the
error E. The claim is that it enters the numerator, while the
evaluation's design sets the denominator.
