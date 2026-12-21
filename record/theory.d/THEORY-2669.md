---
number: 2669
status: Proposed
formerly:
- THEORY-tmpdwqgx
promote_when: >-
  A second account of garbage-collection theory (a handbook or a later
  formal treatment) that states the same fix-point formulation, with
  tracing as its least and reference counting as its greatest solution
  differing by the cyclic garbage, and the result that collecting a subset
  of the heap independently requires counting references at the subset's
  boundary; or that finds an error in either. Whether every high-performance
  collector is a hybrid, and the cost model's numbers, are not asked.
title: 'Tracing and reference counting solve one fix-point equation from opposite ends, and every collector of a subset counts at its boundary'
statement: >-
  Bacon, Cheng and Rajan formulate garbage collection as a fix-point
  equation in which an object's count sums the roots that point to it and
  the edges from objects whose own count is positive; tracing computes the
  least solution from the roots, reference counting the greatest from the
  objects whose counts fell, and the two differ by exactly the cyclic
  garbage; every practical collector partitions memory and assigns tracing
  or counting to each partition and boundary, so that a write barrier or a
  remembered set is counting, and any collector that reclaims a subset
  independently counts references at its boundary and cannot find garbage
  cycles that cross it
version: 1
warrant: demonstrated
defeated_if: >-
  An error in the derivation: an object graph on which the tracing
  algorithm of Figure 3 does not compute the least solution of eq. 1, or
  the counting algorithm of Figure 4 not the greatest; or a collector that
  reclaims a subset of the heap without consulting the rest and without
  any count or record of references into the subset.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4176
bears_on:
- QUESTION-552
summary: >-
  Bacon, Cheng and Rajan's unified theory (OOPSLA 2004, [NOTE-2574](../notes.d/NOTE-2574.md)), as
  an account of what tracing and counting each keep and of why partitioned
  collection is counting at the boundary. Warrant demonstrated for the
  duality and the fix-points; the classification of all collectors as
  hybrids is shown by cases. Read for [LEAD-501](../leads.d/LEAD-501.md): it qualifies the
  forgetting line's contrast of tracing and counting ([CLAIM-1412](../claims.d/CLAIM-1412.md),
  [ARG-335](../arguments.d/ARG-335.md)) and its tiers and regional passes ([TERM-186](../terms.d/TERM-186.md), [LEAD-315](../leads.d/LEAD-315.md)).
---
<!-- pattern-ok-file: retired-citations ARG-335 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1412, TERM-186 — Proposed; the claim and term the reading qualifies -->
<!-- pattern-ok-file: retired-citations CLAIM-1389, CLAIM-1403 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2669: Tracing and reference counting solve one fix-point equation from opposite ends, and every collector of a subset counts at its boundary

## Source

Bacon, Cheng and Rajan (2004), [LIT-4176](../literature.d/LIT-4176.md), read in [NOTE-2574](../notes.d/NOTE-2574.md).

## The account

Garbage collection is the fix-point of eq. 1 (§3.2): ρ(x) = [x : x ∈ R] ⊎
[(w, x) : (w, x) ∈ E ∧ ρ(w) > 0], with the zero-count objects reclaimed.
Tracing starts from the roots with counts at zero and increments; counting
starts from over-estimates and decrements. "while tracing computes the
least fix-point ... reference counting computes the greatest fix-point. The
set difference between these two solutions comprises the cyclic garbage"
(§3.4); without cycles "reference counting computes the graph complement
of tracing" (§3.1).

Every practical collector is a hybrid: "the only fundamental differences
between various collectors are in the division of storage, and in the
assignment of responsibility for maintenance of reference counts in the
different divisions to either tracing or reference counting" (§4). A
remembered set "is in fact a set representation of non-zero reference
counts" (§4.3.1), and "any algorithm that collects some subset of objects
independently is fundamentally making use of reference counting" (§6.1),
which is why cycles across partitions defeat partition-local collection
(§6.4) unless objects are moved together, as the train algorithm does
(§6.3.2).

## What was actually shown

The duality is shown by writing both algorithms in one notation (Figures 3
and 4) and checking that each computes a solution of eq. 1; the
least/greatest characterization follows. The hybrid classification is shown
collector by collector (deferred counting, generational variants, train,
older-first, distributed, log-structured filesystem). The cost model is a
framework with implicit coefficients, not a measurement.

## What this does not say

That liveness ought to be reachability: the account takes a complete root
set as given. That counting is a popularity score: it asks whether any
counted object refers to an object, not how many do. Nothing about records;
the bearing on the forgetting line is by analogy.

## Parallels

- [CLAIM-1403](../claims.d/CLAIM-1403.md): Bacon, Cheng and Rajan price a collector by collection cost κ, frequency φ, mutation overhead µ and metadata space σ, τ = φκ + µ (§7, eq. 6); the claim prices a tier per entry, they price the policy that maintains tiers, which the claim's transition term only touches.
- [THEORY-380](THEORY-380.md): a parallel: garbage collection written as a fixed point of a monotone system over the object graph, tracing its least solution and reference counting its greatest (§3.2); [THEORY-380](THEORY-380.md)'s provenance is a least fixed point of the same kind, and [CLAIM-1389](../claims.d/CLAIM-1389.md)'s retention join a third.
