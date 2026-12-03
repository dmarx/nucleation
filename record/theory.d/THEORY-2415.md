---
number: 2415
status: Proposed
formerly:
- THEORY-tmputr2q
promote_when: >-
  A reading of the work confirms that Orseau and Armstrong define safe
  interruptibility as interruptions not shaping the learned policy, and
  show Q-learning has it and Sarsa can be modified to have it. Whether the
  account is right is not asserted.
title: 'Some learners can be made indifferent to being interrupted'
statement: >-
  Orseau and Armstrong define a reinforcement-learning agent as safely
  interruptible when a human's repeated interruptions, which take over its
  actions, teach it neither to avoid nor to seek them, so that it still
  converges to the policy it would have learned without them, and show
  that off-policy learners such as Q-learning are already safely
  interruptible and that on-policy learners such as Sarsa can be made so
  by changing how interruptions enter their updates
version: 1
tags:
- learning-theory
- agency
date: '2026-12-02'
source:
- LIT-3362
summary: >-
  Orseau and Armstrong, Safely Interruptible Agents (2016). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-02 ("and yes, go ahead and write expected readings
  where they're still needed"). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a claim
  resting on it carries its Proposed standing, and is a reason to read the
  work sooner (the owner, 2026-12-02). The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3362 CLAIM-710 — not in force; the unread source and the entries the expected account is read against, cited as not settled -->

# THEORY-2415: Some learners can be made indifferent to being interrupted

Laurent Orseau and Stuart Armstrong (2016), Safely Interruptible Agents,
Proceedings of UAI 2016, [LIT-3362](../literature.d/LIT-3362.md).

## The account, as expected

Orseau and Armstrong define a reinforcement-learning agent as safely
interruptible when a human's repeated interruptions, which take over its
actions, teach it neither to avoid nor to seek them, so that it still
converges to the policy it would have learned without them, and show that
off-policy learners such as Q-learning are already safely interruptible and
that on-policy learners such as Sarsa can be made so by changing how
interruptions enter their updates.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is a model-side property of the kind [CLAIM-1641](../claims.d/CLAIM-1641.md) says does not make an
organization correctable (Chapter 16 step 2): an agent indifferent to
interruption leaves open whether anyone recognizes the need to interrupt, is
authorized to, and can restore what was lost, the achievements [CLAIM-523](../claims.d/CLAIM-523.md)
lists. [CLAIM-710](../claims.d/CLAIM-710.md) is its organizational counterpart: interruptibility can be
lost from the process while the agent's indifference is intact.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The result concerns the learning dynamics of
tabular-style agents under stated conditions on the interruption policy; it
says nothing of agents that model their overseers, which is the case the
corrigibility literature ([THEORY-2409](THEORY-2409.md)) treats.
