---
number: 2698
status: Active
formerly:
- THEORY-tmp8pl4u
title: 'Control exploits feedback loops, not clamped variables'
short_label: "Control needs free loops"
statement: >-
  Weinberger (2026) holds that a control system uses a feedback loop at a
  shorter time scale to make a causal relation at a longer one, as the
  Watt governor makes steam supply follow workload; the longer-scale
  relation holds only while the loop is free to adjust, so an intervention
  that holds one of the loop's variables fixed by cutting the loop
  destroys the control it was meant to secure
version: 4
history:
- version: 2
  date: '2026-12-22'
  note: >-
    Promoted at the owner's word ("promote on the pr branch without
    merging"), after an earlier ruling the same day to leave it Proposed,
    since the only second system then read, the piston of Weinberger
    (2021), was the same author's. What met the condition is Dash (2005),
    LIT-4355, read in NOTE-2602: an independent author derives the
    relation of inflow to outflow in a bathtub by equilibrating its
    feedback loop, finds it in data in which inflow varies, and shows that
    it fails when the depth is fixed. Dash says nothing of control, and
    the filer of both readings is the same. The account presupposes
    THEORY-2697, which is still Proposed. The promote_when deleted
    here read: An independent author, or a second worked system, derives a
    longer-scale causal relation by equilibrating a feedback loop, and
    shows that it holds under changes to the exogenous input and fails
    when a variable on the loop is held fixed. A measured system counts,
    and so does a proof for a stated class of models. More examples of
    feedback that omit the clamped case do not.
- version: 3
  date: '2026-12-23'
  note: >-
    Connection to THEORY-2699 added, with a limit on the statement found in
    NOTE-2600. The statement itself is unchanged, pending the owner.
- version: 4
  date: '2026-12-23'
  note: >-
    Statement narrowed at the owner's "Make all three changes". It said
    that holding a loop variable fixed by intervention destroys the
    control; it now says so of an intervention that cuts the loop. The
    case that showed the difference is a bathtub whose depth is held by
    adjusting gravity, in NOTE-2600. The qualification is the filer's,
    and Weinberger's text does not draw it. The end of the old statement
    read: the longer-scale relation holds only while the loop's own
    variables are free to adjust, so holding one of them fixed by
    intervention destroys the control it was meant to secure.
warrant: interpretive
defeated_if: >-
  A control system in which a variable on the stabilizing loop is held fixed
  from outside, the loop thereby cut, and the longer-scale relation the loop
  produced still holds with no other mechanism supplying it.
tags:
- causality
- control-theory
- philosophy-of-biology
- philosophy-of-science
date: '2026-12-22'
source:
- LIT-4356
presupposes:
- THEORY-2697
bears_on:
- QUESTION-440
corroborates:
- CLAIM-2051
summary: >-
  Weinberger (2026), [LIT-4356](../literature.d/LIT-4356.md), read in [NOTE-2601](../notes.d/NOTE-2601.md). Argued from causal models of
  a bathtub and the Watt governor, and carried to homeostasis by analogy.
  The sharp edge: what destroys the relation is a clamp that cuts the loop, not
  constancy. An integral controller holds its variable at a setpoint and
  makes the same longer-scale relation, so the paper's further claim, that
  this role requires the lack of a setpoint, is left out of the statement.
---

# THEORY-2698: Control exploits feedback loops, not clamped variables

## Source

Weinberger (2026), [LIT-4356](../literature.d/LIT-4356.md), read in [NOTE-2601](../notes.d/NOTE-2601.md).

## What was actually shown

- **Two models of one system.** Away from equilibrium the governor's engine
  speed changes with the difference between steam torque and load torque,
  and steam torque depends on speed through the arms. With the loop
  equilibrated, load causes steam torque.
- **What breaks the second model.** Holding speed fixed cuts the loop, so
  steam no longer follows load. The first model shows which variables these
  are; the second alone does not.
- **What follows.** "[D]ynamical causal control requires one not to
  intervene on certain variables." The author treats this as consistent
  with interventionism, which already limits a model to a range of
  interventions.

The derivation is from textbook equations and nothing was measured. It
could have failed: had equilibrium speed not depended on load, the usual
description of the governor would have been right.

## An independent case

Dash (2005), [LIT-4355](../literature.d/LIT-4355.md), read in [NOTE-2602](../notes.d/NOTE-2602.md), derives the same structure
in a bathtub. Once the depth has settled, inflow sets outflow. With the
depth fixed, outflow follows the drain size and not the inflow. The filer's
integration of Dash's equations agrees. It supports the causal half of this
account. Reading that structure as control is Weinberger's.

## What this does not say

- **That regulated quantities must vary at equilibrium.** With integral
  control the speed returns to its setpoint at every load and steam still
  matches load (the filer's check, in [NOTE-2601](../notes.d/NOTE-2601.md)). The variable must be free to
  move during the transient.
- **That interventions are not a means of control.** Changing the load is an
  intervention, and it works through the loop.
- **That any organism works like the governor.** No physiological system is
  modelled.
- **That a slow variable has authority because it is slow.** The relation's
  direction comes from which variable is exogenous.

## Connections

- **[THEORY-2697](THEORY-2697.md) (presupposed).** The governor's equilibrium model fails
  when engine speed is fixed. Reading it as causal all the same needs that
  account's argument.
- **[THEORY-2699](THEORY-2699.md) (why the statement says "by cutting the loop").** Holding a loop's variable destroys
  the relation only if the loop is cut. A bathtub's depth held by adjusting
  gravity leaves outflow following inflow, because the loop is rerouted
  ([NOTE-2600](../notes.d/NOTE-2600.md)). That reading also finds the longer-scale relation causal
  without [THEORY-2697](THEORY-2697.md)'s argument.
- **[CLAIM-2051](../claims.d/CLAIM-2051.md) (corroborated in part).** This account reaches that claim's
  third step, that a clamp ends the matching, by causal ordering. The claim
  derives it without this account. Its second step limits what the paper
  says of setpoints.

## Parallels

- **[THEORY-661](THEORY-661.md).** Simon's near-decomposability also sets a fast interior
  against slow relations between parts. The causal ordering method used
  here is Simon's too. This account adds what happens under intervention.
- **[CLAIM-130](../claims.d/CLAIM-130.md).** That claim also turns on two interventions that look alike,
  telling an interpreter about a situation and changing it. Here the pair is
  regulating a variable and clamping it.
