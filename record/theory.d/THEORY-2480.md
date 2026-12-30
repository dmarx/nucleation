---
number: 2480
status: Proposed
formerly:
- THEORY-tmp2buan
promote_when: >-
  A reading of the work confirms that Hordijk and Steel state that a
  reflexively autocatalytic and food-generated (RAF) set can be defined
  and its maximal instance found in polynomial time. Whether the account
  is right is not asserted.
title: 'Collective autocatalysis is defined by RAF sets and detected in polynomial time'
short_label: "Autocatalytic RAF sets"
statement: >-
  Hordijk and Steel define a reflexively autocatalytic and
  food-generated (RAF) set, a set of reactions each catalysed by some
  molecule the set produces or the food supplies and all of whose
  reactants can be built from the food by the set's own reactions, and
  give a polynomial-time algorithm that finds the largest such set in a
  reaction system by repeatedly removing reactions that fail either
  condition
version: 1
tags:
- complex-systems
- network-science
- natural-sciences
date: '2026-12-05'
source:
- LIT-3552
bears_on:
- QUESTION-580
summary: >-
  Hordijk and Steel, Detecting autocatalytic, self-sustaining sets
  (2004). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

# THEORY-2480: Collective autocatalysis is defined by RAF sets and detected in polynomial time

Hordijk and Steel, Detecting autocatalytic, self-sustaining sets (2004).

## The account, as expected

Hordijk and Steel define a reflexively autocatalytic and food-generated
(RAF) set, a set of reactions each catalysed by some molecule the set
produces or the food supplies and all of whose reactants can be built from
the food by the set's own reactions, and give a polynomial-time algorithm
that finds the largest such set in a reaction system by repeatedly
removing reactions that fail either condition.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It gives [QUESTION-580](../questions.d/QUESTION-580.md) its precise notion of catalytic closure, the
RAF, against which organizational closure can be compared. [CLAIM-516](../claims.d/CLAIM-516.md)'s
summary says its production-cycle result is known in substance from
autocatalytic-set theory; the pruning that finds the maximal RAF is the
analogue of [CLAIM-516](../claims.d/CLAIM-516.md)'s removal of what cannot be produced, and
[LEAD-393](../leads.d/LEAD-393.md)'s comparison of the record's formal account with formal work
on closure starts here.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. That the paper states it, until read. A RAF is a
structural property of a reaction network; it says nothing of rates, so a
RAF need not persist dynamically, a limit the later RAF literature itself
raises.

## Note of 2026-12-08: Hordijk (2023), read in place of the work
<!-- pattern-ok-block: retired-citations THEORY-2612, CLAIM-1969, CLAIM-1972 — Proposed or new; the stand-in's account and the claims that use it -->

The work itself is Unfetched (its one located copy is behind a Cloudflare
challenge). Its author's 2023 restatement ([LIT-3862](../literature.d/LIT-3862.md), [NOTE-2520](../notes.d/NOTE-2520.md),
[THEORY-2612](THEORY-2612.md)) matches this account: the definition, food molecules
counting as catalysts, the pruning algorithm and the unique maxRAF. That is
confirmation at second hand; the `promote_when` asks for a reading of the
2004 work and is not met. The analogy in "Bearing on the record" holds
exactly once the production graph is translated: the maxRAF is the set of
capacities with a cycle among their ancestors ([CLAIM-1969](../claims.d/CLAIM-1969.md)). For
[QUESTION-580](../questions.d/QUESTION-580.md), a reaction catalysed by its own product is a RAF
([CLAIM-1972](../claims.d/CLAIM-1972.md)).
