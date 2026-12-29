---
number: 2436
status: Proposed
formerly:
- THEORY-tmpbstvu
promote_when: >-
  A second reading confirming Example 1 and its limit (§3.2, App. A),
  EPIG's definition with p* supplied by the practitioner (§4, §4.1), and
  the comparisons of §5 (Figs. 4–7), the gap largest on Redundant MNIST.
title: 'Information about a model''s parameters can grow without limit while information about its predictions vanishes, so acquisition should target predictions on a supplied target distribution'
short_label: "Parameter info misleads"
statement: >-
  Bickford Smith and colleagues show that the expected information a label
  gives about a model's parameters (BALD) can grow without bound while the
  information it gives about predictions on inputs of interest goes to
  zero, and propose EPIG, the expected mutual information between a
  candidate's label and the label of a target input drawn from a fixed
  target input distribution the practitioner supplies, which in their
  classification experiments matches or beats BALD, most of all when the
  pool holds many inputs irrelevant to the target
version: 1
warrant: empirical
defeated_if: >-
  An error in Example 1, so that predictive information cannot vanish
  while BALD diverges; or a rerun of the §5 experiments in which BALD
  matches EPIG on pools with many irrelevant inputs.
tags:
- probabilistic-modeling
- learning-theory
date: '2026-12-04'
source:
- LIT-3506
bears_on:
- QUESTION-558
- QUESTION-495
summary: >-
  Bickford Smith et al. (2023), [LIT-3506](../literature.d/LIT-3506.md), read in [NOTE-2442](../notes.d/NOTE-2442.md).
  Empirical: one demonstrated example and classification experiments. The
  target distribution is fixed by the practitioner, so the criterion is
  [CLAIM-1575](../claims.d/CLAIM-1575.md)'s present-distribution special case; the endogenous-target
  extension proposed in the exchange on developmental active learning the
  owner pasted on 2026-12-04 is not in the paper.
---

# THEORY-2436: Information about a model's parameters can grow without limit while information about its predictions vanishes, so acquisition should target predictions on a supplied target distribution

## Source

Bickford Smith, F., Kirsch, A., Farquhar, S., Gal, Y., Foster, A., & Rainforth, T. (2023). Prediction-oriented Bayesian active learning. AISTATS, PMLR 206. arXiv:2304.08151. Read in [NOTE-2442](../notes.d/NOTE-2442.md).

## What was shown

That parameter information and predictive information come apart (Example
1), and that a criterion on predictive information beats or matches BALD in
classification experiments.

## What it does not show

- That EPIG is optimal, or near-optimal over a sequence of acquisitions.
- Anything about a target distribution that responds to what the learner
  acquires.
