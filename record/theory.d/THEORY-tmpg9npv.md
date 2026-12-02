---
status: Proposed
promote_when: >-
  A reading of the work confirms that Hadfield-Menell et al. define CIRL
  as a cooperative game over a human reward parameter fixed at the start
  and unknown to the robot, with optimal policies that teach and learn
  actively and reduce to a POMDP. Whether the account is right is not
  asserted.
title: 'Assistance is a cooperative game in which the robot learns a fixed human reward'
statement: >-
  Hadfield-Menell, Dragan, Abbeel and Russell propose cooperative inverse
  reinforcement learning, a two-player game of partial information in
  which a human and a robot are both rewarded by the human's reward
  function, whose parameter is drawn at the start and known to the human
  and not to the robot, and show that optimal joint policies involve
  active teaching by the human and active learning by the robot, that
  computing them reduces to solving a single-agent POMDP, and that a human
  demonstrating as if alone, as inverse reinforcement learning assumes,
  can be suboptimal in the game
version: 1
tags:
- game-theory
- agency
- learning-theory
date: '2026-12-02'
source:
- LIT-tmp8pmfu
summary: >-
  Hadfield-Menell, Dragan, Abbeel and Russell, Cooperative Inverse
  Reinforcement Learning (2016). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-02 ("and
  yes, go ahead and write expected readings where they're still needed").
  It is stated from the assistant's prior knowledge of the work. The work
  is unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmp8pmfu — not in force; the unread source and the entries the expected account is read against, cited as not settled -->

# THEORY-tmpg9npv: Assistance is a cooperative game in which the robot learns a fixed human reward

Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel and Stuart Russell (2016),
Cooperative Inverse Reinforcement Learning, NeurIPS 2016, arXiv 1606.03137,
[LIT-tmp8pmfu](../literature.d/LIT-tmp8pmfu.md).

## The account, as expected

Hadfield-Menell, Dragan, Abbeel and Russell propose cooperative inverse
reinforcement learning, a two-player game of partial information in which a
human and a robot are both rewarded by the human's reward function, whose
parameter is drawn at the start and known to the human and not to the robot,
and show that optimal joint policies involve active teaching by the human
and active learning by the robot, that computing them reduces to solving a
single-agent POMDP, and that a human demonstrating as if alone, as inverse
reinforcement learning assumes, can be suboptimal in the game.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-tmp9p5na](../claims.d/CLAIM-tmp9p5na.md) rests on what this account holds: its first clause is that
published CIRL treats assistance as reducing uncertainty about a fixed
reward parameter. The lead may add this reading to that claim's `grounds`,
where it would carry its Proposed standing (the outline tells the point from
the sketch until [LIT-tmp8pmfu](../literature.d/LIT-tmp8pmfu.md) is read). It is one of the strongest positions
Chapter 1 step 6 engages, as research that meets the problem of assistance
under uncertainty; [THEORY-tmp4h7r6](THEORY-tmp4h7r6.md) is the same group's later treatment of
rewards that change.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The fixed parameter is a modelling choice the
authors could relax; the paper is known to present CIRL as a framework, and
later work by the same group extends it to changing and influenceable
rewards. That does not touch [CLAIM-tmp9p5na](../claims.d/CLAIM-tmp9p5na.md)'s second clause, which is about
warrant, not representation.
