---
number: 2554
status: Proposed
formerly:
- THEORY-tmpjeioz
promote_when: >-
  A reading of the work confirms that Miller, Tulloh and Shapiro argue that
  security follows from good modular design under an object-capability
  discipline, in which each component holds only the authority its task
  needs (least authority), bounding the damage it can do, against ambient
  authority. Whether the account is right is not asserted.
title: 'Least authority is good modular design, so security is not a separable concern'
short_label: "Least authority"
statement: >-
  Miller, Tulloh and Shapiro argue that security is not a separable concern
  but follows from the same modularity and abstraction that make programs
  correct: in an object-capability discipline, where a reference both
  designates an object and conveys the authority to use it, each component
  can be given only the authority its task needs, the Principle of Least
  Authority, so the damage a buggy or malicious component can do is bounded
  by the authority it holds rather than by its intent, whereas ambient
  authority, available by default to everything a process runs, makes that
  bound impossible
version: 1
tags:
- software-engineering
- design-rationale
date: '2026-12-05'
source:
- LIT-3627
corroborates:
- CLAIM-1400
summary: >-
  Miller, Tulloh and Shapiro, The Structure of Authority (2005). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-05 ("file the expected readings for the Krier works",
  after the standing direction of 2026-12-04, "file anticipated readings
  from here forward"). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it carries
  its Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1620, CLAIM-1643 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2554: Least authority is good modular design, so security is not a separable concern

Mark S. Miller, Bill Tulloh and Jonathan S. Shapiro (2005), The Structure of Authority: Why Security Is Not a Separable Concern, in P. Van Roy (ed.), Multiparadigm Programming in Mozart/Oz, LNCS 3389, Springer ([LIT-3627](../literature.d/LIT-3627.md)).

## The account, as expected

Miller, Tulloh and Shapiro argue that security is not a separable concern
but follows from the same modularity and abstraction that make programs
correct: in an object-capability discipline, where a reference both
designates an object and conveys the authority to use it, each component can
be given only the authority its task needs, the Principle of Least
Authority, so the damage a buggy or malicious component can do is bounded by
the authority it holds rather than by its intent, whereas ambient authority,
available by default to everything a process runs, makes that bound
impossible.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1400](../claims.d/CLAIM-1400.md) (effective reach, not the objective, sets what an
optimizer can harm): on the expected account what a component can damage is
bounded by the authority it holds, not by its intent or its code's
correctness, and least authority is the means of setting that bound. That is
the claim's thesis in software, reached independently, with authority
bearing on harm through the reach it gives, as the claim's version 2 has it.

Krier's [THEORY-2548](THEORY-2548.md) takes least authority from it as the code-level form
of restricting an agent's action space. It is a neighbour of [CLAIM-1620](../claims.d/CLAIM-1620.md)
(incomplete specification is no argument for unrestricted discretion) and
[CLAIM-1643](../claims.d/CLAIM-1643.md) (competence and jurisdiction extend separately), which bound
authority apart from capability in institutions; no edge is written, since
the account argues from program structure, not from either claim's premises.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account.

That least authority carries over to agents built on learned models, whose
tasks are open and whose needed authority is hard to state in advance; that
is Krier's application, not the paper's. The object-capability discipline is
a design principle whose adoption has been limited outside particular
languages and systems.
