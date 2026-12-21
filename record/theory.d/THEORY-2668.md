---
number: 2668
status: Proposed
formerly:
- THEORY-tmp9m3cy
promote_when: >-
  A mechanized proof, or a published formal proof, of the final algorithm
  of the paper (mutator M2, collector with C1 split into its atomic steps)
  establishing CC1 and CC2 under the paper's assumptions; or a
  counterexample to either. The paper's claim that some mutator cooperation
  is unavoidable is asked only as far as its counterexample shows it.
title: 'A collector can reclaim concurrently with a program that rewires the graph only if the program cooperates and never revives garbage'
statement: >-
  Dijkstra, Lamport, Martin, Scholten and Steffens give a collector that
  marks and reclaims concurrently with a mutator that only redirects edges
  of reachable nodes towards reachable nodes, so that garbage is never made
  reachable again; it reclaims only garbage, and every garbage node present
  at the start of an appending phase by the end of the next, provided the
  mutator shades the target of each edge it redirects before redirecting
  another; some such cooperation is unavoidable, since a node can stay
  reachable while a collector that inspects one node at a time never sees
  it so; and the invariant kept is not the strict tricolor one (no edge
  from black to white), which the authors could not maintain at fine
  grain, but a weaker one (a path of white-targeted edges from a gray node
  to every white reachable node, and at most the last placed edge black to
  white)
version: 1
warrant: demonstrated
defeated_if: >-
  An interleaving of the final mutator (M2.1, M2.2) and collector (C1.1 to
  C1.5) in which a reachable node is appended to the free list, or a
  garbage node present at the start of an appending phase is not appended
  by the end of the next; or a collector that inspects nodes one at a time,
  with no action by the mutator, and reclaims correctly under arbitrary
  edge redirection.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4187
bears_on:
- QUESTION-552
summary: >-
  Dijkstra et al. (CACM 1978, [NOTE-2578](../notes.d/NOTE-2578.md)), as an account of when
  collection can overlap mutation. Warrant demonstrated, on the authors'
  informal proof, which they say is no substitute for a formal one. Read for
  [LEAD-501](../leads.d/LEAD-501.md) on pruning a record while filing continues: its premise
  that garbage is never revived fails in a record ([CLAIM-1412](../claims.d/CLAIM-1412.md),
  [ARG-339](../arguments.d/ARG-339.md)), and its mutator duty is the barrier [CLAIM-1395](../claims.d/CLAIM-1395.md) proposes.
---
<!-- pattern-ok-file: retired-citations ARG-339 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1412, CLAIM-1395 — Proposed; the claims the reading bears on -->

# THEORY-2668: A collector can reclaim concurrently with a program that rewires the graph only if the program cooperates and never revives garbage

## Source

Dijkstra, Lamport, Martin, Scholten and Steffens (1978), [LIT-4187](../literature.d/LIT-4187.md), read
in [NOTE-2578](../notes.d/NOTE-2578.md).

## The account

The correctness criteria are "CC1: Every garbage node is eventually
appended to the free list. More precisely, every garbage node present at
the beginning of an appending phase will have been appended by the end of
the next appending phase" and "CC2: Appending a garbage node to the free
list is the collector's only modification of (the shape of) the data
structure" (§3, p. 969). The proof of CC2 uses that the mutator "only
redirects edges towards already reachable nodes and, hence, leaves garbage
garbage" (§4, p. 971).

"A counterexample taught us that the goal 'no extra overhead for the
mutator' is unattainable" (§4, p. 970). The first invariant, "P1: 'no edge
points from a black node to a white one'", was "a stronger relation than we
could maintain" at fine grain (§4, p. 972), after a design that split
shading from redirection let a reachable node be "erroneously appended to
the free list". The final solution keeps "P2: 'for each white reachable
node, there exists a propagation path leading to it'" and "P3: 'only the
last edge placed by the mutator may lead from a black node to a white
one'" (§5, p. 972), with a mutator that shades the target of the previously
redirected edge (M2).

## What was actually shown

An informal invariant proof, stepwise from coarse-grained to fine-grained
solutions, on a graph of fixed size with two out-edges per node and one
mutator. The authors "do not regard [it] as an adequate substitute for a
formal correctness proof". The necessity of cooperation is shown by one
counterexample against a collector that observes one node at a time.

## What this does not say

Anything about cost or practice ("no practical significance is claimed");
anything about a mutator that can revive garbage, which its proof
excludes.

## Parallels

- [LEAD-289](../leads.d/LEAD-289.md): background. Collecting while the graph changes does not arise for a prototype that traces a fixed tree; it would once a worklist is acted on while filing continues ([LEAD-315](../leads.d/LEAD-315.md)).
