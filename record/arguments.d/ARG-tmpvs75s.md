---
status: Proposed
title: 'Hayes''s ephemerons, by analogy, show that a relation can impose a retention requirement conditional on another entry, still computed as a least fixed point'
statement: >-
  An ephemeron keeps its value only while its key is reachable by another
  route, computed by tracing repeatedly until no queued key is newly
  reached; its requirement on the value depends on two sources, the
  ephemeron and its key, joined by "and", which is monotone. By analogy a
  record's relation can impose a retention requirement on its target
  conditional on a second entry's requirement (the meet of the two in the
  order), and CLAIM-1389's propagation still has a least fixed point,
  reached by iteration. The analogy carries the mechanism; it does not
  carry the ephemeron's soundness, which holds only where the tables
  cannot be enumerated
version: 1
form: analogy
grounds:
- THEORY-tmpex58u
concludes:
- CLAIM-1389
tags:
- software-engineering
- logic
- databases
date: '2026-12-13'
line:
- record-as-apparatus
- records-of-inquiry
summary: >-
  [CLAIM-1389](../claims.d/CLAIM-1389.md) starts from "weak references and ephemerons" (A29 §§2, 15);
  Hayes ([NOTE-tmpech7c](../notes.d/NOTE-tmpech7c.md)) is the ephemeron's source. It supports the claim's
  fixed-point propagation and extends it to keyed relations, whose
  requirement depends on two entries; it also marks a limit, that the
  collector's criterion presupposes tables that cannot be asked for their
  keys. Kildall's [ARG-tmpxrbrr](ARG-tmpxrbrr.md) gives the fixed point's conditions in
  general. The claim's own standing lives on [CLAIM-1389](../claims.d/CLAIM-1389.md). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmpex58u — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1389 CLAIM-1448 ARG-tmpxrbrr — Proposed; the claim this argument concludes, and entries it cites -->

# ARG-tmpvs75s: Hayes's ephemerons, by analogy, show that a relation can impose a retention requirement conditional on another entry, still computed as a least fixed point

## The inference

[CLAIM-1389](../claims.d/CLAIM-1389.md) lets each use of an entry impose a minimum retention requirement
and takes the join over uses, "propagated over the relation graph to a
fixed point", and notes that the fixed point exists "if each edge's
requirement is monotone in its source's". Hayes ([THEORY-tmpex58u](../theory.d/THEORY-tmpex58u.md)) gives a
collector relation whose requirement has two sources: "The proxy in the key
field guards the executor in the value field. The collector will not trace
the executor unless the proxy is reachable anyway" (p. 180). The second
phase "repeatedly traces ephemerons" whose keys have been reached, until
none is newly reached (p. 180), which is iteration to the least fixed
point.

## Critical questions

- **In what respect are they alike, and is that the respect the
  conclusion needs?** Both propagate a requirement over a graph from
  declared starting points to a fixed point, and in both some relations do
  not by themselves keep their target. The ephemeron's value is kept when
  the ephemeron is kept and its key is kept by some other route: a
  conjunction of two requirements, which is monotone (raising either
  cannot lower it). In [CLAIM-1389](../claims.d/CLAIM-1389.md)'s order, the requirement an ephemeron-like
  relation from e to v, keyed on k, imposes on v is the meet of what e and
  k receive. A monotone function of several sources keeps the least fixed
  point, so the claim's scheme takes such relations; the per-edge condition
  in its text is wider than it needs. This step is the assistant's, not
  Hayes's.
- **What relevant difference is there?** Two. (1) Hayes's criterion is a
  fact about what lookups can reach, and it "presupposes" that "there is no
  way to ask the table for the keys" (p. 179). A record can always be
  searched for what cites an entry, so a keyed relation in a record is a
  declared policy on retention, not a discovery of what can no longer be
  reached. (2) The collector has two levels, live or not; [CLAIM-1389](../claims.d/CLAIM-1389.md) has
  pairs of availability and fidelity. The meet is componentwise, and
  monotone there too.
- **What transfers, and what does not?** Transfers: conditional (keyed)
  retention, its monotonicity, and its computation by iteration, at a cost
  Hayes bounds by "O(nd) where n is the number of ephemerons and d is the
  length of the longest chain of ephemerons" (p. 180). Does not transfer:
  the guarantee that what the trace releases can never be asked for, and
  any help with [CLAIM-1448](../claims.d/CLAIM-1448.md)'s alternative support, which is a disjunction
  over what to keep, not a conjunction of conditions.
