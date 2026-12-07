---
status: Proposed
promote_when: >-
  A reading of the work confirms that Ellis and colleagues state that
  DreamCoder alternates neurally guided program search in its current
  library with an abstraction phase that refactors found programs into
  new library primitives and a dreaming phase that trains the search
  model, so that the growing library and trained search solve more
  tasks, and faster. Whether the account is right is not asserted.
title: 'A program learner that alternates solving tasks with compressing its solutions into a library grows a language in which later tasks are easier to solve'
statement: >-
  Ellis and colleagues propose DreamCoder, a wake-sleep program learner
  that alternates solving tasks by neurally guided search in its current
  library, refactoring the programs found into new reusable abstractions
  added to the library, and training its search network on replayed and
  imagined tasks, and find that the growing library and the trained
  search together let it solve more tasks, and faster, in domains from
  list processing and drawing to physical laws.
version: 1
tags:
- representation-learning
- compositionality
date: '2026-12-05'
source:
- LIT-tmpsvop1
corroborates:
- CLAIM-761
- CLAIM-tmp6qdxw
summary: >-
  Ellis and colleagues, DreamCoder (2020 preprint; 2023). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-04 ("file anticipated readings from here forward.
  register the LITs deferred."). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a
  claim resting on it carries its Proposed standing, and is a reason to
  read the work sooner (the owner, 2026-12-02). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: LIT-tmpsvop1 CLAIM-1639 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmpb1gi5: A program learner that alternates solving tasks with compressing its solutions into a library grows a language in which later tasks are easier to solve

Ellis, Wong, Nye, Sablé-Meyer, Cary, Morales, Hewitt, Solar-Lezama and Tenenbaum (2020 preprint; Philosophical Transactions of the Royal Society A, 2023).

## The account, as expected

Ellis and colleagues propose DreamCoder, a wake-sleep program learner
that alternates solving tasks by neurally guided search in its current
library, refactoring the programs found into new reusable abstractions
added to the library, and training its search network on replayed and
imagined tasks, and find that the growing library and the trained search
together let it solve more tasks, and faster, in domains from list
processing and drawing to physical laws.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

It corroborates [CLAIM-761](../claims.d/CLAIM-761.md), that a stabilized constraint can be stored
work: an abstraction added to the library replaces search that later
tasks would otherwise repeat, so tasks out of reach under the earlier
library come within the search budget. It corroborates [CLAIM-tmp6qdxw](../claims.d/CLAIM-tmp6qdxw.md)
for program learning: reorganizing the primitives the search works in
does part of the work more search or more training would otherwise do.
It is the architectural precedent the exchange (A3) gives for an
apparatus that develops its own organization ([CLAIM-tmpvx5yr](../claims.d/CLAIM-tmpvx5yr.md),
[CLAIM-tmpglh7a](../claims.d/CLAIM-tmpglh7a.md)) and for a library adequate now and inadequate for later
demands ([CLAIM-1639](../claims.d/CLAIM-1639.md)). Its retraining of the search network on each new
library bears on [CLAIM-tmpky5oa](../claims.d/CLAIM-tmpky5oa.md): a new primitive pays only once the
consumer has learned to use it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The domains are small and hand-chosen, the base
language is given, and the system is computationally expensive; a known
criticism is that its abstraction step scales poorly with the size of
the library and the corpus, which later work on library learning takes
up. It shows that library growth helps on its benchmarks, not that the
libraries grown are optimal for them.
