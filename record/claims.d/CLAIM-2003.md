---
number: 2003
status: Proposed
formerly:
- CLAIM-tmp1emmw
title: 'A collector fixes what may go by a test and leaves only the timing to policy; a record has no such test, so its timing policy decides what goes'
short_label: "Records lack a drop test"
statement: >-
  In the garbage collectors and compiler analyses read for the forgetting
  lead, what may be dropped is fixed by a criterion (reachability from
  roots, neededness, a declared slice), and the policy (which region is
  examined how often, when an object is promoted, when a table entry is
  cleared) decides only when the droppable is found and at what cost,
  never what is kept. A record of inquiry has no criterion that settles
  what can never be used again, since any later filing may cite any entry;
  so its review policy (what it examines, how often, by what signal of use)
  decides what stays in view, and a policy driven by observed use then
  confirms itself. A record can have the separation only to the extent that
  it declares roots and treats what they fail to reach as a candidate for
  review, not a verdict.
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Any one of three. (1) A collector or compiler analysis in which the
  scheduling policy, with the criterion held fixed, changes which objects
  are ultimately reclaimed, other than by when; tenured garbage that a later
  full collection frees does not count. (2) A record whose retention
  decisions stay the same when its review schedule and its signal of use
  are changed, without declared roots or any other criterion fixed in
  advance, which would show a record can separate the two without
  declaring roots. (3) An argument that the claim says nothing beyond
  CLAIM-1412 (reachability yields review candidates, not disposals) and
  CLAIM-1368 (retention by use confirms itself) taken together: that the
  step from "no criterion" to "the policy decides" is already stated by
  either.
tags:
- software-engineering
- epistemology
- design-rationale
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
bears_on:
- QUESTION-552
rests_on:
- CLAIM-1412
grounds:
- THEORY-2667
- THEORY-2666
- THEORY-2670
- THEORY-2664
- THEORY-2669
- THEORY-2676
- THEORY-2677
summary: >-
  Drawn across the forgetting lead's readings (read-and-file step 12),
  offered to the owner on 2026-12-13 as "the test-versus-timing theory" and
  filed at the owner's request: "file the test-versus-timing theory as a
  proposed claim". It is the lead's answer to what the four strands suggest
  together, in the closing note on [QUESTION-552](../questions.d/QUESTION-552.md). The wording is the
  assistant's (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CLAIM-1412, THEORY-2664, THEORY-2666, THEORY-2667, THEORY-2669, THEORY-2670, THEORY-2676, THEORY-2677, CLAIM-1361, CLAIM-1368, CLAIM-1395, ARG-339, ARG-333, ARG-334, ARG-330, THEORY-2671, THEORY-2665, THEORY-2675, THEORY-2672 — Proposed; the forgetting lead's readings and arguments, and the claims they bear on, cited with their standing -->

# CLAIM-2003: A collector fixes what may go by a test and leaves only the timing to policy; a record has no such test, so its timing policy decides what goes

## The argument

**In the sources, the criterion and the policy come apart.** Each collector
read for the forgetting lead fixes what may be reclaimed by reachability
from roots, and varies only when and at what cost it finds it. Lieberman
and Hewitt say of their lifetime choices that they "will have no effect
upon the semantics of the program, it will only affect the efficiency of
garbage collection" ([THEORY-2667](../theory.d/THEORY-2667.md), §10, p. 19). Ungar's tenuring decides
how often an object is examined, and its failure, premature tenuring,
delays reclamation without changing what is garbage ([THEORY-2666](../theory.d/THEORY-2666.md)).
Hayes's ephemerons change the criterion itself, and say exactly when: an
association may lapse because "there is no way to ask the table for the
keys" ([THEORY-2670](../theory.d/THEORY-2670.md), p. 179). Bacon, Cheng and Rajan show that counting
and tracing are two solutions of one equation, so the choice between them
is a choice of criterion, not of schedule ([THEORY-2669](../theory.d/THEORY-2669.md)). The compiler
analyses have the same shape: liveness and neededness are criteria fixed by
the program and a declared set of effects, and the order in which the
analysis runs does not change its result ([THEORY-2677](../theory.d/THEORY-2677.md)), while Weiser
fixes what may be dropped by a declared slicing criterion
([THEORY-2676](../theory.d/THEORY-2676.md)).

