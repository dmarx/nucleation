---
number: 1508
status: Active
formerly:
- CLAIM-tmpkgomx
title: 'Under continuing fresh supply, recirculation bounds the odds unless a class is supercritical'
statement: >-
  In the owner's feed model with new content arriving at rates u_X and u_Y
  and each item of a class reproduced, by resharing, at a mean rate R per
  generation, the stationary composition of what circulates is u/(1 − R)
  for each class, so the odds of X over Y settle at (u_X/u_Y)(1 − R_Y)/(1 −
  R_X), bounded however long it runs, while R < 1 for both; the odds grow
  geometrically, as (q_X/q_Y)^t, only for one cohort of content followed
  through t generations, or without bound when R_X ≥ 1 and R_X > R_Y, the
  supercritical
  case that the spectral radius of A28's propagation matrix decides
version: 2
history:
- version: 2
  date: '2026-11-29'
  note: >-
    Promoted to Active at the status review's ruling; the owner asked for
    this audit on 2026-11-29 and assents by merging (ADR-057). The
    statement's "or without bound when R_X ≥ 1," becomes "or without bound
    when R_X ≥ 1 and R_X > R_Y,": at R_X = R_Y = 1 both classes grow
    linearly and the odds tend to u_X/u_Y. The derivation was re-checked
    step by step: the fixed point u/(1 − R), the limits 1.333, 3 and 5.5,
    and sixty iterations giving 3.000 at 0.8 and 0.4, against controls (a
    cohort with no fresh supply growing as (R_X/R_Y)^t; linear growth at R
    = 1). It has no premises, no objection is filed against it, and nothing
    on the record meets a defeat condition.
role: counter
warrant: demonstrated
tags:
- probabilistic-modeling
- network-science
date: '2026-11-28'
line:
- organizational-affect
- formal-apparatus
objects_to:
- CLAIM-1497
summary: >-
  Gap fill on A25 §7 and A26 §9 of the exchange "Explain Questions Answer
  Game" (ChatGPT, 2026-11-28), which state that "every generation of
  recirculation doubles the odds" of a class reshared twice as often, with
  the formula (q_X/q_Y)^t, while the same model's incoming rate λ_i = u_i +
  Σ_j W_ij s_j includes newly introduced content u. With u > 0 the feed's
  composition does not grow geometrically. It narrows the second clause of
  [CLAIM-1497](CLAIM-1497.md), not its conclusion that exposure skews with no taste
  changing: the bounded odds can still be large, 3 for R_X = 0.8 and R_Y =
  0.4, 5.5 for 0.9 and 0.45. Checked with python3 -I. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1497 CLAIM-1505 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1508: Under continuing fresh supply, recirculation bounds the odds unless a class is supercritical

## The gap

A25 §3 writes the incoming rate of content x at node i as λ_i(x) = u_i(x) +
Σ_j W_ij s_j(x), "where u_i represents newly introduced content". A25 §7 and
A26 §9 then say the odds of X over Y grow by q_X/q_Y every generation. That
holds for content introduced once and followed as a cohort. It does not hold
for what a feed contains while new content keeps arriving.

## The derivation

Homogeneous mixing, one generation per step. Let F_t be the amount of a class
circulating at step t, u its fresh supply per step, and R its mean number of
reshares per item per generation (in A28 §5's terms, R is the spectral radius
of the class's propagation matrix). Then F_{t+1} = u + R F_t, so for R < 1,
F_t → u/(1 − R), and the odds are

  F_X/F_Y → (u_X/u_Y) · (1 − R_Y)/(1 − R_X).

With equal supply and R_X = 2R_Y (A's "twice as likely to be reshared"), the
limit is (1 − R_Y)/(1 − 2R_Y): 1.33 at R_Y = 0.2, 3 at 0.4, 5.5 at 0.45. It
diverges as R_X → 1, and for R_X ≥ 1 class X grows without bound whatever the
supply: the propagation matrix's threshold. Iterating the recursion sixty
steps from zero gives 3.000 at R_X = 0.8, R_Y = 0.4, matching the limit
(python3 -I, in the assistant's scratch checks).

## So

The phenomenon A names survives: recirculation alone, with every policy and
taste fixed, multiplies the odds of the favoured class by a factor set by how
near to criticality it is. What fails is the unbounded doubling, except in
the supercritical case, where the feed model and A28 §5's branching
approximation ([CLAIM-1505](CLAIM-1505.md)) say the same thing.
