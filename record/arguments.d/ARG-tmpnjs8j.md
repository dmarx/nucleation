---
status: Rejected
title: 'Generational collectors'' remembered sets, by analogy, show that a record can keep dependencies on cold entries visible by a cross-tier index instead of a rescan'
statement: >-
  Generational collectors keep a remembered set of pointers across
  generations, maintained by a write barrier, so that a young generation can
  be collected without scanning the old; by analogy a record can keep the
  dependencies of hot entries on cold ones visible, without rescanning what
  is cold, by an index of cross-tier references updated on every change, at
  small cost. It does not follow: collectors remember only old-to-young
  pointers, the rare direction, and for a different purpose, while the
  record's case is a new hot entry citing a cold one, the common direction
version: 1
form: analogy
grounds:
- THEORY-tmpdwqgx
- THEORY-tmp0lsym
concludes:
- CLAIM-1395
tags:
- software-engineering
- databases
date: '2026-12-13'
line:
- record-as-apparatus
- records-of-inquiry
summary: >-
  The support A29 §4 drew for [CLAIM-1395](../claims.d/CLAIM-1395.md)'s mechanism from generational
  garbage collection ("A small addition to the relation index might yield
  substantial savings in maintenance work"), checked against Bacon, Cheng
  and Rajan ([NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md)) and Wilson ([NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md)) and rejected: the
  barrier carries over, the economics and the direction do not. The claim's
  own standing lives on [CLAIM-1395](../claims.d/CLAIM-1395.md), which may still hold on other grounds.
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: THEORY-tmp0lsym THEORY-tmpdwqgx — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1395 — Proposed; the claim this argument concludes -->

# ARG-tmpnjs8j: Generational collectors' remembered sets, by analogy, show that a record can keep dependencies on cold entries visible by a cross-tier index instead of a rescan

## The inference

[CLAIM-1395](../claims.d/CLAIM-1395.md) takes its mechanism from A29 §4: "Suppose a cold claim is cited
as a premise in a new hot claim. Luria need not scan the entire cold archive
during every maintenance pass. It can maintain an index of cross-tier
dependencies", with a barrier run on every new relation, change of sense,
change of tier, consolidation or change of root; "A small addition to the
relation index might yield substantial savings in maintenance work."

## Critical questions

- **In what respect are they alike?** Both keep a record of references
  that cross a boundary, maintained by a check on every change, so that
  one side can be processed without scanning the other. Bacon, Cheng and
  Rajan confirm the barrier is a reference count at the boundary: "The
  remembered set is in fact a set representation of non-zero reference
  counts" (§4.3.1). That much transfers.
- **Is that the respect the conclusion needs?** No. The conclusion needs
  the index to be cheap and to serve [CLAIM-1395](../claims.d/CLAIM-1395.md)'s purpose, and on both the
  cases differ.
- **What relevant difference is there?** (1) Direction. Collectors record
  "all references from old to new memory" and not the reverse, because
  "there are typically many more pointers from new to old than from old to
  new. This is a consequence of the way references are typically
  created—by creating a new object that refers to other objects which
  already exist" (Wilson §4.2, p. 29). "Since we do not keep track of
  pointers from the nursery into the mature space, the mature space can
  not be collected independently" (Bacon et al. §4.3.1). A new hot claim
  citing a cold one is new-to-old, the direction collectors leave
  unrecorded because it is numerous; in a record, where new entries cite
  old ones as a matter of course, it is the bulk of the relations. (2)
  Purpose. The remembered set lets the young side be collected alone. [CLAIM-1395](../claims.d/CLAIM-1395.md)
  wants the reverse: a change to a cold entry's grounds to raise review on
  its hot dependants. That is a dependency index in the common direction,
  not a remembered set.
- **What transfers, and what does not?** The barrier transfers: every new
  relation, change of tier or consolidation must update whatever index
  there is. The claim that the index is "a small addition" and the
  collectors' savings do not; nor does the claim's alternative, that the
  index is cheaper than a rescan, which its own `defeated_if` leaves to be
  shown. Whether the record already has the needed index in the converse
  relations luria derives from each `rests_on` and `grounds` is a separate
  question this argument does not settle.
