---
number: 45
status: Open
formerly:
- LEAD-tmp67v9a
title: 'Separate the mechanisms that set acquisition order and timing by training the same unequal-frequency skills under gradient descent and under sign descent'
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
urgency: high
method:
- empirical
- formal
tags:
- learning-theory
- representation-learning
- novelty-unchecked
date: '2026-11-19'
line:
- learned-structure
advances:
- QUESTION-039
- QUESTION-193
operationalized_in:
- CASE-319
summary: >-
  A discriminating test for a question with fourteen bearing entries;
  [LEAD-008](LEAD-008.md) covered only the reading on data order. Named in [QUESTION-039](../questions.d/QUESTION-039.md)
  and [QUESTION-193](../questions.d/QUESTION-193.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: LEAD-008 — Done; cited in the backlog audit of 2026-11-19 -->

# LEAD-045: Separate the mechanisms that set acquisition order and timing by training the same unequal-frequency skills under gradient descent and under sign descent

## What it would do

Train one network on independent skills of unequal frequency under
gradient descent and under sign descent (or Adam at small beta), and a
hierarchical task from small and order-one initial scale; derive, for sign
descent, the delayed onset of each weaker skill and the ratio of onset
times.

Where the record names it:

- [QUESTION-039](../questions.d/QUESTION-039.md): "so swapping the optimizer separates the two mechanisms."
- [QUESTION-193](../questions.d/QUESTION-193.md): "A trained network on independent skills of unequal
  frequency whose onsets go from simultaneous to sequential when only the
  optimizer is changed"

## What would count

Onsets that go from simultaneous to sequential when only the optimizer
changes separate the gradient-flow steps from the Domino steps, answering
[QUESTION-193](../questions.d/QUESTION-193.md) and narrowing [QUESTION-039](../questions.d/QUESTION-039.md).


## Note of 2026-11-22: carried out, except the hierarchical task

<!-- inactive-ok-file: CASE-319 CLAIM-883 CLAIM-882 — new; the study and claims of LEAD-045, filed 2026-11-22 -->

Done on 2026-11-22 (scratch/studies/lead-045/, with tests): the derivation
for sign descent ([CLAIM-883](../claims.d/CLAIM-883.md): the delayed onset of each weaker
skill and t_n/t_1 → (n − ε)/(1 − ε), checked against simulation within
2%), and one trained network on independent skills of unequal frequency
under gradient descent, sign descent and Adam from order-one and small
scale ([CLAIM-882](../claims.d/CLAIM-882.md): the optimizer swap delays the weaker skills and
compresses their spread, without the clean Domino form). Study:
[CASE-319](../cases.d/CASE-319.md). What remains: the hierarchical task from small and
order-one scale; more seeds, a stochastic batch and a larger network for
the second claim; and error bounds for the derivation's concentration step.
