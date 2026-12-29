---
number: 2504
status: Proposed
formerly:
- THEORY-tmp8r9xk
promote_when: >-
  A reading of the work confirms that Deshpande and Gopalkrishnan define
  autocatalysis structurally and connect it to persistence, identifying
  the critical siphons through which species can go extinct with
  autocatalytic sets. Whether the account is right is not asserted.
title: 'In reaction networks, the species sets that can go extinct together are autocatalytic'
short_label: "Autocatalytic extinction"
statement: >-
  Deshpande and Gopalkrishnan propose a structural definition of
  autocatalysis for chemical reaction networks and find that it is the
  obstacle to persistence: the critical siphons through which species
  can go extinct together are autocatalytic sets in their sense, so
  that, for the classes of network they treat, a network with no such
  autocatalytic siphon is persistent
version: 1
tags:
- mathematics
- natural-sciences
- complex-systems
date: '2026-12-05'
source:
- LIT-3575
bears_on:
- QUESTION-580
summary: >-
  Deshpande and Gopalkrishnan, Autocatalysis in Reaction Networks
  (2014). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

# THEORY-2504: In reaction networks, the species sets that can go extinct together are autocatalytic

Deshpande and Gopalkrishnan (2014), Bulletin of Mathematical Biology 76(10), 2570-2595, [LIT-3575](../literature.d/LIT-3575.md).

## The account, as expected

The paper gives autocatalysis a definition stated on the network's
stoichiometry, a set of species whose reactions can increase all of them
together from themselves, and relates it to the siphons of persistence
theory. Extinction in a reaction network runs through critical siphons; the
authors show that such siphons are autocatalytic in their sense, either able
to drain together or able to replicate themselves, and draw the consequence
that autocatalysis is what stands in the way of persistence. Where no
critical siphon is autocatalytic in the relevant way, every species
persists. This is the account the record expects to find. It is not quoted
from the work, which is unread.

## Bearing on the record

With [LIT-3567](../literature.d/LIT-3567.md) it is what [LEAD-399](../leads.d/LEAD-399.md) sets against [CLAIM-516](../claims.d/CLAIM-516.md): here the
sets whose loss is irreversible are the self-producing ones, so the same
structure that lets a set sustain itself is the structure through which it
can be lost together, which is the reaction-network counterpart of
[CLAIM-516](../claims.d/CLAIM-516.md)'s claim that removing a feedback edge set extinguishes every
capacity.

It bears on [QUESTION-580](../questions.d/QUESTION-580.md) by giving autocatalysis a precise, checkable
definition, against which the question's catalytic closure can be stated.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is.

The exact classes of network for which the persistence result is proved, and
the exact split between draining and self-replicating siphons, are recalled
here only in outline and are to be taken from the paper. Their autocatalysis
is stoichiometric, of species producing species; catalysis in the sense of a
constraint acting without being consumed is not the same notion, and
[QUESTION-580](../questions.d/QUESTION-580.md) turns on that difference.

## Note of 2026-12-08: Deshpande and Gopalkrishnan, read
<!-- pattern-ok-block: retired-citations THEORY-2617, CLAIM-1969 — Proposed or new; the account that corrects this one, and the claim that applies it -->

Read from arXiv v4 ([NOTE-2468](../notes.d/NOTE-2468.md)). The account needs correcting, and
[THEORY-2617](THEORY-2617.md) `corrects` it. The paper proves that a minimal critical
siphon is drainable or self-replicable, and that a network with no drainable
siphon is persistent; the sets that can go extinct together are drainable
siphons, and autocatalytic (self-replicable) only in consistent networks,
weakly reversible ones among them. So the title holds for consistent
networks, and "no autocatalytic siphon" should read "no drainable siphon".
The bearing on [CLAIM-516](../claims.d/CLAIM-516.md) does not fit its acyclic case, whose extinction
sets are drained and not self-replicable ([CLAIM-1969](../claims.d/CLAIM-1969.md)). The
`promote_when` is not met as written.
