---
number: 11
status: Open
formerly:
- LEAD-tmpxn781
title: 'Show which assumptions are needed for a scalar optimum of learning to exist when what is learned changes what can later be learned'
short_label: "Find optimum assumptions"
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-22'
  note: >-
    metadata; `blocked_on` names the owner's ruling this lead's notes
    leave open (the owner-waits study)
stage: idea
delegation: agent
blocked_on:
- the owner's ruling on whether the lead is done, and on which evaluator the record adopts when learning changes what is valued (CLAIM-1036)
method:
- formal
- conceptual
tags:
- learning-theory
- epistemology
- novelty-unchecked
date: '2026-11-19'
line:
- learned-structure
advances:
- QUESTION-495
summary: >-
  ChatGPT's next advance for [QUESTION-495](../questions.d/QUESTION-495.md) without an experiment (A84),
  beside [CLAIM-754](../claims.d/CLAIM-754.md)'s point that no context-free scalar ranks learners.
---

# LEAD-011: Show which assumptions are needed for a scalar optimum of learning to exist when what is learned changes what can later be learned

## What it would do

State the conditions (a fixed task distribution, resource costs, a
horizon, a valuation) under which an optimal learning policy is well
defined, and show which fail when the learner's own learning changes the
tasks it will face.

## Note of 2026-11-23: the lead run
<!-- pattern-ok-file: retired-citations CLAIM-1197, CLAIM-1036, CLAIM-1130, ARG-227 — new; filed by the lead run of 2026-11-23 -->

Not held before: no claim stated the conditions or a counterexample.
Filed, all Proposed and demonstrated:

- [CLAIM-1197](../claims.d/CLAIM-1197.md) (thesis): four sufficient conditions for an optimal
  learning policy to be a scalar optimum (a declared task law given what
  has been learned, one valuation with costs on its scale, a finite value,
  attainment). A fixed task distribution is not among them: a dependence of
  the tasks on what has been learned, once declared, is a transition of a
  decision process over the learner's organization, and backward induction
  gives an optimum.
- [CLAIM-1036](../claims.d/CLAIM-1036.md) (thesis): when what is learned changes what is valued, the
  valuations of the selves policies produce fix no optimum. Judged by each
  produced self the ranking moves under rescalings, self-ratification
  returns two policies or none, and a unique optimum needs a rule that
  privileges a self. The present self's valuation gives an optimum and
  counts nothing only a later valuation sees.
- [CLAIM-1130](../claims.d/CLAIM-1130.md) (thesis): when each period of learning multiplies later
  returns by g with γg > 1, no policy is optimal, though the task law,
  costs, horizon and valuation are all declared. A bounded version shows
  attainment failing with a finite supremum.
- [ARG-227](../arguments.d/ARG-227.md) (existence): the three constructions show the conditions
  are independent.

Numbers checked in `scratch/studies/lead-011/` (22 pytest tests).

Two readings of "changes what can later be learned" are filed side by
side, since they come apart in their answer: as a change in the tasks and
returns met later ([CLAIM-1197](../claims.d/CLAIM-1197.md), [CLAIM-1130](../claims.d/CLAIM-1130.md)), where endogeneity
itself breaks nothing and the horizon does the work; and as a change in what
is valued ([CLAIM-1036](../claims.d/CLAIM-1036.md)), where the valuation does. What remains: which
evaluator the record adopts when valuation changes, which is the owner's;
condition 1's failure, an undeclared task law, is named but not
constructed; and no worked case ties these to a real learner. Status and
stage unchanged; marking the lead Done is the owner's call.
