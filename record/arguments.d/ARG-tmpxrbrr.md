---
status: Proposed
title: 'Kildall''s dataflow theorems, applied to retention requirements, show that their join over uses reaches one fixed point in any order, and equals what each chain of uses requires only when every relation''s rule distributes over the join'
version: 1
form: formal-application
grounds:
- THEORY-tmpyuype
concludes:
- CLAIM-1389
tags:
- software-engineering
- databases
- logic
date: '2026-12-13'
line:
- record-as-apparatus
- records-of-inquiry
summary: >-
  Kildall's Theorems 1-2 and Corollary 1 ([THEORY-tmpyuype](../theory.d/THEORY-tmpyuype.md)) carry over to
  [CLAIM-1389](../claims.d/CLAIM-1389.md)'s propagation of retention requirements: on a finite lattice
  the iteration terminates and its result does not depend on the order
  entries are processed. They show more than [CLAIM-1389](../claims.d/CLAIM-1389.md)'s body relies on
  only if each relation's requirement rule distributes over the join;
  with monotonicity alone the result is the least fixed point, which may
  exceed what any single chain of uses requires. The wording is the
  assistant's (Claude, in this session).
status_note: 'Proposed: the mapping holds, but the stronger reading (equality with the chain-wise requirement) needs distributive rules, which [CLAIM-1389](../claims.d/CLAIM-1389.md) does not state.'
---
<!-- inactive-ok-file: THEORY-tmpyuype — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1389 CLAIM-1448 — Proposed; the claim concluded and the claim on alternative support -->

# ARG-tmpxrbrr: Kildall's dataflow theorems, applied to retention requirements, show that their join over uses reaches one fixed point in any order, and equals what each chain of uses requires only when every relation's rule distributes over the join

## The inference

[CLAIM-1389](../claims.d/CLAIM-1389.md) propagates each entry's requirement, a pair of availability
and fidelity, over the relation graph "to a fixed point", and its body
notes that on a finite lattice with monotone propagation "iteration from
the bottom reaches the least fixed point". Kildall ([LIT-tmpr8yno](../literature.d/LIT-tmpr8yno.md), §3)
proves the same shape of result for program analysis: a finite
semilattice, a local function per node, a worklist iteration that halts
(Theorem 1), reaches the meet over all paths (Theorem 2), and does so in
any processing order (Corollary 1). Retention runs in the direction of
his live-expression analysis, from uses back to what is used, with join
in place of meet (his union).

## Critical questions

**Does the mapping premise hold?** Yes, for the structure: entries are
nodes, relations are edges, the requirement lattice (cold ⪯ warm ⪯ hot,
stub ⪯ capsule ⪯ full, componentwise) is finite, and each relation's
requirement rule is the local function. Pins are entry pools at fixed
nodes, as Kildall's entry pool set is.

**Are the model's assumptions met?** In part. Kildall's Theorem 2 needs
the homomorphism property, f(N, x ∧ y) = f(N, x) ∧ f(N, y) (§3, p. 196).
Its dual here is that each relation's rule distributes over the join.
[CLAIM-1389](../claims.d/CLAIM-1389.md)'s rules are stated per relation as fixed minima ("Preserve the
load-bearing content ...") and may be monotone without being
distributive. With monotonicity alone, termination on a finite lattice and
a unique least fixed point still follow (the claim's own note), but the
result need not equal the requirement read along each chain of uses and
then joined, which is what "the least the declared organization obliges"
would mean path by path. Where rules are constant per relation they
distribute trivially, and the two coincide.

## Verdict

Proposed: the reading corroborates [CLAIM-1389](../claims.d/CLAIM-1389.md)'s mechanism ([THEORY-tmpyuype](../theory.d/THEORY-tmpyuype.md)
`corroborates` [CLAIM-1389](../claims.d/CLAIM-1389.md)) and narrows what it computes to the least fixed
point unless the rules distribute. [CLAIM-1448](../claims.d/CLAIM-1448.md)'s alternative support is a
separate failure, of the lattice model itself, which this reading does
not touch.
