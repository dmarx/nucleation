---
status: Proposed
title: "A claim of the record's own can deny a reading"
version: 1
tags:
- record
- mechanism
date: '2026-12-05'
summary: >-
  At the owner's word of 2026-12-05: "we should make it so CLAIMs can deny
  THEORYs". A CLAIM may now carry `denies`, naming readings (THEORY) of
  outside authors that it holds false, with converse `denied_by`. Two
  patterns, `denies_ground_of` and `denies_corroboration_of`, put a
  denying claim in the `dialectic` thread of each claim that takes the
  denied reading as grounds or corroboration. First application:
  [CLAIM-tmpb1ptv](../claims.d/CLAIM-tmpb1ptv.md) denies [THEORY-2398](../theory.d/THEORY-2398.md), Bostrom's control problem. Rejected:
  widening `objects_to` to THEORY, which luria refuses because a chain
  walks one scheme; filing the outside position as a claim in its
  author's voice for the record to object to, which duplicates the
  reading; and `rivals`, which is between readings and says neither is
  the record's.
---

# ADR-tmpbbq8x: A claim of the record's own can deny a reading

## Context

Filing Krier (2026), the owner asked for it to be a rival to Bostrom "if
not as an outright counter". A rival is THEORY to THEORY: two outside
accounts that cannot both be right. A counter, in the record's sense, is
one of its own claims that `objects_to` another claim, and `objects_to` is
declared CLAIM to CLAIM. Bostrom's positions are on the record only as
readings ([THEORY-2398](../theory.d/THEORY-2398.md), [THEORY-2407](../theory.d/THEORY-2407.md), [THEORY-2419](../theory.d/THEORY-2419.md), [THEORY-2427](../theory.d/THEORY-2427.md)), and no claim
of the record states them. So the record could say that Krier and Bostrom
disagree, but not that the record itself holds Bostrom wrong. The owner:
"we should make it so CLAIMs can deny THEORYs".

## Decision

A new registered relation, `denies`, between CLAIM and THEORY, converse
`denied_by`, written on the claim and derived on the reading. It names a
reading the claim holds false, as `objects_to` names a claim it holds
false. It is not `grounds` (the claim does not rest on the reading) and not
`rivals` (the claim is the record's own voice, not a second outside
account).

Because `denies` crosses schemes, it cannot be a step of the `dialectic`
chain. Two patterns put it there:

- `denies_ground_of`: `(d:CLAIM)-[:denies]->(t:THEORY)<-[:grounds]-(c:CLAIM)`,
  so a claim that rests on a reading the record denies has the denial in its
  thread;
- `denies_corroboration_of`: `(d:CLAIM)-[:denies]->(t:THEORY)-[:corroborates]->(c:CLAIM)`,
  so a claim the denied reading corroborates has it too.

The demonstration is [CLAIM-tmpb1ptv](../claims.d/CLAIM-tmpb1ptv.md), which denies [THEORY-2398](../theory.d/THEORY-2398.md) and so joins
the thread of [CLAIM-1635](../claims.d/CLAIM-1635.md), the objection that [THEORY-2398](../theory.d/THEORY-2398.md) corroborates.

A denial is a claim's content, not a status on the reading: the reading
stays what the source says, and it is the claim's credence (`status`) that
carries the record's view. A reading is retired only by its own status, as
before.

## Alternatives considered

- **Widen `objects_to` to THEORY.** The obvious one. luria refuses it: the
  `dialectic` chain walks `objects_to` within CLAIM, and a chain relation
  that can point at another scheme is rejected ("a chain is a sequence
  within one scheme"). Splitting the relation keeps the chain valid and the
  two meanings distinct.
- **File the outside position as a claim in its author's voice** (role
  `counter` or `supposed`) and object to that. It works today, but it
  duplicates a reading as a claim, and the two copies would drift.
- **`rivals` alone.** It says two readings disagree and nothing about which
  side the record takes. It was filed for Krier and Bostrom and stays; it
  does not do this job.
- **Status quo.** The record's position against an outside account would
  live only in prose, where no chain or index finds it.

## Consequences

The record's own argument can now take a side against a reading, and a
reading's page lists the claims that deny it. A claim that rests on a
denied reading shows the denial in its thread, so a conflict between two
of the record's claims mediated by a reading is no longer invisible.
Applying it elsewhere is ordinary filing. Krier's readings, once their pull
request merges, can be added to [CLAIM-tmpb1ptv](../claims.d/CLAIM-tmpb1ptv.md) as `grounds`.

<!-- inactive-ok-file: CLAIM-tmpb1ptv CLAIM-1635 THEORY-2398 THEORY-2407 THEORY-2419 THEORY-2427 — Proposed; the first application and the entries it concerns -->
