---
number: 1360
status: Active
formerly:
- CLAIM-tmp3gqdp
title: 'Intrinsic cognitive load is a task''s least-peak threshold, and working memory is a peak budget'
statement: >-
  Cognitive load theory's intrinsic load, the number of interacting elements
  a learner must hold at once to solve a task, is CLAIM-571's transition
  threshold applied to cognition: the least, over the solution paths the
  learner can take, of the peak number of elements held along the path; and
  working memory is a budget on that peak, not on total work, so a task can
  fail because some step must hold too much at once even when its total
  effort is affordable, which is CLAIM-567's separation of feasible,
  reachable and reliably reached in a mind
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    13". It is a premise of entries a manuscript's argument works in, and
    the review of the premises found nothing on the record against holding
    it.
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that failure on complex tasks tracks total processing time or
  steps rather than the peak number of elements that must be held at once;
  or that changing the order of a task's steps so as to lower its peak, with
  its total work fixed, does not improve performance.
tags:
- cognition
- learning-theory
date: '2026-11-27'
line:
- readiness
- learning-and-inquiry
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-571
- CLAIM-567
summary: >-
  The owner, 2026-11-27: "i know we have some discussion of resource
  boundedness of inquiry, but I'm not sure if we ever connected that to
  resource boundedness of cognition, e.g. cognitive load theory". The
  record held the budget results ([CLAIM-571](CLAIM-571.md), [CLAIM-567](CLAIM-567.md), [SYNTHESIS-024](../syntheses.d/SYNTHESIS-024.md)) and
  bounded-cognition readings ([THEORY-359](../theory.d/THEORY-359.md), [THEORY-330](../theory.d/THEORY-330.md), [THEORY-343](../theory.d/THEORY-343.md)) apart.
  Cognitive load theory is from the assistant's knowledge, unregistered
  ([LEAD-297](../leads.d/LEAD-297.md)). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- inactive-ok-file: SYNTHESIS-024 CLAIM-1404 THEORY-2316 — Proposed or new; the reading lead, the account of budgets, and the claims beside this one -->

# CLAIM-1360: Intrinsic cognitive load is a task's least-peak threshold, and working memory is a peak budget

## The claim

Cognitive load theory, as the assistant knows it from Sweller and colleagues,
divides the demand on working memory into three loads:
- **intrinsic**, set by how many of the task's elements interact and must be
  held together;
- **extraneous**, set by how the task is presented;
- **germane**, the work of building schemas that make later tasks easier.

Its central constraint is that working memory holds only a few interacting
elements at once.

[CLAIM-571](CLAIM-571.md) (Active) says that reaching a configuration under a resource "that
must be held at each moment" has a threshold of its own. The threshold is the
least, over admissible paths, of the peak requirement along the path, and it
can exceed what either end requires. Read for a mind:
- **the resource** is items held in working memory;
- **a path** is an order of solution steps;
- **the threshold** is intrinsic load: the fewest elements any solution
  route must hold at its hardest step.

Working memory is then a *peak* budget. [CLAIM-567](CLAIM-567.md)'s three properties come
apart in a learner exactly as in any constrained system. A solution can be
*feasible*, since the answer exists and could be written down. It can still
fail to be *reachable*, since every route to it holds too much at some step.
And it can be reachable without being *reliably reached*.

## What it predicts

- Two presentations of a task with the same total work and different peaks
  differ in success, and the one with the lower peak does better.
  [THEORY-2316](../theory.d/THEORY-2316.md) has a case of it for language models: shuffling a
  problem's statements keeps every statement, and so the total, and still
  costs accuracy. On this claim, the cost comes from the order raising how
  much must be held at once. The authors read it as a harder reasoning path,
  which is the same thing said of the route rather than the budget. Their
  design does not measure peak demand, so it is consistent with the
  prediction, not a test of it.
- [CLAIM-580](CLAIM-580.md) (Active) carries over: an error of ε in estimating each step's
  load moves the estimated threshold by at most ε. A learner's rough sense
  of "this step is too much" can be good enough to choose routes by.

## What it does not say

That working memory is the only budget. Time is another, and [CLAIM-1404](CLAIM-1404.md)
says why both are needed.
