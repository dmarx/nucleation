---
number: 2617
status: Proposed
formerly:
- THEORY-tmpq73w6
promote_when: >-
  An independent reading of the paper (the journal version or the arXiv
  v4) confirms that Deshpande and Gopalkrishnan prove that every minimal
  critical siphon of a positive reaction network is drainable or
  self-replicable, that a network without drainable siphons is
  persistent under mass action for all rates, and that in a consistent
  network critical, drainable and self-replicable sets coincide. Whether
  the theorems are true is not what this asks.
warrant: demonstrated
defeated_if: >-
  An error in the proofs: a minimal critical siphon of a positive reaction
  network that is neither drainable nor self-replicable; a mass-action
  network without drainable siphons with a positive trajectory whose limit
  set meets the boundary; or a consistent network with a critical set that
  is not self-replicable. Not defeated by a persistent network with
  drainable siphons, which the paper says exist.
title: 'Every minimal critical siphon is drainable or autocatalytic, and a network with no drainable siphon persists'
short_label: "Siphons drain or grow"
statement: >-
  Deshpande and Gopalkrishnan prove that in a positive reaction network
  every minimal siphon not protected by a conservation law is either
  drainable, some reaction pathway lowering all its members, or
  self-replicable, some pathway raising them all, which is their
  autocatalysis; that a network with no drainable siphon is persistent
  under mass action for every choice of rates; and that in a consistent
  network a set is unprotected, drainable and self-replicable together or
  not at all, so that the threat to persistence is a competition between
  a siphon's draining and its self-replication that the structure does
  not decide
version: 1
tags:
- mathematics
- natural-sciences
- complex-systems
date: '2026-12-08'
source:
- LIT-3575
corrects:
- THEORY-2504
bears_on:
- QUESTION-580
summary: >-
  Deshpande and Gopalkrishnan (2014), [LIT-3575](../literature.d/LIT-3575.md), read in [NOTE-2468](../notes.d/NOTE-2468.md)
  from arXiv 1309.3957v4. It corrects the expected reading [THEORY-2504](THEORY-2504.md),
  which had the sets that can go extinct together autocatalytic in
  general and persistence following from the absence of autocatalytic
  siphons: the paper proves them drainable, and autocatalytic only in
  consistent networks, and persistence from the absence of drainable
  siphons. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2504, CLAIM-1969 — Proposed or new; the expected reading this one corrects, and the claim that applies it -->

# THEORY-2617: Every minimal critical siphon is drainable or autocatalytic, and a network with no drainable siphon persists

Deshpande and Gopalkrishnan (2014), [LIT-3575](../literature.d/LIT-3575.md); read in [NOTE-2468](../notes.d/NOTE-2468.md).

## The account

A siphon is critical when no positive conservation law is supported in it.
The authors prove (Theorem 5.3, p. 16) that a drainable or self-replicable
set is critical, and "If T is a minimal critical siphon then it is either
drainable or self-replicable"; in a consistent network the three notions
coincide. Then (Theorem 6.2, p. 18) "If G has no drainable siphons then G is
persistent", persistence meaning that for every choice of mass-action rates
no positive trajectory approaches the boundary. Draining and self-replication
can belong to the same siphon; whether such a siphon is emptied is "a
competition between extinction and autocatalytic growth" whose notion of
domination the authors "leave ... vague" (Remark 6.4, p. 20).

## Bearing on the record

For [CLAIM-516](../claims.d/CLAIM-516.md)'s model written as a reaction network ([CLAIM-1969](../claims.d/CLAIM-1969.md)): every
set is critical and drainable, so the paper's persistence theorem never
applies and no such network is persistent for all rates; a minimal siphon is
self-replicable exactly when it contains a production cycle. [CLAIM-516](../claims.d/CLAIM-516.md)'s
necessary cycle is self-replicability; its acyclic extinction is the
drainable, non-self-replicable case, for which the paper proves no
extinction; and its "not sufficient" is the paper's open competition,
which for [CLAIM-516](../claims.d/CLAIM-516.md)'s class is settled by a rate threshold ([CASE-189](../cases.d/CASE-189.md)).

## What it does not show

- An extinction theorem: the paper's results run from structure to
  persistence, never to extinction.
- Anything about catalysts as constraints, conserved at the time scale of
  the reaction they act on; its catalysis is enablement of a conversion.
- That self-replicable siphons are autocatalytic sets in Hordijk and
  Steel's sense; the authors call the notions cognate and prove nothing
  between them.
