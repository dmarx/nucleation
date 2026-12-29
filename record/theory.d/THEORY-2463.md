---
number: 2463
status: Active
formerly:
- THEORY-tmpv148b
promote_when: >-
  A reading of the work confirms that Dwork and colleagues prove a
  transfer from differential privacy to generalization for adaptively
  chosen statistical queries, and the gain in how many such queries a
  sample supports. Whether the account is right is not asserted.
title: 'Answers computed by a differentially private mechanism stay valid for statistical queries chosen adaptively from earlier answers'
short_label: "Valid adaptive queries"
statement: >-
  Dwork, Feldman, Hardt, Pitassi, Reingold and Roth show that when each
  answer to a statistical query on a sample is computed by a
  differentially private mechanism, an analyst who chooses later queries
  using earlier answers still receives answers close to the population
  values with high probability, a transfer from privacy to generalization;
  with it, computationally efficient mechanisms answer a number of
  adaptively chosen queries growing roughly quadratically in the sample
  size, where returning the empirical values directly can overfit after a
  number of queries roughly linear in it
version: 2
history:
- version: 2
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2512), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-04'
bears_on:
- QUESTION-196
source:
- LIT-3528
summary: >-
  Dwork and colleagues, preserving statistical validity in adaptive data
  analysis (2015). The account the record expected to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It was first
  stated from the assistant's prior knowledge, before the work was read; the
  reading of 2026-12-08 ([NOTE-2512](../notes.d/NOTE-2512.md)) confirms it. The wording is the
  assistant's (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CLAIM-1736 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2463: Answers computed by a differentially private mechanism stay valid for statistical queries chosen adaptively from earlier answers

Dwork and colleagues, preserving statistical validity in adaptive data analysis (2015).

## The account, as expected

Dwork, Feldman, Hardt, Pitassi, Reingold and Roth show that when each answer to a statistical query on a sample is computed by a differentially private mechanism, an analyst who chooses later queries using earlier answers still receives answers close to the population values with high probability, a transfer from privacy to generalization; with it, computationally efficient mechanisms answer a number of adaptively chosen queries growing roughly quadratically in the sample size, where returning the empirical values directly can overfit after a number of queries roughly linear in it.

This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2512](../notes.d/NOTE-2512.md).

## Bearing on the record

[THEORY-318](THEORY-318.md) holds the max-information route to the same end; this is the earlier statement of it. [CLAIM-1736](../claims.d/CLAIM-1736.md) rests the claim that unaltered evidence can be depleted by its disclosure on this result and its companion, and [LEAD-362](../leads.d/LEAD-362.md) reads both.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. The guarantees concern statistical queries on i.i.d. samples; their transfer to evaluating arguments or schemas is not shown. The written proofs of the moment-method transfer theorems (Theorems 9 and 10) rest on a moment lemma that is false as stated ([CLAIM-1970](../claims.d/CLAIM-1970.md)). Whether Corollary 16's quadratic count goes through Theorem 10 is unchecked.

## Note of 2026-12-08: Dwork et al. (2015), the STOC and NeurIPS companion papers, read

Confirmation of the expected reading. Read in [NOTE-2512](../notes.d/NOTE-2512.md), the work
states it: private answers keep adaptively chosen queries valid
(Theorems 9-11, with post-processing, Fact 13); Laplace noise answers m
queries for n growing as √m (Theorem 2, Corollary 16), quadratically
many in n; exact empirical answers can fail after linearly many (§1.1).
It also gives what the statement omits: an inefficient mechanism
answering nearly exponentially many queries (Theorem 1), and the
computational lower bound of others showing about n² is the limit for
efficient ones. One qualification: the written proofs of Theorems 9 and
10 rest on a moment lemma that is false as stated ([CLAIM-1970](../claims.d/CLAIM-1970.md));
Theorem 11, proved by McDiarmid's inequality, is sound. The promote_when
is met; promotion is the owner's. `bears_on` [QUESTION-196](../questions.d/QUESTION-196.md) is added.
