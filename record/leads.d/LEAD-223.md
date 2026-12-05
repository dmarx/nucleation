---
number: 223
status: Open
formerly:
- LEAD-tmphisy8
title: Extend the four-mechanism governance model with a protected anchor placed
  by a party with interests in what it reads, and measure how far correction answers
  to the anchor's placement rather than to the world
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
method:
- formal
tags:
- society-and-governance
- novelty-unchecked
date: '2026-11-23'
line:
- distributed-agency
advances:
- CLAIM-1024
- CLAIM-1185
- QUESTION-523
presupposes:
- LEAD-220
summary: 'A gap of the manuscript governance-of-possibility, §13.7 (GD8): [CASE-390](../cases.d/CASE-390.md)
  cannot show "Anything about who places the beacons. Here the world draws them",
  and for a regulator who places the anchors is who specifies the demands. Extends
  [LEAD-220](LEAD-220.md). The wording is the assistant''s (Claude, in this session); adopting
  it is the owner''s call.'
---

# LEAD-223: Extend the four-mechanism governance model with a protected anchor placed by a party with interests in what it reads, and measure how far correction answers to the anchor's placement rather than to the world

## The idea

In [LEAD-220](LEAD-220.md)'s model, with its miscalibrated protected anchor and
slower survey, let the anchor be placed by a party whose payoff depends on
the population's estimate, against the world-drawn anchor of [CASE-390](../cases.d/CASE-390.md).
Vary the placer's interest, and whether the slower survey is made by a
party independent of the placer ([QUESTION-482](../questions.d/QUESTION-482.md)'s condition).

Measures: late error on ground truth the population never sees, the bias
of the population's estimate toward the placer's interest, and internal
consistency, which [CLAIM-1125](../claims.d/CLAIM-1125.md) predicts stays high whatever the anchor's
error.

## Checks the record can run

- [CLAIM-1185](../claims.d/CLAIM-1185.md) predicts the network converges on the anchor's error. With
  an interested placer, if the error tracks the placer's interest and a
  survey by the same party does not reduce it while an independent survey
  does, protection without independence of placement is shown to fail.
- Negative control: a placer with no interest must reproduce the
  world-drawn case.

The design waits on [LEAD-220](LEAD-220.md)'s model; stage idea.
