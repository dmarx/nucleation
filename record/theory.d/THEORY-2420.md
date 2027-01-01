---
number: 2420
status: Active
formerly:
- THEORY-tmp0gqy5
promote_when: >-
  A reading of the work confirms that Recht and colleagues report the
  accuracy drop on rebuilt test sets, the preserved ordering, and
  attribute the gap to distribution shift rather than adaptive
  overfitting. Whether the account is right is not asserted.
title: 'On new test sets built like the originals, accuracy drops but improvements on CIFAR-10 and ImageNet largely carry over, which points to distribution shift rather than adaptive overfitting'
short_label: "New test sets keep ranks"
statement: >-
  Recht, Roelofs, Schmidt and Shankar rebuilt test sets for CIFAR-10
  and ImageNet by following the original data-collection procedures
  and evaluated many published models on them; accuracy fell by
  several to more than ten percentage points, yet the models' order
  was largely kept and accuracy on the new sets was close to a linear
  function of accuracy on the old, so gains on the original test sets
  mostly transferred; they attribute the drop mainly to the new sets'
  slightly harder distribution, finding no adaptivity gap growing from
  years of reuse, without excluding a roughly constant one
version: 3
history:
- version: 2
  date: '2026-12-08'
  note: >-
    At the promotion review of 2026-12-08 (dmarx/nucleation#1063), the
    statement is corrected: the authors' attribution stated as theirs:
    the distribution gap the primary reason, a constant adaptivity drop
    not excluded (NOTE-2532, p. 11; CASE-475).
- version: 3
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2532), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- learning-theory
- mathematical-statistics
date: '2026-12-04'
source:
- LIT-3447
corroborates:
- CLAIM-1801
summary: >-
  Recht and colleagues, do ImageNet classifiers generalize to ImageNet?
  (2019). The account the record expected to draw from the work, attributed
  at the owner's direction of 2026-12-04 ("file anticipated readings from
  here forward. register the LITs deferred."). It was first stated from the
  assistant's prior knowledge, before the work was read; the reading of
  2026-12-08 ([NOTE-2532](../notes.d/NOTE-2532.md)) confirms it with corrections, which the statement
  carries. The wording is the assistant's (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations THEORY-2619, ARG-306 — Proposed, Rejected or new; entries the readings run of 2026-12-08 cites -->
<!-- pattern-ok-file: retired-citations CLAIM-1749, CLAIM-1801 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2420: On new test sets built like the originals, accuracy drops but improvements on CIFAR-10 and ImageNet largely carry over, which points to distribution shift rather than adaptive overfitting

Recht and colleagues, do ImageNet classifiers generalize to ImageNet? (2019).

## The account, as expected

Recht, Roelofs, Schmidt and Shankar rebuilt test sets for CIFAR-10 and ImageNet by following the original data-collection procedures and evaluated many published models on them; accuracy fell by several to more than ten percentage points, yet the models' order was largely kept and accuracy on the new sets was close to a linear function of accuracy on the old, so gains on the original test sets mostly transferred; they attribute the drop to the new sets' slightly harder distribution rather than to adaptive overfitting from years of reuse.

This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2532](../notes.d/NOTE-2532.md).

## Bearing on the record

It is the negative control A sets against an overly general thesis of benchmark depreciation: [CLAIM-1749](../claims.d/CLAIM-1749.md) takes it as evidence that counting evaluations overestimates adaptive dependence, and [CLAIM-1801](../claims.d/CLAIM-1801.md) needs a fresh evaluation of this kind to separate its three processes.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. Resilience on two benchmarks does not show resilience for benchmarks with different access regimes or communities.

## Note of 2026-12-08: Recht et al. (2019), read

Confirmation of the expected reading. Read in [NOTE-2532](../notes.d/NOTE-2532.md), the work
states every clause: drops of 3–15 points on CIFAR-10 and 11–14 on
ImageNet, the order "almost exactly preserved", new accuracy linear in
original with slopes 1.69 and 1.11 (bootstrap intervals above 1), and the
drop attributed to the distribution gap, "the lack of diminishing returns
in our experiments points towards the distribution gap as the primary
reason" (p. 12). One precision the statement leaves out: the authors say
their experiments "do not exclude all variants" of adaptive overfitting,
in particular a roughly constant drop for every model (p. 11), and on
ImageNet the gap is in fact close to constant ([CASE-475](../cases.d/CASE-475.md)). So the work
shows gains transferred and no growing adaptivity gap, not that the
adaptivity gap is zero; an i.i.d. split ([THEORY-2619](THEORY-2619.md)) can show that.
The promote_when is met, by a reading independent of the prior knowledge
that filed this account; promotion is the owner's. `corroborates`
[CLAIM-1801](../claims.d/CLAIM-1801.md) is added: the reading is independent evidence for the claim's
requirement of fresh evaluations ([ARG-306](../arguments.d/ARG-306.md)).