**The criterion's guarantee rests on a premise a record lacks.** An
unreachable object is garbage "because there is no legal sequence of
program actions that would allow the program to reach that object"
(Wilson, [THEORY-2664](../theory.d/THEORY-2664.md), §1.2, p. 3). In a record any later filing may cite
any entry, so no structural fact settles that an entry will never be needed
again. [CLAIM-1412](CLAIM-1412.md), on which this claim rests, draws the conservative half
of the conclusion: reachability from declared roots yields candidates for
review, not disposals ([ARG-339](../arguments.d/ARG-339.md)).

**The step this claim adds.** Without a criterion that settles what may go,
nothing holds what is kept fixed while the policy varies. Whatever decides
which entries are examined, how often, and by what signal is then what
decides which entries stay in view. A record's review schedule, its tiers
and its signals of use are therefore not tuning, as a collector's are, but
the retention decision itself. When the signal is observed use, that
decision feeds its own evidence, which is [CLAIM-1368](CLAIM-1368.md)'s loop: the step
explains why the loop arises in a record and cannot arise in a collector,
where no allocation of attention changes what is kept.

**What a record can do about it.** It can recover part of the separation by
declaring roots, the work it has chosen to maintain, and fixing in advance
what counts as reaching them. Then a review policy changes only when an
unreached entry is looked at, and the decision to cool or drop it is taken
against the declared roots, by review. The separation is partial, because
the roots are themselves chosen and the conclusion remains a candidate,
not a verdict.

## Consequences

Each follows from the claim together with one or more readings, and each
is stated here, not filed apart.

- **Any rule the record can check keeps more than it must.** Even with
  declared roots, the least set that may be dropped is not computable and
  not unique (Weiser: "There does not exist an algorithm to find
  statement-minimal slices for arbitrary programs", p. 353). A checkable
  criterion is sound only by keeping more than the least.
- **A review that takes one tier at a time is not enough.** Reviewing one
  tier, with references from other tiers taken as roots, counts references
  at the tier's boundary and keeps a self-citing group of entries that
  spans tiers (Bacon §6.1; Lieberman and Hewitt; [ARG-333](../arguments.d/ARG-333.md)). A record
  needs passes over the whole of it.
- **Scheduling by age saves nothing for a record.** A collector's
  generational saving comes from never examining the dead; reviewing young
  entries means reading them all ([ARG-334](../arguments.d/ARG-334.md)). Age can still set a review
  schedule, but it does not lower the cost of review.
- **Prefer losing access to losing storage.** Since a record cannot settle
  that an entry will never be needed, the safe form of forgetting is the
  one Bjork and Bjork describe for memory: retrieval strength falls while
  storage is kept, and reinstated cues restore access ([THEORY-2665](../theory.d/THEORY-2665.md)).
  Cooling, not erasure, is the default.
- **The cognitive accounts are policies without a criterion, as a record
  is.** Anderson and Schooler grade availability by need and stop "when
  C > pG", which is optimal only because the demand is exogenous
  ([THEORY-2671](../theory.d/THEORY-2671.md), [ARG-330](../arguments.d/ARG-330.md)); Harman lets go of what one has no
  interest in, but never of a discovered inconsistency ([THEORY-2672](../theory.d/THEORY-2672.md)).
  They are the closer models for a record, and they carry the loop risk
  that the collectors do not.

## Scope and standing

The claim is interpretive: it reads the sources as sharing a structure and
argues that a record lacks one of its parts. It is not a result of any
one source. It was checked against the closing note on [QUESTION-552](../questions.d/QUESTION-552.md) and
against the bearings each strand filed; Chaitin's spilling
([THEORY-2675](../theory.d/THEORY-2675.md)) is a case of policy governing availability alone, and fits.
It bears on [QUESTION-552](../questions.d/QUESTION-552.md)'s first and fourth items, what to cool and how to
govern availability, and on [CLAIM-1395](CLAIM-1395.md) and [CLAIM-1361](CLAIM-1361.md) through the
consequences above.
