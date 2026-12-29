---
number: 2462
status: Active
formerly:
- THEORY-tmpukerv
promote_when: >-
  A reading of the work confirms that Dwork and colleagues define max-
  information, show that it bounds adaptive overfitting and composes, and
  give Thresholdout with its reuse guarantee. Whether the account is right
  is not asserted.
title: 'Bounded max-information between data and an analysis''s output bounds overfitting, and a holdout consulted only through noisy thresholds can be reused many times'
short_label: "Noisy holdouts reusable"
statement: >-
  Dwork, Feldman, Hardt, Pitassi, Reingold and Roth define the max-
  information between a dataset and the output of an analysis, show
  that bounding it bounds the probability that an adaptively chosen
  analysis behaves on the data as it would not on fresh data, that
  pure differential privacy and short description length both bound it
  and that the bounds compose; their Thresholdout mechanism consults
  the holdout only when the training and holdout estimates differ by
  more than a noisy threshold, then returns a noised holdout value, so
  that many adaptive queries can be checked with a holdout whose size
  grows only logarithmically in the number of queries, given a budget
  of queries whose training estimates are in fact more than τ/2 off
version: 3
history:
- version: 2
  date: '2026-12-08'
  note: >-
    At the promotion review of 2026-12-08 (dmarx/nucleation#1063), the
    statement is corrected: Thresholdout's budget is on queries whose
    training estimate is in fact more than τ/2 off, not on detections
    (Theorem 25), and the max-information bound is for pure differential
    privacy (NOTE-2519, CLAIM-1968).
- version: 3
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2519), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-04'
bears_on:
- QUESTION-196
source:
- LIT-3479
summary: >-
  Dwork and colleagues, generalization in adaptive data analysis and holdout
  reuse (2015). The account the record expected to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It was first
  stated from the assistant's prior knowledge, before the work was read; the
  reading of 2026-12-08 ([NOTE-2519](../notes.d/NOTE-2519.md)) confirms it with corrections, which the
  statement carries. The wording is the assistant's (Claude, in this
  session).
---
<!-- pattern-ok-file: retired-citations CLAIM-1711 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2462: Bounded max-information between data and an analysis's output bounds overfitting, and a holdout consulted only through noisy thresholds can be reused many times

Dwork and colleagues, generalization in adaptive data analysis and holdout reuse (2015).

## The account, as expected

Dwork, Feldman, Hardt, Pitassi, Reingold and Roth define the max-information between a dataset and the output of an analysis, show that bounding it bounds the probability that an adaptively chosen analysis behaves on the data as it would not on fresh data, that differential privacy and short description length both bound it and that the bounds compose; their Thresholdout mechanism consults the holdout only when the training and holdout estimates differ by more than a noisy threshold, then returns a noised holdout value, so that many adaptive queries can be checked with a holdout whose size grows only logarithmically in the number of queries, given a budget of detected overfitting events.

This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2519](../notes.d/NOTE-2519.md).

## Bearing on the record

It carries the proofs that [NOTE-848](../notes.d/NOTE-848.md) found deferred and that [QUESTION-196](../questions.d/QUESTION-196.md) asks to check; [LEAD-362](../leads.d/LEAD-362.md) reads it for them. [CLAIM-1711](../claims.d/CLAIM-1711.md) uses the max-information bound to state a certifiable resolution for a benchmark.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. That a holdout can be protected this way does not show that any community's actual use of a benchmark is so mediated.

## Note of 2026-12-08: Dwork et al. (2015), the STOC and NeurIPS companion papers, read

Confirmation of the expected reading. Read in [NOTE-2519](../notes.d/NOTE-2519.md), the work
states every clause of the statement: max-information is defined
(Definition 10), bounds the probability of any bad event (Theorem 13),
is bounded by pure differential privacy (Theorems 19, 20) and by
description length (Theorem 17), and composes (Theorem 15); Thresholdout
consults the holdout through a noisy threshold and returns a noised
holdout value (Fig. 1), with a guarantee for a holdout logarithmic in m
given the budget (Theorem 25). Two precisions: the budget condition is on
Z_i, the queries whose training estimates are in fact more than τ/2 off,
not on detected events; and the max-information bounds from privacy hold
for pure privacy only. The promote_when is met, by a reading independent
of the prior knowledge that filed this account; promotion is the owner's.
`bears_on` [QUESTION-196](../questions.d/QUESTION-196.md) is added, as this reading carries the theorem the
question asks about.
