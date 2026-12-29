---
number: 2432
status: Proposed
formerly:
- THEORY-tmpai69u
promote_when: >-
  A reading of the version of record, or a second reader of the author's
  copy, confirming §4.1's definition including eq. 4 for partial
  computations, §5.3's statement that the meta-greedy and single-step
  assumptions underestimate computations that make later ones possible,
  and §§3 and 7's deferral of learning and compilation to utility over
  lifetimes.
title: 'A computation is worth its expected effect on the action eventually taken, including through the computations it enables, and the tractable approximations drop that effect'
short_label: "Value of computation"
statement: >-
  Russell and Wefald define the value of a computation as the expected
  gain in the utility of the external action the agent will eventually
  take, net of the time it costs, valuing a partial computation through
  the later computations it enables; they then approximate it myopically,
  with the meta-greedy and single-step assumptions, which undervalue
  computations that pay only by making later ones possible, and leave
  learning and compilation, whose value lies in the long-run sequence of
  actions, outside the worked theory
version: 1
warrant: interpretive
defeated_if: >-
  A reading of the version of record in which partial computations are
  valued only as complete ones, or in which the meta-greedy and single-
  step assumptions are shown not to undervalue enabling computations.
tags:
- agency
- operations-research
date: '2026-12-04'
source:
- LIT-3512
bears_on:
- QUESTION-558
- QUESTION-495
summary: >-
  Russell and Wefald (1991), [LIT-3512](../literature.d/LIT-3512.md), read in [NOTE-2445](../notes.d/NOTE-2445.md) from the
  author's copy. Interpretive: a definitional framework with
  approximations and search experiments. The developmental value of
  computation proposed in the exchange on developmental active learning
  the owner pasted on 2026-12-04 is already in the definition within one
  decision; across episodes it is the case the paper defers.
---

# THEORY-2432: A computation is worth its expected effect on the action eventually taken, including through the computations it enables, and the tractable approximations drop that effect

## Source

Russell, S., & Wefald, E. (1991). Principles of metareasoning. Artificial Intelligence, 49(1–3), 361–395. doi:10.1016/0004-3702(91)90015-C. Read in [NOTE-2445](../notes.d/NOTE-2445.md).

## What was shown

A definition of the value of computation, its two myopic approximations
with their failure modes, and closed forms that beat alpha-beta search in
experiments.

## What it does not show

- A tractable value for enabling computations.
- Anything for computations whose effect outlasts one decision, such as
  learning, compilation, a lemma or a notation reused across problems.
