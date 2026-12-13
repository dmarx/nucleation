---
number: 186
status: Proposed
formerly:
- TERM-tmp96b3g
title: 'availability'
statement: >-
  availability (of an entry): how readily an entry the record keeps enters
  its ongoing work, fixed by which retrieval and review operations meet it
  by default, independently of its standing; graded hot (met by default
  search, routine views, review and the context an agent is given), warm
  (met as a compact representation, the full entry fetched when relevant,
  its reactivation conditions watched), cold (left out of ordinary
  retrieval, reached by code, by explicit archive search or by a trigger)
  and purged (full content no longer kept within the record, a minimal
  identity or disposal record left), with dependency tracking kept at
  every tier above purged
version: 1
tags:
- information-retrieval
- databases
- design-rationale
date: '2026-11-26'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  A27 §§3 and 11 of the exchange "Alignment consequences brainstorm"
  (ChatGPT, 2026-11-26), after the owner's U15 ([CLAIM-1440](../claims.d/CLAIM-1440.md)). The job
  of the definition is to let the record say that an entry is in force and
  out of the way, or retired and in the way on purpose ([CLAIM-1365](../claims.d/CLAIM-1365.md)).
  The tiers are logical, not storage: "most of Nucleation's immediate
  memory problem is probably not the cost of storage. It is the cost of
  attention", which A calls "a hypothesis worth measuring rather than
  assuming". A29 §6 adds admission apart from eviction (TinyLFU,
  [LIT-3271](../literature.d/LIT-3271.md)) and a ghost representation for cold entries (ARC,
  [LIT-3310](../literature.d/LIT-3310.md)). The wording is A's (ChatGPT, in the exchange of
  2026-11-26); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmp2msrw — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1365 CLAIM-1395 CLAIM-1068 CLAIM-1403 — Proposed or Deferred; filed from the same exchange on 2026-11-26, and a held claim cited -->

# TERM-186: availability

## Definition

How readily an entry the record keeps enters its ongoing work. A27 §3
defines the tiers by organizational state, not by where the bytes are:

- **Hot, working knowledge.** "Participates in default retrieval, routine
  synthesis, ongoing review and ordinary agent context construction."
- **Warm, maintained nuclei.** "Compact representations remain
  discoverable. Full material is retrieved when relevant. Important
  reactivation conditions remain monitored."
- **Cold, historical archive.** "Excluded from ordinary retrieval.
  Recoverable by identity, historical investigation, explicit archive
  search or designated triggers."
- **Purged, intentionally unavailable.** "Full content is no longer
  retained within the defined storage boundary." It "Requires stronger
  justification because reconstruction may be impossible."

All but purged "could remain within the same Git repository".

## The retrieval contract

A27 §11: "The tier needs operational semantics."

| Operation | Hot | Warm | Cold |
|---|---|---|---|
| Default semantic search | Full | Capsule | Excluded |
| Ordinary generated views | Included | Selectively included | Separate archive view |
| Direct identifier lookup | Full | Resolvable | Resolvable |
| Dependency tracking | Yes | Yes | Relevant metadata retained |
| Historical inquiry | Yes | Yes | Yes |
| Routine substantive review | Regular | Triggered or periodic | Triggered |
| Automatic agent context | Eligible | On demand | Explicit recovery |

The row that makes it a tier and not a hiding place is dependency
tracking; [CLAIM-1395](../claims.d/CLAIM-1395.md) is the claim that it must hold.

## Moving between tiers

- **Admission is not working-set admission.** A29 §6, after TinyLFU
  ([LIT-3271](../literature.d/LIT-3271.md)): "admission to the record need not imply admission to the
  working set." The record has many rules for the first and none for the
  second.
- **Ghosts.** A29 §6, after ARC's ghost lists ([LIT-3310](../literature.d/LIT-3310.md)): a cooled entry
  keeps a small representation (code, title, standing, keywords, a pointer
  to the full version) searched by a second, cheap pass, so an inquiry that
  meets cooled material is offered its reactivation. A adds that a ghost
  list alone "is insufficient": the record also needs identity and
  dependency information. [CLAIM-1068](../claims.d/CLAIM-1068.md) is why the keywords matter: in the
  record's exchanges a code was found by what its content said, so an entry
  reachable only by code is not found when needed.
