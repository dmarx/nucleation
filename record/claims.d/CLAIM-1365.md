---
number: 1365
status: Proposed
formerly:
- CLAIM-tmp5zt7f
title: 'Standing, availability and fidelity are separate'
statement: >-
  An entry's standing (whether the record endorses it), its availability
  (how readily it enters ongoing work) and its fidelity (at what level of
  detail it is kept) are separate properties that call for separate
  governance: retiring is an epistemic operation, cooling an allocation of
  attention and condensing a change of representation, and an entry's
  right value on one does not follow from its value on another
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that in the record's own use the right availability and
  fidelity of an entry are fixed by its status and kind, so that no entry
  in force should be harder to reach than another of its kind and no
  retired entry should be easier to reach than one in force; for instance,
  that recurring rejected arguments are no more often needed than other
  Rejected entries, and Active entries carried by a synthesis no less
  often than others.
tags:
- design-rationale
- information-retrieval
- databases
date: '2026-11-26'
line:
- records-of-inquiry
- record-as-apparatus
bears_on:
- QUESTION-552
uses:
- TERM-186
- TERM-182
summary: >-
  A27 §§1–2 of the exchange "Alignment consequences brainstorm" (ChatGPT,
  2026-11-26), answering the owner's U15 ([CLAIM-1440](CLAIM-1440.md)): "Luria
  currently distinguishes identity from standing. What you are proposing is
  a third independent dimension: availability", and then a fourth,
  fidelity. "Retirement is an epistemic operation. Cooling is a
  resource-allocation operation. Condensation is a representational
  operation." A29 §3 adds generation, how long an entry has survived, as
  one more dimension apart from temperature. A offered the thesis as a
  design principle for luria ("Memory must have a lifecycle independent of
  truth"); no principle is filed. The wording is A's (ChatGPT, in the
  exchange of 2026-11-26); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmpmbuf0 THEORY-tmprh1iu — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- inactive-ok-file: TERM-186 CLAIM-1361 CLAIM-1403 CLAIM-1208 — Proposed; filed from the same exchange on 2026-11-26 -->

# CLAIM-1365: Standing, availability and fidelity are separate

## The claim

A27 §2:

| Property | Question |
|---|---|
| Standing | Is this knowledge currently endorsed? |
| Availability | How readily should it enter ongoing inquiry? |
| Fidelity | At what level of detail should it be retained? |

"These should not be collapsed into a single lifecycle." A's table of how
kinds of entry would be treated is the argument:

| Entry | Standing | Availability | Fidelity |
|---|---|---|---|
| Foundational theory | Active | Hot | Full |
| Established lemma incorporated into a synthesis | Active | Warm | Condensed |
| Promising unexplored hypothesis | Proposed | Hot | Full |
| Dormant research direction | Proposed | Warm | Full |
| Frequently recurring rejected argument | Rejected | Hot | Condensed |
| Obsolete technical decision | Superseded | Cold | Full |
| Redundant formulation | Active or Superseded | Cold | Minimal stub |

The separating rows are the recurring rejected argument and the absorbed
lemma: "A rejected argument can be more operationally important than an
accepted one." A27 §9 gives the first a form, a "negative knowledge
capsule" kept hot while the full reasoning goes cold: the argument, its
failure condition, and when to reactivate it. "Knowing what not to repeat
is a capability."

A29 §3 adds a fourth dimension, generation, and keeps it apart from
availability: "A mature result can be cold because it is rarely needed; a
brand-new result can be hot because it is driving current work."
[CLAIM-1361](CLAIM-1361.md) is A's hypothesis about generations.

## What it rests on in the record

Standing is the record's status field; the other two are not represented.
The owner's U15 ([CLAIM-1440](CLAIM-1440.md)) is the case for availability. Fidelity has
a held basis: [CLAIM-300](CLAIM-300.md)'s sufficiency relative to a family of decisions,
and [CLAIM-1208](CLAIM-1208.md)'s proof relevance, under which a finding's construction
must be kept only where a later step uses it.

## What it does not say

- How to set either new property. [TERM-186](../terms.d/TERM-186.md) gives the tiers and
  [CLAIM-1403](CLAIM-1403.md) a cost model; neither is part of this claim.
- That the three must be stored as three fields. A27 §11: "Adding a `tier`
  field would not, by itself, accomplish much"; what matters is the
  operational meaning each value has for search, views, review and agents.


## Note of 2026-12-13: Harman (1986), read

Harman, Change in View ([LIT-tmprudn6](../literature.d/LIT-tmprudn6.md)), read in [NOTE-tmpkk6ug](../notes.d/NOTE-tmpkk6ug.md)
([THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md)). A parallel that supports part of the claim, for one mind.
Harman keeps forgetting apart from revision: "not to count forgetting (that
is, giving up something in which one is no longer interested) as inference
that is subject to the principle of minimizing change in view" (p. 61). And
losing a belief's reasons, a loss of fidelity, leaves its standing alone:
under positive undermining a belief goes only when one "positively believes
one's reasons for believing P are no good" (p. 39). His treatment of failed
routes is A27 §9's negative knowledge capsule: "It is enough to note general
characteristics of unsuccessful routes" (p. 56). Momentary acceptance in the
course of an argument, against long-term acceptance (p. 61), is a two-level
availability. He does not separate availability from fidelity. An analogy; no
edge. The note is the assistant's (Claude, in this session).

## Note of 2026-12-13: Kildall (1973), read

Parallel ([LIT-tmpr8yno](../literature.d/LIT-tmpr8yno.md), [NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md)); no relation. A displaced
register's value stays live and correct in memory: availability changed,
standing not.

## Note of 2026-12-13: Weiser (1984), read

Parallel ([LIT-tmpq1jm6](../literature.d/LIT-tmpq1jm6.md), [NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md)); no relation. A slice is a view
for one purpose; the original program keeps its standing.

## Note of 2026-12-13: Chaitin (1982), read

Supports ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md), [THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md),
an analogy, so no edge (the owner's ruling of 2026-12-14)). A spilled computation is "kept in storage rather than in a
register" (§2, p. 99), and "Spilling a computation is not the same as
eliminating its node from the graph" (§5, p. 100): availability governed
apart from standing, by a rule of its own.

## Note of 2026-12-13: Bjork and Bjork (1992), read

A parallel for separating availability from what is kept ([LIT-tmpi6yze](../literature.d/LIT-tmpi6yze.md),
[NOTE-tmpx4xos](../notes.d/NOTE-tmpx4xos.md)); no relation, being an analogy from human memory. Storage
strength, which "once accumulated is never lost" (p. 42), and retrieval
strength, which alone fixes recall and is lost to the use of competitors
(pp. 42-44), are separate variables with separate dynamics, and the
chapter argues that keeping them apart is adaptive (p. 49). Storage
strength is how well learned an item is, not at what level of detail it is
kept, so the chapter says nothing of fidelity as representation, and
nothing of standing. The note is the assistant's (Claude, in this session).

## Note of 2026-12-13: Anderson and Schooler (1991), read

A parallel on availability alone ([LIT-tmpxnb1l](../literature.d/LIT-tmpxnb1l.md), [NOTE-tmplypih](../notes.d/NOTE-tmplypih.md)); no
relation. Availability is graded by estimated need, independent of any
truth-value; nothing on standing or fidelity. The note is the assistant's
(Claude, in this session).
