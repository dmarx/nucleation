---
number: 347
status: Open
formerly:
- LEAD-tmpa44ce
title: 'Design automation that lowers the cost of establishing justified trust rather than raising the rate of production'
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
- conceptual
- empirical
tags:
- software-engineering
- epistemology
- social-science
- novelty-unchecked
date: '2026-12-02'
line:
- scholarly-publishing
- distributed-agency
advances:
- CLAIM-1530
- CLAIM-1528
summary: >-
  A12 §14 of the exchange "Philosophical Discourse on Care Transfer"
  (ChatGPT, 2026-12-02), on the owner's U7: "the most important automation
  opportunities might involve reducing the burden of establishing
  justified trust, rather than merely increasing the rate of production."
  A gives the conjecture and no design; this lead is to give it one. Stage
  idea. The wording is A's (ChatGPT, at A12 of the exchange "Philosophical
  Discourse on Care Transfer"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1530 CLAIM-1528 — Proposed; the claims it would advance -->

# LEAD-347: Design automation that lowers the cost of establishing justified trust rather than raising the rate of production

## The conjecture (A12 §14)

On the owner's [CLAIM-1530](../claims.d/CLAIM-1530.md) and A's [CLAIM-1528](../claims.d/CLAIM-1528.md): "The producer has
potentially made their own investigative labor unnecessary without making
the investigation itself unnecessary." "The scarcity of candidate
artifacts may decline while the scarcity of competent evaluators
increases. Under these conditions, the most important automation
opportunities might involve reducing the burden of establishing justified
trust, rather than merely increasing the rate of production."

## What doing it would take

- **Conceptual**: say what "the burden of establishing justified trust"
  is for a submission (a pull request, a paper): the reviewer's cost to
  reach a verdict at a stated reliability, which [CLAIM-1528](../claims.d/CLAIM-1528.md)'s "upstream
  assurance" lowers.
- **Empirical**: compare, on matched submissions, review cost and the rate
  of accepted defects under generation-only tooling and under tooling that
  produces assurance artifacts with the work (tests that fail before the
  fix, a statement of what was checked, a trace a reviewer can rerun).
  [CLAIM-1530](../claims.d/CLAIM-1530.md) predicts review cost rises under the first; the conjecture
  predicts the second lowers it more than it lowers production cost.

What would move: [CLAIM-1530](../claims.d/CLAIM-1530.md) (whether the burden moves, and whether
tooling can move it back) and [CLAIM-1528](../claims.d/CLAIM-1528.md) (whether assurance is capital
that tooling can rebuild).
