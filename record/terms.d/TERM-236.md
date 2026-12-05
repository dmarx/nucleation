---
number: 236
status: Proposed
formerly:
- TERM-tmpoqhbf
title: 'developmental interaction matrix'
statement: >-
  For a learner in organization z, the directed, state- and budget-
  dependent array G_z(a, p) = C_z(p; τ) − C_{z_a}(p; τ), where C_z(p; τ)
  is the least resource expenditure for z to acquire capability p to
  reliability τ under declared admissible procedures and z_a is z after
  acquiring a: positive where acquiring a makes p cheaper
  (complementarity), negative where dearer (interference); not in general
  a metric, a Hessian or a fixed prerequisite graph
version: 1
tags:
- learning-theory
- operations-research
date: '2026-12-04'
line:
- learning-and-inquiry
summary: >-
  A's, from §3 of the second turn of the exchange on developmental active
  learning the owner pasted on 2026-12-04, developing [CLAIM-756](../claims.d/CLAIM-756.md) into a
  measurable quantity. A names five phenomena: developmental
  complementarity, interference, centrality, asymmetry and bottlenecks.
  The assistant notes that a pairwise array at one state cannot show joint
  enabling ([CLAIM-1370](../claims.d/CLAIM-1370.md)), which only the set function over acquisitions, or
  the arrays at the states acquisitions reach, recovers. The wording is
  A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-756 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-1370 — Proposed, Unfetched or new; entries this one is set against or built from -->

# TERM-236: developmental interaction matrix

## Sense

- **Complementarity**: one acquisition lowers another's cost.
- **Interference**: it raises another's cost.
- **Centrality**: it lowers the costs of many.
- **Asymmetry**: G(a, p) need not equal G(p, a).
- **Bottlenecks**: whole families stay expensive until an enabling
  acquisition occurs.

A's figure is a hypothetical in which a notation lowers many costs, and an
abstraction aids verification while making another acquisition dearer.

## Where the record holds it

[CLAIM-756](../claims.d/CLAIM-756.md) holds the scalar case: an acquisition valued by what it does to
the cost of later ones. [CLAIM-1370](../claims.d/CLAIM-1370.md) holds the joint case: a distinction
that becomes consequential only through several capacities held together.

## What a pairwise array misses (the assistant's note)

Let acquiring p cost 10 unless both a and b are held, when it costs 1. Then:
- G_z(a, p) = 0 and G_z(b, p) = 0;
- G_z({a, b}, p) = 9;
- G_{z_a}(b, p) = 9.

The array at z shows nothing. The joint effect appears only in the array at
z_a, or in the set function G_z(S, p) = C_z(p) − C_{z_S}(p). A's
"bottlenecks" are of this kind, so the term needs the set function, or
arrays at every reachable state, to carry them. This was checked with
python3 -I on 2026-12-04. The wording is the assistant's (Claude, in this
session); adopting it is the owner's call.
