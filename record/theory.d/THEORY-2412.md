---
number: 2412
status: Proposed
formerly:
- THEORY-tmpsdqx8
promote_when: >-
  A reading of the work confirms that Fickinger, Zhuang, Critch, Hadfield-
  Menell and Russell state that extending the assistance game to several
  principals makes the assistant's problem one of aggregating preferences
  that, by Gibbard's theorem, principals have incentives to misrepresent,
  and that mechanisms can be designed under which the assistant still serves
  the group approximately well. Whether the account is right is not
  asserted.
title: 'With several principals an assistance game becomes preference aggregation, which principals have reason to bend'
statement: >-
  Fickinger, Zhuang, Critch, Hadfield-Menell and Russell propose that when
  an assistant must infer and serve the preferences of several humans, the
  cooperative assistance game becomes a problem of social choice and
  mechanism design: by Gibbard's theorem no general aggregation rule is
  immune to strategic behaviour, so principals have reason to act so as to
  bend the assistant's inference toward themselves, and the paper proposes
  mechanisms, which it calls collegial, under which the assistant can still
  serve the group approximately well
version: 1
tags:
- game-theory
- society-and-governance
date: '2026-12-02'
source:
- LIT-3372
summary: >-
  Fickinger, Zhuang, Critch, Hadfield-Menell and Russell, Multi-Principal
  Assistance Games (2020). The account the record expects to draw from the
  work, attributed at the owner's direction of 2026-12-02 ("and yes, go
  ahead and write expected readings where they're still needed"). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner, 2026-12-02).
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: LIT-3372 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2412: With several principals an assistance game becomes preference aggregation, which principals have reason to bend

Arnaud Fickinger, Simon Zhuang, Andrew Critch, Dylan Hadfield-Menell and
Stuart Russell, "Multi-Principal Assistance Games: Definition and Collegial
Mechanisms", arXiv 2012.14536, 2020, [LIT-3372](../literature.d/LIT-3372.md).

## The account, as expected

The authors extend the assistance game, in which a robot acts on behalf of a
human whose reward it does not know and infers it from the human's
behaviour, to several humans with different rewards. The robot must then
aggregate, and its inference becomes something principals can play: a
principal who knows how the robot reads behaviour can act so as to move the
outcome toward its own reward. Invoking Gibbard's theorem, they argue that
this incentive cannot be removed in general, so the multi-principal
assistance game is a problem of social choice and mechanism design and not
only of inference. They propose mechanisms that combine the robot's learning
from the principals' own actions with a social-choice step, and show that
under them the robot can serve the group approximately efficiently.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is part of the discourse the outline's Chapter 1 step 6 surveys (LEAD-
tmpoobn7). It meets the manuscript's thesis [CLAIM-1664](../claims.d/CLAIM-1664.md) at one point:
once there are several principals the assistance problem inherits the
social-choice problem, which predates AI. That is a reading of the account,
not something the account claims, so no `corroborates` is written.

It does not touch [CLAIM-1626](../claims.d/CLAIM-1626.md)'s narrow point (published CIRL fixes the
reward parameter): on the account each principal's reward is still a fixed
parameter to infer. Nor does it say who the principals are, which
[QUESTION-456](../questions.d/QUESTION-456.md) asks; it takes the set as given.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The details of the collegial mechanisms, and the exact
efficiency guarantee, are less sure to the assistant than the thesis that
several principals make the game one of strategic aggregation.