- **Reactivation.** A27 §12's triggers: "a new objection to a consolidated
  conclusion, a change to a formerly relevant assumption, repeated
  attempts to derive something already known, or the emergence of a new
  inquiry that intersects archived material." "Cooling should not require
  the organization to predict all future relevance accurately."
- **Grace periods, pins and tombstones.** A29 §12, after git's own
  collection and database tombstones: a cooled entry can be cooled
  provisionally, pinned against collection, or reduced to a record that a
  disposition happened, and restored without a new identity.

## What it does not fix

Who sets an entry's tier, and on what evidence: [CLAIM-1403](../claims.d/CLAIM-1403.md) prices a
tier, and [QUESTION-552](../questions.d/QUESTION-552.md) asks the rest. Nor does it say that agents will
honour it. A27 §13: "An AI agent searching the entire repository
indiscriminately would bypass the policy"; luria "would need to provide
suitable retrieval surfaces, not merely conventions about how agents ought
to search." MemGPT ([LIT-3269](../literature.d/LIT-3269.md), unread) is prior work on tiers an agent
manages for itself.

## Note of 2026-12-13: Bacon, Cheng and Rajan (2004), read

A qualification, by analogy. In Bacon, Cheng and Rajan ([LIT-tmp94ci9](../literature.d/LIT-tmp94ci9.md),
[NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md)) tiers are partitions, and "any algorithm that collects some
subset of objects independently is fundamentally making use of reference
counting" (§6.1). Reviewing one tier alone therefore counts references at
its boundary, at a cost on every change ([CLAIM-1395](../claims.d/CLAIM-1395.md)), and a cluster of
obsolete entries that spans two tiers is never found by single-tier review:
the older-first collector is incomplete because "cyclic garbage can
permanently span multiple macro-nodes" (§6.4). A tiered record needs either
a periodic review of the whole, or a rule that moves an entry referenced
from another tier into that tier, as the train algorithm does (§6.3.2).

## Note of 2026-12-13: Chaitin (1982), read

Parallel ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md)); no relation. Two tiers, register
and storage, and a third option this term's grades lack: a value that
"can be redone instead of spilling and reloading" (§5, p. 100),
regenerated rather than retrieved, priced as cheaper than storing.

## Note of 2026-12-13: Bjork and Bjork (1992), read

Qualifies the term ([LIT-tmpi6yze](../literature.d/LIT-tmpi6yze.md), [NOTE-tmpx4xos](../notes.d/NOTE-tmpx4xos.md), [THEORY-tmp2msrw](../theory.d/THEORY-tmp2msrw.md)); no
relation, being an analogy from human memory. It supports the cold tier as
in storage and out of retrieval, and reactivation by trigger: reinstated
cues restore access (p. 50). It qualifies the tiers in three respects.
(1) Availability is relative: retrieval capacity is limited overall and
within the set a cue designates, so "as the retrieval strengths of certain
items are increased, other items become less recallable" (p. 43), and one
entry's tier cannot be set alone. (2) It is per cue, not per entry: an
item inaccessible to one cue is reached by another. (3) The purged tier
gives up what the chapter argues should be kept: items that lose retrieval
strength but not storage strength "are relearnable at an accelerated rate
should they become pertinent again" (p. 49). The note is the assistant's
(Claude, in this session).

## Note of 2026-12-13: Anderson and Schooler (1991), read

A parallel ([LIT-tmpxnb1l](../literature.d/LIT-tmpxnb1l.md), [NOTE-tmplypih](../notes.d/NOTE-tmplypih.md)); no relation. Availability graded
continuously by estimated need, with one threshold set by the ratio of the
cost of considering an item to the gain of retrieving it (p. 400), and
resources allocated "according to their need probability" (p. 400): closer
to a ranking than to discrete tiers. The note is the assistant's (Claude,
in this session).

## Note of 2026-12-13: Lieberman and Hewitt (1981) and Hayes (1997), read

Parallels. Lieberman and Hewitt ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md), §10, p. 20) describe
"storage hierarchies which make older data progressively harder to access,
but never impossible", a source statement of availability without erasure.
Hayes ([NOTE-tmpech7c](../notes.d/NOTE-tmpech7c.md), p. 180) tombstones the pointers to what a collector
releases, as this term's tombstones do. The note is the assistant's
(Claude, in this session).
