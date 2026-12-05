---
number: 356
status: Open
formerly:
- LEAD-tmp808pl
title: 'Test whether reasoning models can anticipate the value of an intermediate step across later problems, beyond its value for the problem at hand'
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
urgency: medium
method:
- empirical
tags:
- cognition
- agency
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
advances:
- CLAIM-1829
- QUESTION-558
summary: >-
  A's, from §9 of the second turn of the exchange on developmental active
  learning the owner pasted on 2026-12-04: "It may be possible to train or
  evaluate reasoning models on whether they can anticipate the
  developmental value of generating an intermediate thinking span." Held
  to the across-problem scope that Russell and Wefald defer (THEORY-
  tmpai69u), since within one problem their value of computation already
  counts enabling steps. The wording is A's; adopting it is the owner's
  call.
---

# LEAD-356: Test whether reasoning models can anticipate the value of an intermediate step across later problems, beyond its value for the problem at hand

## Sketch

Present a reasoning model with a family of related problems. At a point in
one problem, ask it to predict how much a candidate intermediate step (a
lemma, a notation, a check) would save on the rest of the family. Measure
the saving by running the family with and without that step held in
context.

Score the predictions against two baselines:
- single-decision value, the step's effect on the problem at hand;
- the realized saving.

## What would settle it

The claim gains if the model's predictions track the across-family savings
beyond what single-decision value explains. It loses if the two baselines
are indistinguishable.
