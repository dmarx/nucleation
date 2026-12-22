---
number: 2676
status: Proposed
formerly:
- THEORY-tmps0cc6
promote_when: >-
  A reading of a later survey of program slicing confirms Weiser's
  definition of a slice as a statement deletion preserving a declared
  projection of behaviour on halting runs, the undecidability and
  non-uniqueness of statement-minimal slices, and that dataflow slicing
  includes every statement that can affect the criterion, possibly with
  more.
title: 'What may be dropped from a program is relative to a declared observation, and the least such dropping is uncomputable'
statement: >-
  Weiser defines a slice as any deletion of statements from a program
  that preserves, on every halting input, the values of chosen variables
  at a chosen point; he shows that the smallest slice is uncomputable and
  not unique, and computes conservative slices by propagating relevance
  backward from the criterion through data and through the branches that
  govern relevant statements, so that what may be dropped is relative to
  a declared observation and is always over-kept
version: 1
warrant: demonstrated
defeated_if: >-
  An algorithm that finds statement-minimal slices for arbitrary
  programs, or a flaw in the reduction from halting on p. 353; or a
  program on which Weiser's dataflow slice omits a statement that can
  change the criterion's values on some halting input.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4186
bears_on:
- QUESTION-552
- QUESTION-105
corroborates:
- CLAIM-1412
summary: >-
  Weiser (IEEE TSE 1984; [NOTE-2571](../notes.d/NOTE-2571.md)): program slicing, read as an
  account of criterion-relative forgetting with a proof that the least
  safe forgetting cannot be computed. It bounds the rule [QUESTION-552](../questions.d/QUESTION-552.md) asks
  for, and corroborates [CLAIM-1412](../claims.d/CLAIM-1412.md)'s relativity to declared roots.
---
<!-- pattern-ok-file: retired-citations CLAIM-1365, CLAIM-1403 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

<!-- pattern-ok-file: retired-citations CLAIM-1412 — Proposed; the claim this reading corroborates -->

<!-- pattern-ok-file: retired-citations CLAIM-1448 — not in force; an entry this reading runs parallel to, added in the review of the upkeep sweep of 2026-12-21 -->
# THEORY-2676: What may be dropped from a program is relative to a declared observation, and the least such dropping is uncomputable

## The account

Weiser ([LIT-4186](../literature.d/LIT-4186.md)). "A slice is now defined behaviorally as any subset
of a program which preserves a specified projection of its behavior"
(p. 353). "There does not exist an algorithm to find statement-minimal
slices for arbitrary programs", and minimal slices "are not unique";
dataflow builds "conservative slices, guaranteed to have the slice
properties but with possibly too many statements" (p. 353). Relevance runs
backward through definitions and through branches that "can choose to
execute or not execute some statement" in the slice (p. 354), to a least
fixed point.

## Evidence

The theorem's reduction from halting (p. 353); the algorithm and its
complexity (p. 354); slices of 19 compilers (Table I, p. 356). Read in
[NOTE-2571](../notes.d/NOTE-2571.md).

## What it bears on

[QUESTION-552](../questions.d/QUESTION-552.md) and [QUESTION-105](../questions.d/QUESTION-105.md): a checkable rule for what may go can be
sound, not minimal. [CLAIM-1412](../claims.d/CLAIM-1412.md): what is useless is relative to the
declared outputs, and the original is kept.

## Parallels

- [CLAIM-1403](../claims.d/CLAIM-1403.md): Weiser weighs reusing earlier slicing work "at the expense of remembering the value of R for all slices" (p. 355): retention against reconstruction, named but not priced.
- [CLAIM-1427](../claims.d/CLAIM-1427.md): a slice is a condensation exact for one declared family of observations and no other, "there is no way to guarantee that a slice will fail to halt whenever the original program fails to halt" (footnote 1, p. 353), safety relative to a declared family as in the claim; the merging of slices within 30 statements (p. 356) is a lossy condensation with no such condition.
- [CLAIM-1365](../claims.d/CLAIM-1365.md): a parallel: a slice is a view for one purpose, and the original program keeps its standing.
- [CLAIM-1448](../claims.d/CLAIM-1448.md): "statement-minimal slices are not unique" (p. 353): two minimal ways of meeting one observation and no least, the shape of the claim; dataflow slicing resolves it by the claim's first horn, keeping every definition that may reach. A parallel, no relation.
