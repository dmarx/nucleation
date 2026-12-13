---
status: Proposed
title: 'The collectors'' premise that garbage stays unreachable, failing in a record, shows by contrast that reachability yields review candidates, not disposals'
statement: >-
  A garbage collector may reclaim what no root reaches because no legal
  sequence of program actions can reach it again, and concurrent collectors
  are proved correct only for a mutator that never makes garbage reachable;
  a record differs in that one respect, since a filer can cite any entry in
  the tree, so in a record unreachability from declared roots does not
  license disposal and gives at most a candidate for review, as CLAIM-1412
  holds
version: 1
form: contrast
grounds:
- THEORY-tmp0lsym
- THEORY-tmp9m3cy
concludes:
- CLAIM-1412
tags:
- software-engineering
- databases
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  Support for [CLAIM-1412](../claims.d/CLAIM-1412.md)'s "a candidate for review and not for disposal"
  from the collectors' own statement of their guarantee: Wilson
  ([NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md)) and Dijkstra et al. ([NOTE-tmpha6tx](../notes.d/NOTE-tmpha6tx.md)). The claim argues it
  from kinds of liveness a graph cannot show; this is a second line, from
  the premise that makes disposal safe in a collector and fails in a
  record. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmp0lsym THEORY-tmp9m3cy — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 CLAIM-1403 — Proposed; the claim this argument concludes, and one cited -->

# ARG-tmpy5jte: The collectors' premise that garbage stays unreachable, failing in a record, shows by contrast that reachability yields review candidates, not disposals

## The inference

Wilson ([THEORY-tmp0lsym](../theory.d/THEORY-tmp0lsym.md)) states the collector's guarantee and its premise
together: "Any object that is not reachable from the root set is garbage,
i.e., useless, because there is no legal sequence of program actions that
would allow the program to reach that object. Garbage objects therefore
can't affect the future course of the computation" (§1.2, p. 3). Dijkstra
et al. ([THEORY-tmp9m3cy](../theory.d/THEORY-tmp9m3cy.md)) prove their concurrent collector correct using
that the mutator "only redirects edges towards already reachable nodes and,
hence, leaves garbage garbage" (§4, p. 971).

In a record the premise fails: any new entry may cite any entry in the
tree, whether or not a declared root reaches it, and [CLAIM-1412](../claims.d/CLAIM-1412.md)'s
developmental liveness is this ("A new root can emerge around something
that had no path from any existing root"). With the premise gone, the
guarantee does not follow, and unreachability is evidence for review only.

## Critical questions

- **Is everything said to be held fixed really fixed?** The two cases
  share the structure: items, references, a root set, a trace. They differ
  also in that a record's roots are declared and partial, which makes the
  conclusion stronger, not weaker.
- **Does changing the factor change anything else?** Allowing references
  to unreachable items is what breaks the guarantee; the collectors'
  literature names it as the premise (Wilson) and uses it in the proof
  (Dijkstra et al.).
- **Is the case realistic?** Yes: citing an old, uncited entry is ordinary
  filing, and the record's rule of retirement by status, never deletion,
  already presumes it.
- **What it does not show:** that unreached entries should be kept hot, or
  how to choose among them; [CLAIM-1403](../claims.d/CLAIM-1403.md) and [QUESTION-552](../questions.d/QUESTION-552.md) hold those.
