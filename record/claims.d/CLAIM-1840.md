---
number: 1840
status: Proposed
formerly:
- CLAIM-tmpi1ldk
title: "Where a representation's boundaries belong depends on the operations that must cross them"
short_label: "Chunking follows use"
statement: >-
  Whether a composite should be one primitive is not settled by its
  granularity or its frequency: the same unit, a whole-word token or a
  procedure stored as one memory object, serves activities that use it
  whole and hinders activities that must operate on its constituents, so
  the right boundaries of a representation depend on which operations must
  cross them
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A rule fixing a representation's units by granularity or co-occurrence
  alone that is no worse, in the cost of reaching declared results, than
  units chosen for the operations performed, across activities that use a
  composite whole and activities that operate on its parts; or a
  representation in which crossing a unit's boundary costs nothing, so
  that where the boundaries fall cannot matter.
tags:
- representation-learning
- compositionality
- databases
date: '2026-12-05'
line:
- learned-structure
- record-as-apparatus
rests_on:
- CLAIM-455
complements:
- CLAIM-758
summary: >-
  A5 §8 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05). [CLAIM-455](CLAIM-455.md) orders legibility only per task; this claim says
  what in a task decides it for a unit's boundary: the operations that
  must cross it. A frames the section with the record's "productive
  nucleus" in a sense [TERM-117](../terms.d/TERM-117.md) does not have; the claim does not use it.
  The wording is A's (ChatGPT, at A5 of the exchange "Universal Memory
  Schema Argument"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations TERM-182 — Proposed; the overconsolidation claim this complements and the record's consolidation term -->

# CLAIM-1840: Where a representation's boundaries belong depends on the operations that must cross them

## The claim

A5 §8: "When a recurrently useful structure becomes an explicit
representational primitive, some of the work previously required to
reconstruct it can become embodied in the system's organization." Then:
"The important qualification is that consolidation is not determined by
granularity alone. A whole-word token might be productively consolidated
for one task and overconsolidated for another. Likewise, a memory schema
that treats a complex procedure as a single reusable object can be
valuable for executing that procedure but inadequate for investigating its
constituent steps. In both cases, the appropriate representational
boundaries depend upon the operations that need to cross them."

## What it adds

[CLAIM-455](CLAIM-455.md) (Active) says a transformation can make one task's distinction
legible and another's illegible to one observer. This claim names the
feature of a task that decides the question for a unit: whether the task's
operations must reach inside it. That gives a criterion where [CLAIM-455](CLAIM-455.md)
gives an ordering, and joins the tokenizer and the memory schema under it.
[CLAIM-303](CLAIM-303.md) (Active) already says recurrence is evidence of reuse, not the
criterion; this claim says what the criterion depends on for boundaries.

## Corrections, in the assistant's voice

- A calls a token "a small-scale productive nucleus: a retained structure
  around which subsequent activity can be organized". [TERM-117](../terms.d/TERM-117.md) (Active)
  defines a productive nucleus by its causal effect, against a declared
  comparator, on forming a declared target, and separates it from a
  structural seed, an early recognizable substructure. A's gloss is nearer
  the seed. The claim does not use the term; a token could be a productive
  nucleus only if shown to change, against a comparator, how readily some
  declared target forms.
- A's "overconsolidated for another task" is not [CLAIM-758](CLAIM-758.md)'s
  overconsolidation, which is continued stabilization raising the budget
  for later acquisitions. A's sense is per-task inaccessibility of
  constituents, [CLAIM-455](CLAIM-455.md)'s kind of loss; the two are complementary, not
  the same. [TERM-182](../terms.d/TERM-182.md)'s consolidation concerns record entries replaced by a
  more economical representation that keeps the same judgment; A's
  "Nucleation's existing theory of consolidation" stretches it.

The wording of this section is the assistant's (Claude, in this session);
adopting it is the owner's call.
