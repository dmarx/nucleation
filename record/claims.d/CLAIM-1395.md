---
number: 1395
status: Proposed
formerly:
- CLAIM-tmpdkwbk
title: 'Cooling must leave dependencies visible'
statement: >-
  A governed record may take an entry out of ordinary discovery but not out
  of accountability: a cooled or condensed entry must still be found by the
  checks that follow dependencies, so that a change to its grounds still
  raises the review it would raise if the entry were in default retrieval,
  and the record can do this without rescanning what is cold by keeping an
  index of the references that cross from one tier to another, updated
  whenever a relation, a tier or a consolidation changes
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A case in which keeping dependencies on cold entries visible costs more
  than the corrections it enables, on the record's own history: retired or
  cold entries whose grounds changed and whose dependants needed no
  review; or a showing that an index of cross-tier references cannot be
  kept correct more cheaply than a rescan.
tags:
- design-rationale
- databases
- software-engineering
date: '2026-11-26'
line:
- record-as-apparatus
- records-of-inquiry
bears_on:
- QUESTION-552
uses:
- TERM-186
summary: >-
  A27 §11 of the exchange "Alignment consequences brainstorm" (ChatGPT,
  2026-11-26): "Exclude cold knowledge from ordinary discovery without
  excluding it from institutional accountability", or "archival becomes
  another mechanism for silencing inconvenient information". A cites
  luria's corollary "a suppression must not become a silence" ([LU-DP-001](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-1)),
  rightly. A29 §4 gives the mechanism, from generational garbage
  collection: remembered sets and write barriers, an index of references
  across tiers checked when a relation is added, a reference changes
  sense, an entry changes tier, a consolidation changes what satisfies a
  dependency, or a protected root changes. The wording is A's (ChatGPT, in
  the exchange of 2026-11-26); adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-tmpnjs8j — Rejected; the argument on this claim's mechanism, cited in the note of 2026-12-13 on Lieberman and Hewitt and Ungar -->

# CLAIM-1395: Cooling must leave dependencies visible

## The claim

A27 §11: "cooling an entry should not make Luria stop recognizing
dependencies on it. If the grounds of a warm or cold claim change, the
appropriate review obligation should still be discoverable, even if
determining its substance requires rehydrating the original material."

The record's retirement already works this way. Retiring an entry
"reports what rests on it and leaves whether each dependant falls to a
judgment" ([CLAIM-664](CLAIM-664.md)); a cooled entry is the same report at one remove,
where the dependant, not the retired entry, is the one out of the way. The
claim is that cooling must not be the exception to luria's first
principle ([LU-DP-001](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-1)): an acknowledgement that hides a warning is counted,
and a tier that hides a dependency must be too.

## The mechanism

A29 §4. A generational collector that collects only young objects must
know which old objects point at young ones; it keeps a remembered set,
maintained by a write barrier on every store that crosses generations.
"Suppose a cold claim is cited as a premise in a new hot claim. Luria need
not scan the entire cold archive during every maintenance pass. It can
maintain an index of cross-tier dependencies." The barrier is a check run
whenever:

- a new relation is added;
- an existing reference changes its semantics;
- an entry moves between retention tiers;
- a consolidation changes which representation satisfies a dependency;
- a protected root is added or removed.

A: "A small addition to the relation index might yield substantial savings
in maintenance work."

## A condition A states

A27 §13: tiers help only if the record's readers respect them. An agent
that greps the whole tree meets cold entries anyway, and one that reads
only the views would miss a dependency the views leave out. So the claim
needs luria to provide the retrieval surfaces, a search that honours tiers
and a dependency check that ignores them, "not merely conventions about how
agents ought to search".

## Note of 2026-12-13: Bacon, Cheng and Rajan (2004), read

Bacon, Cheng and Rajan ([LIT-tmp94ci9](../literature.d/LIT-tmp94ci9.md), [NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md)) confirm the mechanism
and show what it is: "The remembered set is in fact a set representation of
non-zero reference counts" (§4.3.1), and "any algorithm that collects some
subset of objects independently is fundamentally making use of reference
counting" (§6.1). A cross-tier index is a reference count at the tier
boundary, with counting's per-change cost and its blindness to cycles that
cross the boundary. They also note the direction: "Since we do not keep
track of pointers from the nursery into the mature space, the mature space
can not be collected independently." Qualifies; see [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md).

## Note of 2026-12-13: Wilson (1992), read

Wilson ([LIT-tmpel7o9](../literature.d/LIT-tmpel7o9.md), [NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md), §4.2, p. 29) gives the direction
collectors remember and why: "all references from old to new memory must be
located at scavenge time", and tracking new-to-old "is more costly, however,
because there are typically many more pointers from new to old than from
old to new". This claim's case, "a cold claim is cited as a premise in a new
hot claim", is new-to-old, the direction collectors leave unrecorded, and
its purpose, review of hot dependants when a cold entry's grounds change,
is not the remembered set's. The barrier carries over; A29 §4's "small
addition to the relation index" does not. [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md), Rejected, holds
the judgement; the claim's statement is not thereby defeated, and its
`defeated_if` (an index no cheaper than a rescan) is still open.

## Note of 2026-12-13: Dijkstra, Lamport, Martin, Scholten and Steffens (1978), read

A parallel. In Dijkstra et al. ([LIT-tmpq9pph](../literature.d/LIT-tmpq9pph.md), [NOTE-tmpha6tx](../notes.d/NOTE-tmpha6tx.md)) the mutator
must shade the target of each edge it redirects, and a counterexample shows
"the goal 'no extra overhead for the mutator' is unattainable" (§4, p. 970)
when collection overlaps mutation: the barrier this claim proposes on every
new relation is of the same kind, and some such check is unavoidable if
review runs while filing continues.

## Note of 2026-12-13: Chaitin (1982), read

Parallel ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md)); no relation. A spilled value must
still be stored "at each definition point" and reloaded "at each use"
(§5, p. 100): a demoted item stays wired to everything that uses it.

## Note of 2026-12-13: Lieberman and Hewitt (1981) and Ungar (1984), read

Bears against the mechanism's cost, with [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md). Lieberman and
Hewitt's entry tables ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md), §4, pp. 9-10), the first remembered
set, hold only pointers from older to younger objects, because creation
makes backward pointers and "We expect these pointers to be relatively
rare". Ungar's remembered set ([NOTE-tmph2o1v](../notes.d/NOTE-tmph2o1v.md), Table 6) held 320 objects and
cost 0.1 percent of CPU time for the same reason. A new hot entry citing an
old cold one is a backward pointer, the common direction, so neither
figure carries over to an index of such references. Lieberman and Hewitt's
§9 asks for the "Proportion of forward vs. backward pointers"; its record
analogue, the share of relations from older entries to newer ones, would
size the index. The note is the assistant's (Claude, in this session).
