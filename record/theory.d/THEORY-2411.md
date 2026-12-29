---
number: 2411
status: Proposed
formerly:
- THEORY-tmpqdmg8
promote_when: >-
  A reading of the work confirms that Irving, Christiano and Amodei state
  that zero-sum debate between AI systems before a human judge can let a
  judge of limited capacity supervise questions beyond direct evaluation,
  since at optimal play honest argument is expected to win, and that by
  analogy with interactive proofs debate with optimal play lets a
  polynomial-time judge decide problems in PSPACE. Whether the account is
  right is not asserted.
title: 'Debate between two systems before a human judge can let a bounded judge supervise questions beyond it'
short_label: "Debate aids weak judges"
statement: >-
  Irving, Christiano and Amodei propose training AI systems by self-play in
  a zero-sum debate judged by a human, on the hypothesis that it is harder
  to lie convincingly than to refute a lie, so that at optimal play honest
  argument wins and a judge of limited capacity can judge questions it could
  not evaluate directly; by a complexity-theoretic analogy, debate with
  optimal play lets a polynomial-time judge decide any problem in PSPACE,
  and in an initial image experiment debate raised a weak judge's accuracy
version: 1
tags:
- game-theory
- epistemology
- learning-theory
date: '2026-12-02'
source:
- LIT-3382
bears_on:
- QUESTION-571
summary: >-
  Irving, Christiano and Amodei, AI safety via debate (2018). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-02 ("and yes, go ahead and write expected readings
  where they're still needed"). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is unverified
  until read, and the record may build on it meanwhile: a claim resting on
  it carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1393 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2411: Debate between two systems before a human judge can let a bounded judge supervise questions beyond it

Geoffrey Irving, Paul Christiano and Dario Amodei, "AI safety via debate",
arXiv 1805.00899, 2018, [LIT-3382](../literature.d/LIT-3382.md).

## The account, as expected

The authors want a training signal for behaviour too complex for a human to
judge directly. Two agents debate a question in turns, each making short
statements, and a human judges at the end which agent gave the true, useful
answer; the agents are trained by self-play to win. The hope rests on an
asymmetry: in a well-designed debate, an agent that lies can be caught by
its opponent pointing to the flaw, so honesty is the winning strategy at
optimal play, and the judge need only check the single point the debate ends
on. They support this by analogy with interactive proofs, where debate with
optimal play lets a polynomial-time judge decide exactly the problems in
PSPACE, and by an experiment in which agents reveal a few pixels of an image
to a classifier that sees only those pixels, whose accuracy debate raised
substantially. They state the open problems: whether human judges are good
enough, and whether honest play is in fact favoured.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

In the terms of [CLAIM-1393](../claims.d/CLAIM-1393.md) (a bounded evaluator reads cheap signals, and
what is optimized against them learns the signals), debate is a proposal to
make an evaluator short of capacity judge by a signal that is costly to
forge, a refutation an opponent is rewarded for finding, and so a
combination of its second and third remedies. [CLAIM-1393](../claims.d/CLAIM-1393.md)'s mechanism
predicts the opposite risk, that debaters learn what the judge finds
persuasive; the account's own open problem is that risk. The record has no
entry on which prevails, so this filing opens [QUESTION-571](../questions.d/QUESTION-571.md), which this
account bears on.

[THEORY-290](THEORY-290.md) (debate equilibria can fall short of truth) is a reading of a
different model of debate, whose most truth-conducive equilibrium falls
short through free-riding. The two can stand together, one an optimal-play
argument and the other a result about equilibria in a restricted model, so
`rivals` is not written; [THEORY-290](THEORY-290.md) is evidence on [QUESTION-571](../questions.d/QUESTION-571.md)'s side
that the drift is moved, not removed.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The complexity result is about idealized optimal play
and is an analogy for human judges, not evidence about them; the experiment
is a toy. Later work found that human judges can be misled in debates, which
the paper anticipates as its main uncertainty.
