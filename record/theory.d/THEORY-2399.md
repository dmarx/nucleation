---
number: 2399
status: Active
formerly:
- THEORY-tmpg9npv
promote_when: >-
  A reading of the work confirms that Hadfield-Menell et al. define CIRL
  as a cooperative game over a human reward parameter fixed at the start
  and unknown to the robot, with optimal policies that teach and learn
  actively and reduce to a POMDP. Whether the account is right is not
  asserted.
title: 'Assistance is a cooperative game in which the robot learns a fixed human reward'
short_label: "Assistance as a game"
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
- LIT-3361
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

# THEORY-2399: Assistance is a cooperative game in which the robot learns a fixed human reward

Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel and Stuart Russell (2016),
Cooperative Inverse Reinforcement Learning, NeurIPS 2016, arXiv 1606.03137,
[LIT-3361](../literature.d/LIT-3361.md).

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

[CLAIM-1626](../claims.d/CLAIM-1626.md) rests on what this account holds: its first clause is that
published CIRL treats assistance as reducing uncertainty about a fixed
reward parameter. The lead may add this reading to that claim's `grounds`,
where it would carry its Proposed standing (the outline tells the point from
the sketch until [LIT-3361](../literature.d/LIT-3361.md) is read). It is one of the strongest positions
Chapter 1 step 6 engages, as research that meets the problem of assistance
under uncertainty; [THEORY-2387](THEORY-2387.md) is the same group's later treatment of
rewards that change.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The fixed parameter is a modelling choice the
authors could relax; the paper is known to present CIRL as a framework, and
later work by the same group extends it to changing and influenceable
rewards. That does not touch [CLAIM-1626](../claims.d/CLAIM-1626.md)'s second clause, which is about
warrant, not representation.

## Note of 2026-12-08: Hadfield-Menell et al. (2016), read

Confirmation of the expected reading. Read in [NOTE-2540](../notes.d/NOTE-2540.md), from arXiv 1606.03137v4, for [LEAD-343](../leads.d/LEAD-343.md). Every clause of the statement is in the text: a "two-player Markov game with identical payoffs between a human or principal, H, and a robot or agent, R", with "Θ a set of possible static reward parameters, only observed by H", sampled once with the initial state (Definition 1, p.4); optimal policies that produce "active teaching, active learning, and communicative actions" (abstract); a reduction to "a (single-actor) POMDP" (Theorem 1, p.5); and a demonstrator acting optimally in isolation as not, in general, the human's best response (Theorem 3, p.6). The promote_when is met, by a reading independent of the prior knowledge that filed this account; promotion is the owner's. One addition the record may want: the paper's own reason for the formalism is that "In AI, misalignment arises entirely from the information asymmetry between the principal and the agent" (p.4), the principal-agent problem without the agent's own desires. The wording is the assistant's (Claude, in this session).
