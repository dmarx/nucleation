---
number: 468
status: Open
formerly:
- LEAD-tmpj01op
title: 'Characterize the memory a correction-safe condensation needs as a function of its declared correction family and correction budget, beyond the threshold class'
short_label: "Bound correctable memory"
version: 1
stage: idea
delegation: agent
method:
- formal
tags:
- mathematics
- databases
- learning-theory
- novelty-unchecked
date: '2026-12-09'
line:
- records-of-inquiry
- formal-apparatus
advances:
- QUESTION-105
- CLAIM-1427
- CLAIM-1978
summary: >-
  The first of five leads in A7 §9 of the exchange "Paper Neighborhood
  Overview" (ChatGPT, 2026-12-09): "Correction-relative compression |
  Characterize memory requirements under families of admissible revisions
  | [CLAIM-1427](../claims.d/CLAIM-1427.md)", which A calls "particularly attractive because the
  elementary threshold construction already provides a demonstrable
  separation". That separation is [CLAIM-1978](../claims.d/CLAIM-1978.md). The lead carries it from
  thresholds to other classes and from deletion budgets to other correction
  families, and states [CLAIM-1427](../claims.d/CLAIM-1427.md)'s criterion for budgets, which its
  all-sequences frame does not cover. The wording is A's (ChatGPT, at A7 of
  the exchange "Paper Neighborhood Overview"); the budget part is the
  assistant's (Claude, in this session).
---

# LEAD-468: Characterize the memory a correction-safe condensation needs as a function of its declared correction family and correction budget, beyond the threshold class

## Where it comes from

A7 §9 proposes "Correction-relative compression" with the objective
"Characterize memory requirements under families of admissible revisions",
anchored on [CLAIM-1427](../claims.d/CLAIM-1427.md). A8 §1 states the hoped-for result: "a theory of
**revision-relative compression complexity**", and calls the threshold
construction "already a partial answer to [QUESTION-105](../questions.d/QUESTION-105.md) for a restricted
synthetic inquiry".

## What the record holds

- [CLAIM-1427](../claims.d/CLAIM-1427.md) and [THEORY-884](../theory.d/THEORY-884.md): the least correction-safe condensation is the
  quotient by the coarsest indistinguishability that every declared
  correction preserves. [THEORY-884](../theory.d/THEORY-884.md) says it "is not a token, runtime, or
  optimal storage bound".
- [CLAIM-1978](../claims.d/CLAIM-1978.md): for thresholds under at most r named deletions, the least
  state count is N(n, r) = Σ_{j ≤ min(r+1, n)} C(n, j), from n+1 to 2^n;
  and a budget falls outside [CLAIM-1427](../claims.d/CLAIM-1427.md)'s frame, since the budget-r
  indistinguishability is not preserved by a deletion.
- [LEAD-338](LEAD-338.md) extends [CLAIM-1427](../claims.d/CLAIM-1427.md) on another axis (alternative grounds); this
  lead is about size.

## What the work would be

1. State [CLAIM-1427](../claims.d/CLAIM-1427.md)'s criterion for a budgeted family: records paired with
   the budget left, a correction lowering it, and the least safe
   condensation as a graded quotient. Check that it reduces to [CLAIM-1427](../claims.d/CLAIM-1427.md)
   when the budget is unbounded.
2. Count the quotient for a second class where deletions are natural:
   intervals, or axis-aligned boxes, or a propositional record with
   retraction of base items ([CLAIM-1427](../claims.d/CLAIM-1427.md)'s own example), and compare the
   growth in the budget with the threshold case.
3. Read the prior art before calling any of it new: Cherapanamjeri et al.
   (COLT 2025), and "Data Streams with Bounded Deletions" (2018), which A10
   says "Introduces an intermediate model between insertion-only streams
   and unrestricted insertion–deletion streams" ([LEAD-464](LEAD-464.md)).

A result is a counted quotient, for a declared class and correction
family, with a script that checks it, filed as a claim that answers part of
[QUESTION-105](../questions.d/QUESTION-105.md).
