---
number: 2507
status: Active
formerly:
- THEORY-tmpkkngj
promote_when: >-
  A reading of the work confirms that Angeli, De Leenheer and Sontag
  give a structural, rate-independent sufficient condition for
  persistence of reaction networks in terms of siphons containing the
  support of a conservation law. Whether the account is right is not
  asserted.
title: 'A reaction network whose every siphon contains a conserved set is persistent'
short_label: "Siphon persistence test"
statement: >-
  Angeli, De Leenheer and Sontag find that persistence of a chemical
  reaction network, no species tending to extinction from positive
  initial amounts, can be decided from its Petri net structure: a
  conservative network in which every siphon, a set of species that once
  absent cannot be produced again, contains the support of a
  conservation law is persistent, whatever its rate constants
version: 2
history:
- version: 2
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2536), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- mathematics
- natural-sciences
- complex-systems
date: '2026-12-05'
source:
- LIT-3567
summary: >-
  Angeli, De Leenheer and Sontag, A Petri net approach to persistence in
  chemical reaction networks (2007). The account the record expected to draw
  from the work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred."). It
  was first stated from the assistant's prior knowledge, before the work was
  read; the reading of 2026-12-08 ([NOTE-2536](../notes.d/NOTE-2536.md)) confirms it. The wording is
  the assistant's (Claude, in this session).
---

# THEORY-2507: A reaction network whose every siphon contains a conserved set is persistent

Angeli, De Leenheer and Sontag (2007), Mathematical Biosciences 210(2), 598-618, [LIT-3567](../literature.d/LIT-3567.md).

## The account, as expected

The paper reads a reaction network as a Petri net, with species as places
and reactions as transitions, and uses the Petri net notion of a siphon: a
set of species such that every reaction producing one of them consumes one
of them, so that once all are absent none can be made again. Extinction of
species, under monotone real-analytic kinetics, can only happen along such
a set (Prop. 5.4, which needs neither conservation nor bounded
trajectories). If every siphon contains the support of a positive conservation law,
a weighted sum of species that the reactions leave unchanged, then no siphon
can be emptied, and the network is persistent for all positive kinetics in a
broad class. The condition is checked on the network's graph, not by solving
its dynamics. This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2536](../notes.d/NOTE-2536.md).

## Bearing on the record

It is the first of the works [LEAD-399](../leads.d/LEAD-399.md) sets against [CLAIM-516](../claims.d/CLAIM-516.md). A siphon
is a set closed under its own production: the species in it are made only
from species in it. [CLAIM-516](../claims.d/CLAIM-516.md) says a capacity that persists under turnover
needs a production cycle among its ancestors; a siphon is a structural
object of the same kind on the other side, the sets whose loss is
irreversible. The correspondence is the lead's to check, not this reading's.

It also bears on the irreversible outage of [CLAIM-604](../claims.d/CLAIM-604.md): a structure whose
producing set is a siphon, once emptied, is not relit by restoring the
inputs, which is the reaction-network form of an outage after which
restoring the supply does not relight.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is.

The condition is sufficient, not necessary; and persistence in this sense is
about species amounts, not about constraints or capacities, so carrying it
over to [CLAIM-516](../claims.d/CLAIM-516.md)'s production graph is a translation the record would have
to justify.

## Note of 2026-12-08: Angeli, De Leenheer and Sontag, read
<!-- pattern-ok-block: retired-citations THEORY-2587, CLAIM-1969 — Proposed or new; the account filed from the reading, and the claim that applies it -->

Read in full from the arXiv preprint ([NOTE-2536](../notes.d/NOTE-2536.md)). The account is
confirmed in substance and its `promote_when` is met: Theorem 2 is a
structural sufficient condition, a conservative network whose every siphon
contains the support of a P-semiflow being persistent, for any kinetics in
the paper's class. The reading is independent of this entry, which was
filed from prior knowledge; promotion is the owner's call. Two precisions:
the kinetics are monotone real-analytic, not only mass action, and the
statement that extinction runs along a siphon (Prop. 5.4) needs neither
conservation nor bounded solutions. [THEORY-2587](THEORY-2587.md) holds that necessary
side. The translation this entry left to the record is made in
[CLAIM-1969](../claims.d/CLAIM-1969.md): siphons are the ancestor-closed sets, and the sufficient
condition never applies with turnover.
