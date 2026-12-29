---
number: 2666
status: Proposed
formerly:
- THEORY-tmp2muzl
promote_when: >-
  A second account of Ungar's 1984 collector (a survey, a later paper by
  Ungar, or a reimplementation report) confirming that it scavenges new
  objects from a remembered set of old objects pointing to them, tenures
  survivors of a number of scavenges into an old space reclaimed only
  offline, and costs work in proportion to the surviving new objects; or
  that finds any of these wrong. The Berkeley Smalltalk figures and the
  lifetime premise are not asked.
title: 'Scavenging young objects from a remembered set and tenuring survivors cuts reclamation cost because a scavenge costs in proportion to survivors and young objects mostly die'
short_label: "Scavenging young objects"
statement: >-
  Ungar reports Generation Scavenging in Berkeley Smalltalk: new objects
  are created in an area emptied at each scavenge by copying the live ones,
  found by tracing from a remembered set of old objects that point to new
  ones, kept by a check on stores; objects surviving enough scavenges are
  tenured into an old space reclaimed only offline; because a scavenge's
  work grows with the surviving new objects and young objects mostly die,
  reclamation fell from 13 to 1.5 percent of CPU time on the Smalltalk-80
  benchmarks with pauses under a third of a second; and tenuring fails
  when a promoted object soon becomes unreachable, wasting old space until
  the offline collection
version: 1
warrant: empirical
defeated_if: >-
  A reimplementation of the same design on a comparable workload in which
  a scavenge's cost does not grow with the surviving new objects but with
  all new objects, dead or alive, or in which the generational design
  saves nothing over reference counting.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4184
bears_on:
- QUESTION-552
summary: >-
  Ungar's Generation Scavenging (SDE 1984), read in [NOTE-2577](../notes.d/NOTE-2577.md).
  Empirical, from one system, one benchmark suite and one run; the
  lifetime premise is asserted on data the paper does not show. Read for
  [LEAD-501](../leads.d/LEAD-501.md): its economics, the saving coming from what survives, are
  what [CLAIM-1361](../claims.d/CLAIM-1361.md)'s borrowing does not carry ([ARG-334](../arguments.d/ARG-334.md)).
---
<!-- pattern-ok-file: retired-citations ARG-334 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1361 — Proposed; the claim the reading bears on -->

# THEORY-2666: Scavenging young objects from a remembered set and tenuring survivors cuts reclamation cost because a scavenge costs in proportion to survivors and young objects mostly die

## Source

Ungar (1984), [LIT-4184](../literature.d/LIT-4184.md), read in [NOTE-2577](../notes.d/NOTE-2577.md).

## The account

"All old objects that reference new ones are members of the remembered
set. Objects are added to this set as a side effect of store
instructions" (§8.1). A scavenge copies live new objects out and empties
the creation area; "Its time cost is proportional to the number of live
new objects and thus is small" (§8.1). "If a new object survives enough
scavenges, it moves to the old object area and is no longer subject to
online automatic reclamation. This promotion to old status is called
tenuring" (§8.1). The two principles (§11): "Young objects die young.
Therefore a reclamation algorithm should not waste time on old objects"
and "For young objects, fatalities overwhelm survivors"; with §9's "Copying
survivors is much cheaper than scanning corpses."

## What was actually shown

Replacing reference counting cut "the percentage of time spent reclaiming
storage-from 13% to 1.5%" (§8). Table 6: 3900 kb reclaimed, 9.1 kb
tenured, 32 scavenges, median pause 150 ms, maximum 330 ms. The tenuring
problem (§8.4): "a promoted object soon becomes unreachable and wastes old
space", 0.2 percent of garbage in the run.

## What this does not say

It does not show that young objects die young: "Measurements of object
lifetimes proved that young objects die young" (§8) refers to data the
paper does not give. And tenuring is not a judgment that an object will
stay useful; it is an exemption from online review, made "with the
expectation that their usefulness will continue" (§8.4), which can be
wrong.
