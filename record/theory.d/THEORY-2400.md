---
number: 2400
status: Proposed
formerly:
- THEORY-tmpgkdfq
promote_when: >-
  A reading of the work confirms that Hadfield-Menell, Dragan, Abbeel and
  Russell state that in the off-switch game a robot uncertain about the
  human's utility, treating the human's choice to switch it off as evidence,
  has an incentive to defer, which disappears when it is certain or when it
  models the human as too far from rational. Whether the account is right is
  not asserted.
title: 'A robot uncertain of the human''s objective has an incentive to allow being switched off, which certainty removes'
short_label: "Unsure robots defer"
statement: >-
  Hadfield-Menell, Dragan, Abbeel and Russell show, in a game where a human
  can switch a robot off, that a robot uncertain about the human's utility
  for its action, which treats the human's choice as evidence about that
  utility, does better in expectation by deferring to the human than by
  acting or disabling the switch, so it has an incentive to leave the switch
  available; the incentive disappears as the robot becomes certain, and
  shrinks as the robot models the human as further from rational
version: 1
tags:
- game-theory
- agency
date: '2026-12-02'
source:
- LIT-3377
summary: >-
  Hadfield-Menell, Dragan, Abbeel and Russell, The Off-Switch Game (2017).
  The account the record expects to draw from the work, attributed at the
  owner's direction of 2026-12-02 ("and yes, go ahead and write expected
  readings where they're still needed"). It is stated from the assistant's
  prior knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a claim
  resting on it carries its Proposed standing, and is a reason to read the
  work sooner (the owner, 2026-12-02). The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-511 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2400: A robot uncertain of the human's objective has an incentive to allow being switched off, which certainty removes

Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel and Stuart Russell, "The
Off-Switch Game", IJCAI 2017, arXiv 1611.08219, [LIT-3377](../literature.d/LIT-3377.md).

## The account, as expected

The authors model a robot that can take an action, switch itself off, or
wait and let a human decide whether to switch it off. If the human is
rational and the robot is uncertain whether its action is good for the
human, the human's decision carries information: the human lets the robot
proceed just when the action is good. So waiting is worth at least as much
to the robot as either alternative, and strictly more when it is uncertain,
and the robot has a positive incentive to keep the switch available. A robot
certain of the human's utility gains nothing from deferring, and a robot
that models the human as noisy or irrational trades the information against
the human's errors. They conclude that a system's uncertainty about its
objective is what gives it a reason to accept oversight, and that this
argues for building systems that keep such uncertainty.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is the interlocutor of [CLAIM-1641](../claims.d/CLAIM-1641.md) (a corrigible model does not make a
correctable organization), at the outline's Chapter 16 step 2: the off-
switch game gives a model a reason to cooperate with correction, and [CLAIM-1641](../claims.d/CLAIM-1641.md) grants that and argues that correction also needs the inadequacy
recognized, the change authorized and the intervention available,
[CLAIM-523](../claims.d/CLAIM-523.md)'s three achievements, none of which the game models. The game
takes the human with the switch as given; it has no account of who holds the
switch or how the holder's authority is maintained. That is a contrast the
manuscript draws, not support, so no relation is written.

Its own condition, a human rational enough that deferring is informative, is
a place where the organization enters the model: how far the robot should
defer depends on how good the humans' decisions are, which is a property of
the organization deciding. [CLAIM-511](../claims.d/CLAIM-511.md) (self-maintainers ought to keep
corrigibility) is disclaimed and is not relied on.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The result is for a single decision, a single human
and a robot whose uncertainty is well calibrated; later work has noted that
the incentive vanishes once the robot's uncertainty is resolved by learning,
and that a misspecified prior can remove it.
