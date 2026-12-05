---
number: 2462
status: Proposed
formerly:
- THEORY-tmpukerv
promote_when: >-
  A reading of the work confirms that Dwork and colleagues define max-
  information, show that it bounds adaptive overfitting and composes, and
  give Thresholdout with its reuse guarantee. Whether the account is right
  is not asserted.
title: 'Bounded max-information between data and an analysis''s output bounds overfitting, and a holdout consulted only through noisy thresholds can be reused many times'
statement: >-
  Dwork, Feldman, Hardt, Pitassi, Reingold and Roth define the max-
  information between a dataset and the output of an analysis, show that
  bounding it bounds the probability that an adaptively chosen analysis
  behaves on the data as it would not on fresh data, that differential
  privacy and short description length both bound it and that the bounds
  compose; their Thresholdout mechanism consults the holdout only when the
  training and holdout estimates differ by more than a noisy threshold,
  then returns a noised holdout value, so that many adaptive queries can
  be checked with a holdout whose size grows only logarithmically in the
  number of queries, given a budget of detected overfitting events
version: 1
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-04'
source:
- LIT-3479
summary: >-
  Dwork and colleagues, generalization in adaptive data analysis and
  holdout reuse (2015). The account the record expects to draw from the
  work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred.").
  It is stated from the assistant's prior knowledge of the work. The work
  is unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1711 NOTE-848 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2462: Bounded max-information between data and an analysis's output bounds overfitting, and a holdout consulted only through noisy thresholds can be reused many times

Dwork and colleagues, generalization in adaptive data analysis and holdout reuse (2015).

## The account, as expected

Dwork, Feldman, Hardt, Pitassi, Reingold and Roth define the max-information between a dataset and the output of an analysis, show that bounding it bounds the probability that an adaptively chosen analysis behaves on the data as it would not on fresh data, that differential privacy and short description length both bound it and that the bounds compose; their Thresholdout mechanism consults the holdout only when the training and holdout estimates differ by more than a noisy threshold, then returns a noised holdout value, so that many adaptive queries can be checked with a holdout whose size grows only logarithmically in the number of queries, given a budget of detected overfitting events.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It carries the proofs that [NOTE-848](../notes.d/NOTE-848.md) found deferred and that [QUESTION-196](../questions.d/QUESTION-196.md) asks to check; [LEAD-362](../leads.d/LEAD-362.md) reads it for them. [CLAIM-1711](../claims.d/CLAIM-1711.md) uses the max-information bound to state a certifiable resolution for a benchmark.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. That a holdout can be protected this way does not show that any community's actual use of a benchmark is so mediated.
