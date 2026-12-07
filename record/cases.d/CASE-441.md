---
number: 441
status: Active
formerly:
- CASE-tmplu4io
title: 'Two users whose coarsest adequate schemas are incomparable'
statement: >-
  Four histories A, B, C, D and two actions; one user accepts x at A and B
  and y at C and D, another x at A and C and y at B and D; by CLAIM-535's
  criterion each user has exactly one coarsest adequate schema, AB|CD and
  AC|BD, neither refines the other, the only schema adequate for both is
  the four singletons, and so no two-class schema serves both, while with
  the second user's demands set equal to the first's one does
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: construction
tags:
- information-theory
- design-rationale
- databases
date: '2026-12-02'
line:
- record-as-apparatus
- learning-and-inquiry
works:
- organizational-origins-of-misalignment
illustrates:
- CLAIM-1611
- CLAIM-535
summary: >-
  A41's figure (one user needs {A, B} | {C, D}, another {A, C} | {B, D}),
  cited by [ARG-278](../arguments.d/ARG-278.md) step 1 and [CLAIM-1611](../claims.d/CLAIM-1611.md) as "a construction of
  the kind [CLAIM-535](../claims.d/CLAIM-535.md) licenses, not a result the record holds", given
  acceptable sets and run by the assistant: the fifteen partitions of four
  histories enumerated, with a control. The outline of the
  organizational-origins-of-misalignment manuscript lists it as a model to
  run (Chapter 11, Appendix J). The acceptable sets, the run and the
  control are the assistant's (Claude, in this session); the partitions
  are A's (ChatGPT, A41 of the exchange "Propose Executive Summaries",
  2026-11-30); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1611 ARG-278 — Proposed; the thesis this illustrates and the route whose step it instances -->

# CASE-441: Two users whose coarsest adequate schemas are incomparable

## The case

Histories H = {A, B, C, D}, actions {x, y}. A schema is a partition of H.
By [CLAIM-535](../claims.d/CLAIM-535.md) a schema admits a policy acceptable at every history exactly
when, in each class, the acceptable sets of the histories it merges
intersect.

- User 1: A(A) = A(B) = {x}, A(C) = A(D) = {y}.
- User 2: A(A) = A(C) = {x}, A(B) = A(D) = {y}.

A41 gave the two partitions; the acceptable sets that make them each
user's coarsest adequate schema are added here.

## The run

Run with `python3 -I` on 2026-12-02 (the assistant's): all 15 partitions
of H, each tested by the criterion.

| | result |
|---|---|
| user 1's coarsest adequate schemas | AB\|CD only |
| user 2's coarsest adequate schemas | AC\|BD only |
| comparable (one refines the other)? | no |
| schemas adequate for both | A\|B\|C\|D only (4 classes) |
| two-class schemas adequate for both | 0 |
| control, user 2 := user 1: two-class schemas adequate for both | 1 |
| one user with overlapping sets, A(w₁) = {a}, A(w₂) = {a, b}, A(w₃) = {b} | two coarsest: w₁\|w₂w₃ and w₁w₂\|w₃ |

The last row is [CLAIM-535](../claims.d/CLAIM-535.md)'s policy-relativity bullet re-run, the
outline's w₁/w₂/w₃ case: even one user's coarsest adequate schemas can be
several and incomparable.

## What it can show

- **Two users, one budget.** Under a budget of two classes no schema
  serves both users; serving both takes the common refinement, twice the
  classes. The control shows the cause is the users' demands, not the
  budget alone.
- **Incomparable, not nested.** Neither user's schema is a coarsening of
  the other's, so a shared schema cannot be had by dropping distinctions
  from one of them.

Given its standing it cannot show that real users' demands differ this
way, or how often. It is the instance [ARG-278](../arguments.d/ARG-278.md)'s critical question 2
names, now run; it adds no result about real users.
