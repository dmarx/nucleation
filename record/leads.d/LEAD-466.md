---
number: 466
status: Open
formerly:
- LEAD-tmpg314i
title: 'Define the cost of recovering a distinction as an upward-closed region of resource budgets, and show that it recovers the rule-class and the computational case'
version: 1
stage: idea
delegation: agent
method:
- formal
- conceptual
tags:
- information-theory
- mathematics
- learning-theory
date: '2026-12-09'
line:
- formal-apparatus
advances:
- QUESTION-110
- CLAIM-585
summary: >-
  The second of five leads in A7 §9 of the exchange "Paper Neighborhood
  Overview" (ChatGPT, 2026-12-09): "Recovery resource regions | Define and
  estimate multidimensional costs of recovering distinctions |
  [QUESTION-110](../questions.d/QUESTION-110.md)". A7 §5 gives the region; the note of 2026-12-09 on
  [QUESTION-110](../questions.d/QUESTION-110.md) ties it to [CLAIM-585](../claims.d/CLAIM-585.md)'s up-sets, which need not be convex.
  No lead advanced [QUESTION-110](../questions.d/QUESTION-110.md) before this one. The wording is A's
  (ChatGPT, at A7 of the exchange "Paper Neighborhood Overview").
---

<!-- inactive-ok-file: NOTE-tmpv5poy — Skimmed; filed by the lead's run of 2026-12-11 -->

# LEAD-466: Define the cost of recovering a distinction as an upward-closed region of resource budgets, and show that it recovers the rule-class and the computational case

## Where it comes from

A7 §5: "Rather than define a single scalar quantity immediately, define a
**recovery resource region**", the budgets b at which some procedure in a
declared family recovers the distinction with error at most ε at cost
C(π) ⪯ b. A states the work left: "it needs a precise distribution, cost
model, target variable and demonstrations of its claimed special cases."

## What the work would be

[QUESTION-110](../questions.d/QUESTION-110.md)'s answer condition is a definition with an encoding, a class
of procedures and a success criterion fixed, "shown to recover [CLAIM-199](../claims.d/CLAIM-199.md)'s
rule-class case and [CLAIM-304](../claims.d/CLAIM-304.md)'s computational case as special cases".

1. Fix the three parameters and the cost coordinates (A7 names memory,
   time, queries and energy), and state the region as the union of the
   up-sets of the procedures' cost vectors, as [CLAIM-585](../claims.d/CLAIM-585.md) does for paths.
2. Show [CLAIM-199](../claims.d/CLAIM-199.md)'s case: with a fixed rule class and no cost beyond
   membership, the region is all budgets or none, and usable information
   is what the class extracts.
3. Show [CLAIM-304](../claims.d/CLAIM-304.md)'s case: the region for an unbounded receiver contains a
   budget that the region for efficient receivers excludes at every
   polynomial bound.
4. Decide whether the query family is a fourth parameter or a part of the
   procedure class. A8 §2 says inference dimension "depends on the
   relations the learner can interrogate"; Kane, Lovett, Moran and Zhang
   (FOCS 2017), unregistered, is where to read it.

A result is a definition filed as a TERM with the two special cases shown,
or a claim that no single definition recovers both.

## Note of 2026-12-11: step 4's reading done

Kane, Lovett, Moran and Zhang is registered as LIT-4126 and was read in
part by the run of the lead to read Hopkins et al. on bounded-memory
active learning (NOTE-tmpv5poy). Inference dimension is defined for a
prescribed query set Q(S), and its lower bound needs the queries to be
t-local, so the query family enters both as what may be asked and as a
property of it. The choice step 4 names remains this lead's.
