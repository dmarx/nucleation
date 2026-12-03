---
number: 347
status: Open
formerly:
- QUESTION-tmpuhx4v
title: 'On another database and web stack with native materialized views and queries of graded cost, does a stored query result kept current on every update lose to recomputation exactly when reading it costs about as much as recomputing it and its refresh runs on the resource that serves requests, and win otherwise?'
version: 2
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-tmprvith, after the pilot of
    #918): carries nucleating-argument as well, as proposed in the
    black-sheep sections of the line summaries, rechecked and checked
    against ADR-085. No other change.
tags:
- databases
- operations-research
date: '2026-10-30'
line:
- distributed-agency
- nucleating-argument
summary: >-
  The promotion condition formerly on [THEORY-383](../theory.d/THEORY-383.md), moved here when the
  status review of 2026-10-30 promoted it under [ADR-065](../decisions.d/ADR-065.md). Labrinidis and
  Roussopoulos measured one testbed with cheap indexed selections; their
  cost model's Eq. 9 was never evaluated against measurement.
---

# QUESTION-347: On another database and web stack with native materialized views and queries of graded cost, does a stored query result kept current on every update lose to recomputation exactly when reading it costs about as much as recomputing it and its refresh runs on the resource that serves requests, and win otherwise?

## Why it is a question

[THEORY-383](../theory.d/THEORY-383.md) reports one testbed ([LIT-1118](../literature.d/LIT-1118.md), read in [NOTE-908](../notes.d/NOTE-908.md)): on Apache
and Informix with cheap indexed selections, a query result stored in the
DBMS and refreshed on every update lost to recomputation at five or more
updates per second, which the authors explain by reading the stored result
costing about as much as recomputing it and its refresh loading the same
DBMS. Whether that explanation picks out the condition under which a
stored result loses, on other systems and other query costs, is open.

## What would answer it

A measurement on another database and web stack, with native materialized
views and queries of graded cost, showing that a stored query result kept
current on every update loses to recomputation exactly when reading the
stored result costs about as much as recomputing it and the refresh runs
on the resource that serves requests, and wins otherwise. More runs on one
testbed with cheap indexed selections cannot settle it, since they only
repeat the case held; nor can the paper's Eq. 9, whose values were never
computed against measurement.
