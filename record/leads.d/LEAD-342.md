---
number: 342
status: Open
formerly:
- LEAD-tmpyqrq2
title: 'Construct a case where repairing a recurring obstruction as a class beats repairing each instance'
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
- formal
tags:
- complex-systems
- individuation
- operations-research
- novelty-unchecked
date: '2026-12-02'
line:
- distributed-agency
advances:
- CLAIM-1600
- QUESTION-124
summary: >-
  The test that A34 §7.3's third clause invites and the exchange "Propose
  Executive Summaries" (ChatGPT, 2026-11-30) does not design: whether
  identifying a recurring obstruction's generating relation buys an
  intervention that per-instance repair does not. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-705 — Proposed; the overload ceiling, cited in the note of 2026-12-02 with its standing -->

# LEAD-342: Construct a case where repairing a recurring obstruction as a class beats repairing each instance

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

[CLAIM-1600](../claims.d/CLAIM-1600.md) predicts that the class-level responder does better
exactly when a generating relation persists across turnover, and no better
when conflicts are drawn independently with the same marginal rate. That
null arm is what separates an individuated obstruction from a run of
failures of equal frequency and duration. A further arm, a short-lived
but strongly organized conflict, tests A34's claim that duration is not
necessary.

For [QUESTION-124](../questions.d/QUESTION-124.md), record how persistence of the generating relation (its
rate relative to consumer turnover) sets the crossover point. That is the
condition under which a transient conflict becomes a persistent regime.

**An equal-rate, different-mechanism arm** (A52 §4.11.2 of the exchange
"Branch · Branch · Propose Executive Summaries"). Two producers with the
same failure rate, one short of capacity in a recurring interval, the
other with capacity enough and a scheduling rule that fails to coordinate
the requests. A common symptom does not individuate: the test passes only
if the responder that infers the generating relation tells the two apart
and picks the intervention that works for each.

**Three intervention arms** (A52 §4.11.3), each changing one candidate
condition with the others held fixed:

- add capacity, holding the commitments and the allocation rule: is the
  incompatibility resource-relative?
- change the coordination procedure, holding capacity and requirements:
  do the failures arise in selection and timing?
- add a distinction the inherited grammar lacked, holding the
  requirements: did the grammar obstruct their recognition or
  realization?

An obstruction is individuated, relative to the declared criterion, by
which of these arms moves its failures. This is [LEAD-081](LEAD-081.md)'s design
(intervene on one condition while the others stay fixed) carried over from
testing governance-induced frustration to individuating an obstruction.

## Cautions

The gain from class-level intervention depends on what inferring the
relation costs. The comparison must charge that cost against the same
budget, or it builds in the conclusion. [CLAIM-1121](../claims.d/CLAIM-1121.md) bounds the class-level
responder: if its only move is to add hard constraints to a fixed model, it
cannot relieve the frustration. Its move must change the realizability
structure.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A52 §§4.11.2–4.11.3 and A56 §6.12.6

Revised in this filing: "What would count" gains the equal-rate,
different-mechanism arm and the three intervention arms, from A52
§§4.11.2–4.11.3 (ChatGPT, 2026-11-30 to 2026-12-01). A: "Their observed
failure rates are identical. Their obstructions differ." "The
individuation of the obstruction requires a criterion that distinguishes
its generating conditions. A common symptom is not sufficient." And: "The
relationship is individuated relative to a declared explanatory criterion
and a collection of relevant perturbations."

A first instance is now filed and run, [CLAIM-1638](../claims.d/CLAIM-1638.md), from A56 §6.12.6's
eligibility system with "one defective rule". Under overload a class
repair that resolves k pending challenges per review lifts the share
resolved in time from μ/λ ([CLAIM-705](../claims.d/CLAIM-705.md)) to min(1, kμ/λ) when every challenge
is of the class. When only a share q is, the ceiling is
min(1, q + μ/λ − q/k), and it is reached only by holding class reviews to
full batches. That bears on this lead's design in two ways. The class-level
responder's gain scales with the share of failures the relation generates,
so the null arm should vary that share as well as persistence. And knowing
the class is not enough: review must be reorganized around it, so the
comparison should include a responder that knows the class and still
reviews class-blind. The instance charges nothing for inferring the class,
so this lead's first caution still stands. [CLAIM-1627](../claims.d/CLAIM-1627.md) is the formal
instance of the individuation criterion this lead tests (the cycle class).
The stage stays `idea`; whether to advance it to `specified`, and to add
[CLAIM-1627](../claims.d/CLAIM-1627.md) to `advances`, waits on the owner. The
quotations are A's; the revision and the note are the assistant's (Claude,
in this session).
