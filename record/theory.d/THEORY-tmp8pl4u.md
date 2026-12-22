---
status: Proposed
status_note: >-
  Kept Proposed at the owner's word of 2026-12-22 ("leave it proposed"). The
  piston of Weinberger (2021) meets the letter of the promote_when as a
  second worked system, but it is the same author's and was read by the same
  filer. An independent author's case is still wanted.
promote_when: >-
  An independent author, or a second worked system, derives a longer-scale
  causal relation by equilibrating a feedback loop, and shows that it holds
  under changes to the exogenous input and fails when a variable on the loop
  is held fixed. A measured system counts, and so does a proof for a stated
  class of models. More examples of feedback that omit the clamped case do
  not.
title: 'Control exploits feedback loops, not clamped variables'
statement: >-
  Weinberger (2026) holds that a control system uses a feedback loop at a
  shorter time scale to make a causal relation at a longer one, as the Watt
  governor makes steam supply follow workload; the longer-scale relation
  holds only while the loop's own variables are free to adjust, so holding
  one of them fixed by intervention destroys the control it was meant to
  secure
version: 1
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
- LIT-tmptacb5
presupposes:
- THEORY-tmp3gzvz
bears_on:
- QUESTION-440
corroborates:
- CLAIM-tmp0x046
summary: >-
  Weinberger (2026), [LIT-tmptacb5](../literature.d/LIT-tmptacb5.md), read in [NOTE-tmpws0w9](../notes.d/NOTE-tmpws0w9.md). Argued from causal models of
  a bathtub and the Watt governor, and carried to homeostasis by analogy.
  The sharp edge: what destroys the relation is a clamp from outside, not
  constancy. An integral controller holds its variable at a setpoint and
  makes the same longer-scale relation, so the paper's further claim, that
  this role requires the lack of a setpoint, is left out of the statement.
---

# THEORY-tmp8pl4u: Control exploits feedback loops, not clamped variables

## Source

Weinberger (2026), [LIT-tmptacb5](../literature.d/LIT-tmptacb5.md), read in [NOTE-tmpws0w9](../notes.d/NOTE-tmpws0w9.md).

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

## What this does not say

- **That regulated quantities must vary at equilibrium.** With integral
  control the speed returns to its setpoint at every load and steam still
  matches load (the filer's check, in [NOTE-tmpws0w9](../notes.d/NOTE-tmpws0w9.md)). The variable must be free to
  move during the transient.
- **That interventions are not a means of control.** Changing the load is an
  intervention, and it works through the loop.
- **That any organism works like the governor.** No physiological system is
  modelled.
- **That a slow variable has authority because it is slow.** The relation's
  direction comes from which variable is exogenous.

## Connections

- **[THEORY-tmp3gzvz](THEORY-tmp3gzvz.md) (presupposed).** The governor's equilibrium model fails
  when engine speed is fixed. Reading it as causal all the same needs that
  account's argument.
- **[CLAIM-tmp0x046](../claims.d/CLAIM-tmp0x046.md) (corroborated in part).** This account reaches that claim's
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
