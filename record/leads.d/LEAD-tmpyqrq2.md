---
status: Open
title: 'Construct a case where repairing a recurring obstruction as a class beats repairing each instance'
stage: idea
priority: medium
method:
- formal
tags:
- complex-systems
- individuation
- operations-research
date: '2026-12-02'
line:
- distributed-agency
advances:
- CLAIM-tmp9xli3
- QUESTION-124
summary: >-
  The test that A34 §7.3's third clause invites and the exchange "Propose
  Executive Summaries" (ChatGPT, 2026-11-30) does not design: whether
  identifying a recurring obstruction's generating relation buys an
  intervention that per-instance repair does not. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

# LEAD-tmpyqrq2: Construct a case where repairing a recurring obstruction as a class beats repairing each instance

## What it would do

Build a small simulation of a producer serving a turning-over population of
consumers whose demands are drawn from a few persistent classes, with a
fixed allocation rule that makes some class combinations jointly infeasible
(a minimal obstruction in the compatibility complex of [CLAIM-347](../claims.d/CLAIM-347.md), as in
A32 §4's three consumers each needing two of four units). Compare two
responders at equal budget:

- **per-instance repair**: each conflict is arbitrated when it occurs;
- **class-level intervention**: the responder first infers the generating
  relation (which classes, which allocation rule) and then changes the rule
  or adds capacity once.

## What would count

[CLAIM-tmp9xli3](../claims.d/CLAIM-tmp9xli3.md) predicts that the class-level responder does better
exactly when a generating relation persists across turnover, and no better
when conflicts are drawn independently with the same marginal rate. That
null arm is what separates an individuated obstruction from a run of
failures of equal frequency and duration. A further arm, a short-lived
but strongly organized conflict, tests A34's claim that duration is not
necessary.

For [QUESTION-124](../questions.d/QUESTION-124.md), record how persistence of the generating relation (its
rate relative to consumer turnover) sets the crossover point. That is the
condition under which a transient conflict becomes a persistent regime.

## Cautions

The gain from class-level intervention depends on what inferring the
relation costs. The comparison must charge that cost against the same
budget, or it builds in the conclusion. [CLAIM-1121](../claims.d/CLAIM-1121.md) bounds the class-level
responder: if its only move is to add hard constraints to a fixed model, it
cannot relieve the frustration. Its move must change the realizability
structure.
