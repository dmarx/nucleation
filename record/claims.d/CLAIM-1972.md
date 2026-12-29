---
number: 1972
status: Proposed
formerly:
- CLAIM-tmptl3mq
title: 'A reaction catalysed only by its own product is a RAF set, so catalytic closure does not bring organizational closure without a second constraint'
short_label: "RAF sets need not close"
statement: >-
  A single reaction that makes a molecule from food and is catalysed by
  that molecule is a reflexively autocatalytic and food-generated set, and
  so is a single reaction catalysed only by a food molecule; read with the
  catalyst as the constraint, the first has one constraint producing
  itself and the second a constraint supplied from outside, and neither is
  closure in Montévil and Mossio's sense, which needs at least two
  constraints each produced by another in the set. So catalytic closure in
  Hordijk and Steel's sense does not by itself bring organizational
  closure: what it can lack is a second, mutually dependent constraint,
  and whether a RAF with two or more mutually catalysing members brings it
  turns on time scales the RAF definition does not mention
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A reading on which the catalyst of a RAF reaction is not a constraint in
  Montévil and Mossio's sense, so that the RAF and closure are not
  comparable at all; or a reading of the RAF definition (in Hordijk and
  Steel 2004 or a later statement) that excludes a reaction catalysed by
  its own product or by food alone. Not defeated by the observation that
  such RAFs are degenerate, which is the point.
tags:
- philosophy-of-biology
- complex-systems
- mathematics
date: '2026-12-08'
line:
- distributed-agency
- formal-apparatus
rests_on:
- CLAIM-395
- CLAIM-516
grounds:
- THEORY-2612
bears_on:
- QUESTION-580
summary: >-
  Filed from [LEAD-399](../leads.d/LEAD-399.md)'s reading of Hordijk's restatement of the RAF
  definition ([LIT-3862](../literature.d/LIT-3862.md), stand-in for [LIT-3552](../literature.d/LIT-3552.md)), which counts food
  molecules as catalysts and has no bar on a reaction catalysed by its
  own product. It answers [QUESTION-580](../questions.d/QUESTION-580.md) for the degenerate RAFs only: they
  meet catalytic closure and fail organizational closure, the missing
  architecture being a second constraint. The interpretive step is
  reading a RAF's catalyst as a constraint, which [QUESTION-580](../questions.d/QUESTION-580.md) itself
  does. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2612 — Proposed; the reading of the RAF definition the claim applies -->

# CLAIM-1972: A reaction catalysed only by its own product is a RAF set, so catalytic closure does not bring organizational closure without a second constraint

## The argument

- **The RAF side.** By the definition as restated by Hordijk
  ([THEORY-2612](../theory.d/THEORY-2612.md)), a set R′ is RAF if each reaction has at least one
  catalyst and all its reactants in the closure of the food set under R′,
  the closure computed regardless of catalysis. Take R′ = {f → p}, food
  {f}, catalysis (p, f → p). The closure of {f} is {f, p}; p catalyses the
  reaction and f is its reactant, so R′ is a RAF, irreducible. With
  catalysis (f, f → p) instead, the same holds. The RAF algorithm returns
  both ([CASE-476](../cases.d/CASE-476.md)).
- **The closure side.** Read the catalyst p as a constraint on the
  conversion f → p, as [QUESTION-580](../questions.d/QUESTION-580.md) does when it sets catalytic closure
  against constraint closure. In the first RAF, p's production depends on
  p alone: a one-member production cycle, which [CLAIM-516](CLAIM-516.md) says satisfies
  its necessary condition and is not closure, and which [CLAIM-395](CLAIM-395.md) shows
  cannot be closure, a closed set needing at least two constraints. In the
  second, the constraint is food, supplied from outside: [CLAIM-516](CLAIM-516.md)'s
  externally maintained case.
- **So** catalytic closure, as Hordijk and Steel define it, is met by
  systems that fail organizational closure, and the missing architecture
  in these is a second constraint dependent on the first and the first on
  it. This is one branch of [QUESTION-580](../questions.d/QUESTION-580.md)'s "What would count as an
  answer", for the degenerate RAFs.

## What it does not say

- Anything about RAFs whose catalysts are two or more mutually produced
  molecules. Whether they meet closure turns on [CLAIM-395](CLAIM-395.md)'s slow and fast
  dependences: each catalyst would have to be conserved at the time scale
  of the reaction it catalyses and produced at a slower one, and the RAF
  definition has no time scales. That remains open.
- That the reading of a catalyst as a constraint is forced. Blokhuis,
  Lacoste and Nghe ([LIT-3570](../literature.d/LIT-3570.md)) write a catalyst as an allocatalytic cycle of
  species, and note that whether a network is a RAF depends on the level of
  description; on their convention a self-catalysing species is a
  two-species core, but its second species is the catalyst's bound
  intermediate, not a second constraint, so the argument is unchanged.
