---
status: Proposed
title: 'A collector fixes what may go by a test and leaves only the timing to policy; a record has no such test, so its timing policy decides what goes'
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
- THEORY-tmp89gzb
- THEORY-tmp2muzl
- THEORY-tmpex58u
- THEORY-tmp0lsym
- THEORY-tmpdwqgx
- THEORY-tmps0cc6
- THEORY-tmpvprs2
summary: >-
  Drawn across the forgetting lead's readings (read-and-file step 12),
  offered to the owner on 2026-12-13 as "the test-versus-timing theory" and
  filed at the owner's request: "file the test-versus-timing theory as a
  proposed claim". It is the lead's answer to what the four strands suggest
  together, in the closing note on [QUESTION-552](../questions.d/QUESTION-552.md). The wording is the
  assistant's (Claude, in this session).
---
<!-- inactive-ok-file: CLAIM-1412 THEORY-tmp0lsym THEORY-tmp2muzl THEORY-tmp89gzb THEORY-tmpdwqgx THEORY-tmpex58u THEORY-tmps0cc6 THEORY-tmpvprs2 CLAIM-1361 CLAIM-1368 CLAIM-1395 ARG-tmpy5jte ARG-tmpr4cl2 ARG-tmptwqrc ARG-tmp0n928 THEORY-tmpf2eat THEORY-tmp2msrw THEORY-tmprh1iu THEORY-tmpmbuf0 — Proposed; the forgetting lead's readings and arguments, and the claims they bear on, cited with their standing -->

# CLAIM-tmp1emmw: A collector fixes what may go by a test and leaves only the timing to policy; a record has no such test, so its timing policy decides what goes

## The argument

**In the sources, the criterion and the policy come apart.** Each collector
read for the forgetting lead fixes what may be reclaimed by reachability
from roots, and varies only when and at what cost it finds it. Lieberman
and Hewitt say of their lifetime choices that they "will have no effect
upon the semantics of the program, it will only affect the efficiency of
garbage collection" ([THEORY-tmp89gzb](../theory.d/THEORY-tmp89gzb.md), §10, p. 19). Ungar's tenuring decides
how often an object is examined, and its failure, premature tenuring,
delays reclamation without changing what is garbage ([THEORY-tmp2muzl](../theory.d/THEORY-tmp2muzl.md)).
Hayes's ephemerons change the criterion itself, and say exactly when: an
association may lapse because "there is no way to ask the table for the
keys" ([THEORY-tmpex58u](../theory.d/THEORY-tmpex58u.md), p. 179). Bacon, Cheng and Rajan show that counting
and tracing are two solutions of one equation, so the choice between them
is a choice of criterion, not of schedule ([THEORY-tmpdwqgx](../theory.d/THEORY-tmpdwqgx.md)). The compiler
analyses have the same shape: liveness and neededness are criteria fixed by
the program and a declared set of effects, and the order in which the
analysis runs does not change its result ([THEORY-tmpvprs2](../theory.d/THEORY-tmpvprs2.md)), while Weiser
fixes what may be dropped by a declared slicing criterion
([THEORY-tmps0cc6](../theory.d/THEORY-tmps0cc6.md)).

**The criterion's guarantee rests on a premise a record lacks.** An
unreachable object is garbage "because there is no legal sequence of
program actions that would allow the program to reach that object"
(Wilson, [THEORY-tmp0lsym](../theory.d/THEORY-tmp0lsym.md), §1.2, p. 3). In a record any later filing may cite
any entry, so no structural fact settles that an entry will never be needed
again. [CLAIM-1412](CLAIM-1412.md), on which this claim rests, draws the conservative half
of the conclusion: reachability from declared roots yields candidates for
review, not disposals ([ARG-tmpy5jte](../arguments.d/ARG-tmpy5jte.md)).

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
  spans tiers (Bacon §6.1; Lieberman and Hewitt; [ARG-tmpr4cl2](../arguments.d/ARG-tmpr4cl2.md)). A record
  needs passes over the whole of it.
- **Scheduling by age saves nothing for a record.** A collector's
  generational saving comes from never examining the dead; reviewing young
  entries means reading them all ([ARG-tmptwqrc](../arguments.d/ARG-tmptwqrc.md)). Age can still set a review
  schedule, but it does not lower the cost of review.
- **Prefer losing access to losing storage.** Since a record cannot settle
  that an entry will never be needed, the safe form of forgetting is the
  one Bjork and Bjork describe for memory: retrieval strength falls while
  storage is kept, and reinstated cues restore access ([THEORY-tmp2msrw](../theory.d/THEORY-tmp2msrw.md)).
  Cooling, not erasure, is the default.
- **The cognitive accounts are policies without a criterion, as a record
  is.** Anderson and Schooler grade availability by need and stop "when
  C > pG", which is optimal only because the demand is exogenous
  ([THEORY-tmpf2eat](../theory.d/THEORY-tmpf2eat.md), [ARG-tmp0n928](../arguments.d/ARG-tmp0n928.md)); Harman lets go of what one has no
  interest in, but never of a discovered inconsistency ([THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md)).
  They are the closer models for a record, and they carry the loop risk
  that the collectors do not.

## Scope and standing

The claim is interpretive: it reads the sources as sharing a structure and
argues that a record lacks one of its parts. It is not a result of any
one source. It was checked against the closing note on [QUESTION-552](../questions.d/QUESTION-552.md) and
against the bearings each strand filed; Chaitin's spilling
([THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md)) is a case of policy governing availability alone, and fits.
It bears on [QUESTION-552](../questions.d/QUESTION-552.md)'s first and fourth items, what to cool and how to
govern availability, and on [CLAIM-1395](CLAIM-1395.md) and [CLAIM-1361](CLAIM-1361.md) through the
consequences above.
