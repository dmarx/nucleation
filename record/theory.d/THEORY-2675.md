---
number: 2675
status: Proposed
formerly:
- THEORY-tmprh1iu
promote_when: >-
  A later treatment of graph-coloring register allocation (a textbook
  chapter or survey) confirms that Chaitin's allocator removes nodes of
  degree below the register count, spills when blocked the node of least
  spill cost divided by degree, with spill cost as frequency-weighted
  definitions and uses adjusted for recomputation, and keeps every
  spilled value correct by stores and reloads.
title: 'A register allocator demotes the value whose recovery costs least per conflict relieved, keeping every value correct'
statement: >-
  Chaitin allocates registers by coloring the graph of computations that
  are live at once, removing safely any node with fewer neighbours than
  registers and, when none remains, spilling to storage the computation
  whose frequency-weighted cost of storing and reloading, divided by its
  number of conflicts, is least, at no cost or less when it can be
  recomputed and never when spilling it could not relieve the conflict, so
  that what is demoted is chosen by recovery cost per unit of contention
  relieved while every value stays correct
version: 1
warrant: empirical
defeated_if: >-
  A reading of the paper, or of Chaitin's later account of the same
  allocator, showing that the spill choice is not cost divided by degree
  (the SETL appendix's plain minimum cost being the rule actually used), or
  that spilled values are not reloaded at every use.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4179
bears_on:
- QUESTION-552
corroborates:
- CLAIM-1403
- CLAIM-1365
summary: >-
  Chaitin (SIGPLAN 1982; [NOTE-2572](../notes.d/NOTE-2572.md)): the literal case of demotion
  under a capacity limit, availability changed while standing is not. It
  corroborates [CLAIM-1365](../claims.d/CLAIM-1365.md) and [CLAIM-1403](../claims.d/CLAIM-1403.md), and narrows the latter's price
  to a relational one ([ARG-337](../arguments.d/ARG-337.md)).
---
<!-- pattern-ok-file: retired-citations ARG-337 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1395 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

<!-- pattern-ok-file: retired-citations CLAIM-1403, CLAIM-1365 — Proposed; the claims this reading corroborates -->

# THEORY-2675: A register allocator demotes the value whose recovery costs least per conflict relieved, keeping every value correct

## The account

Chaitin ([LIT-4179](../literature.d/LIT-4179.md)). Two registers interfere "if one of them is live
at a definition point of the other" (§2, p. 99). Nodes of degree below 32
are removed safely, since "G is 32-colorable if and only if the reduced
graph G' ... is 32-colorable". When blocked, the allocator spills "that
node, among those remaining, for which the cost of spilling it divided by
its current degree is as small as possible" (§5, p. 100), the cost being
frequency-weighted definitions and uses, with recomputation and removed
copies counted and an infinite cost where spilling "cannot help". A
spilled value is "kept in storage rather than in a register" and
reloaded at each use.

## Evidence

The method as used in the IBM 801 PL/I compiler: "thousands of programs",
with the compiler "regularly bootstrapped through itself" (§6). No
comparison of heuristics. Read in [NOTE-2572](../notes.d/NOTE-2572.md).

## What it bears on

[QUESTION-552](../questions.d/QUESTION-552.md) (what to cool under a limit), [CLAIM-1365](../claims.d/CLAIM-1365.md) (cooling is not
retiring) and [CLAIM-1403](../claims.d/CLAIM-1403.md) (recovery over frequency; narrowed in
[ARG-337](../arguments.d/ARG-337.md)).

## Parallels

- [CLAIM-1427](../claims.d/CLAIM-1427.md): coalescing merges a copy's source and target "only if these nodes do not interfere with each other" (§2, p. 99), a merge safe because no use tells the two apart.
- [CLAIM-1594](../claims.d/CLAIM-1594.md): Chaitin's spill cost, uses "weighted by its estimated execution frequency" (§5, p. 100), prices the first ground, recurring economy; recomputation, where possible, is the reconstruction the other grounds are priced against.
- [CLAIM-1395](../claims.d/CLAIM-1395.md): a parallel: a spilled value must still be stored "at each definition point" and reloaded "at each use" (§5, p. 100), so a demoted item stays wired to everything that uses it.
