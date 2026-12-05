---
number: 327
status: Open
formerly:
- LEAD-tmpk07np
title: 'Run a matched-task software experiment with a shared, bounded review budget under displaced, retained and automated assurance'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: human
method:
- empirical
tags:
- software-engineering
- social-science
- novelty-unchecked
date: '2026-11-28'
line:
- scholarly-publishing
- distributed-agency
advances:
- CLAIM-1530
- CLAIM-1534
- CLAIM-1533
- CLAIM-1539
summary: >-
  A5 §10 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28): the software case is "an especially tractable experimental
  system because we can introduce known defects, control workloads, vary
  institutional arrangements and independently evaluate task completion".
  It would test the owner's U3 ([CLAIM-1530](../claims.d/CLAIM-1530.md)) and A's models of
  saturation, externality and the developmental loop. Stage idea: regimes
  and measures are named; sample, tasks, defect seeding and analysis are
  not. The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1530 CLAIM-1533 CLAIM-1534 CLAIM-1524 CLAIM-1539 — filed from the same exchange, Proposed, Open or Deferred -->

# LEAD-327: Run a matched-task software experiment with a shared, bounded review budget under displaced, retained and automated assurance

## The design A5 §10 gives

Four regimes on matched tasks:

| Regime | Production | Assurance responsibility |
|---|---|---|
| A, control | conventional | developer and reviewer |
| B, displacement | LLM-assisted | primarily reviewer |
| C, retained assurance | LLM-assisted | developer must establish adequacy |
| D, automated assurance | LLM-assisted | AI-assisted verification and independent checks |

"The crucial experimental condition would be a shared, bounded review
budget across multiple producers." Measures: candidate generation and
submission rates; total lifecycle costs by participant; defect escape and
independently assessed correctness; reviewer backlog; developers'
understanding of and ability to modify their own submissions; changes in
producer and reviewer capabilities over repeated rounds; recovery after
AI assistance is withdrawn or tasks become unfamiliar. The last two make
it developmental, the record's sense of a kernel observed through later
responses ([CLAIM-1095](../claims.d/CLAIM-1095.md)).

## What it would settle

Whether displacement (B against A and C) raises total cost and defect
escape under a shared budget ([CLAIM-1530](../claims.d/CLAIM-1530.md), [CLAIM-1533](../claims.d/CLAIM-1533.md)); whether
escape rises with the number of producers at fixed budget as
[CLAIM-1534](../claims.d/CLAIM-1534.md) predicts; and whether D's checks are independent enough to
avoid correlated error ([CLAIM-1524](../claims.d/CLAIM-1524.md)). Over rounds, whether diligence
falls as [CLAIM-1539](../claims.d/CLAIM-1539.md)'s loop says.

## Before running

Search for existing controlled studies; A5 cites two field studies, not
identified here, whose findings cut against inevitability.
