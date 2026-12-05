---
number: 339
status: Open
formerly:
- LEAD-tmpqr4ci
title: 'Test whether a governed record widens the set of tasks an agent can complete under a fixed context budget, against a transcript and a summary of the same work'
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
- empirical
tags:
- design-rationale
- information-retrieval
- novelty-unchecked
date: '2026-12-02'
line:
- records-of-inquiry
- realizability
advances:
- QUESTION-108
- CLAIM-761
summary: >-
  A10 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30),
  reading [CLAIM-761](../claims.d/CLAIM-761.md) for Luria: "Instead of measuring only token savings,
  retrieval accuracy or the time taken to complete ordinary tasks, one
  could ask whether maintaining a record expands the family of tasks an
  agent can perform within a fixed context, attention or computational
  budget." The outcome is which tasks become executable at all under a
  ceiling, not how fast or well a fixed task is done, which separates it
  from [LEAD-091](LEAD-091.md)'s matched-budget ablation and [LEAD-227](LEAD-227.md)'s continuity
  comparison. Stage idea: arms and outcome are named; tasks, budgets and
  analysis are not. The wording is A's (ChatGPT, at A10 of the exchange
  "Propose Executive Summaries"); adopting it is the owner's call.
---

# LEAD-339: Test whether a governed record widens the set of tasks an agent can complete under a fixed context budget, against a transcript and a summary of the same work

## The plan

A10, "Stored work and the cost structure of inquiry": "A maintained result
can be worth having even before it has saved more work than it cost to
establish, because it can make a subsequent task executable within a
resource ceiling that otherwise prevents its execution." Then: "This would
motivate a different evaluation of project memory. Instead of measuring
only token savings, retrieval accuracy or the time taken to complete
ordinary tasks, one could ask whether maintaining a record expands the
family of tasks an agent can perform within a fixed context, attention or
computational budget. That is a more ambitious research question than
whether retrieval saves time."

[CLAIM-761](../claims.d/CLAIM-761.md) (Active) holds the principle: stored work "changes which
activities are realizable within a fixed per-task budget, so amortization
becomes capability expansion", conditional on the costs of keeping,
retrieving, verifying and revising it. No lead tests it on a record.

## What it would do

- Take one body of inquiry and give agents the same work in three forms: a
  transcript, a summary, and a governed record.
- Fix a sequence of context ceilings. At each, give tasks whose least
  requirement is known to exceed the ceiling when reconstructed from the
  transcript ([CLAIM-571](../claims.d/CLAIM-571.md)'s sense of a threshold: the peak, not the total).
- Score, per form and ceiling, the set of tasks completed, and report the
  ceiling at which each task first becomes executable. A widening of the
  set under the record, at ceilings where the other forms fail, is what
  [CLAIM-761](../claims.d/CLAIM-761.md) predicts; a uniform speed-up with the same set is not.
- Answer [QUESTION-108](../questions.d/QUESTION-108.md)'s three-way split in the same run by ablating the
  record: same content flattened (retains more), same content with
  retrieval and no relations (easier to reach), and the full record
  (easier operations).

## What it presupposes and leaves open

The cost of building and keeping the record is outside the ceiling; the
lead measures what it buys, not whether it pays ([CLAIM-303](../claims.d/CLAIM-303.md), [LEAD-108](LEAD-108.md)). It
shares tasks naturally with [LEAD-091](LEAD-091.md) (matched-budget revision tasks) and
with [LEAD-227](LEAD-227.md) (collaborators across sessions).
