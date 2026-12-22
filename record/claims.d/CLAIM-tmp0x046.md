---
status: Active
title: 'Control excludes the clamp, not constancy at rest'
statement: >-
  Where a controller senses a load only through the variable x that the load
  disturbs, any feedback that brings x to rest makes supply equal load,
  whether x rests at a value that shifts with the load, as under
  proportional control, or at a fixed setpoint, as under integral control;
  holding x fixed from outside cuts the loop, so supply no longer answers to
  load; what this kind of control excludes is therefore the clamp, and
  constancy during the transient, but not constancy at rest
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation; or a controller that senses the load only
  through x, and whose supply still follows the load while x is held fixed
  from outside. A controller with another route to the load, feedforward
  among them, is outside the claim and does not defeat it.
tags:
- control-theory
- causality
date: '2026-12-22'
line:
- formal-apparatus
summary: >-
  From the reading of Weinberger (2026), [NOTE-tmpws0w9](../notes.d/NOTE-tmpws0w9.md), filed at the owner's
  "File both offers" (2026-12-22). The paper says the Watt governor matches
  steam to load only because it lacks a setpoint. Matching follows from
  rest alone, and integral control has both. The control theory is
  textbook; what is added is where the line falls between regulating a
  variable and intervening on it. The wording is the assistant's (Claude,
  in this session).
---
<!-- pattern-ok-file: retired-citations THEORY-tmp8pl4u — Proposed; the account this claim sharpens, which it does not rest on -->

# CLAIM-tmp0x046: Control excludes the clamp, not constancy at rest

## The claim

Let I·ẋ = u − d, with d the load, u the supply, and u a function of x and
its past alone.

1. **Rest gives matching.** If the loop brings x to rest under a constant
   d, then ẋ = 0 and u = d. Nothing about where x rests is used.
2. **Where x rests is a separate matter.** Under proportional control, u =
   u₀ + k(r − x), x rests at r − (d − u₀)/k, which shifts with d. Add an
   integral term, ż = kᵢ(r − x), and rest requires ż = 0, so x = r at every
   d, and still u = d.
3. **A clamp ends matching.** Hold x at a constant c by an outside force e.
   Then u has the same history whatever d does, since d reaches it only
   through x. The outside force makes up the difference, e = d − u.
4. **So does constancy at every moment.** If x never moved when d changed,
   u would have nothing to respond to. x must leave its setpoint for a
   time, though it can return.

## Check

With I = 1, k = 2, r = 10 and u₀ = 0, d stepped from 1 to 2:

| controller | x at rest, before and after | u, before and after |
|---|---|---|
| proportional | 9.5, 9.0 | 1, 2 |
| with integral term, kᵢ = 1 | 10, 10 (0.37 away at most between) | 1, 2 |
| either, x clamped at 10 | 10, 10 | 0, 0 |
| proportional with feedforward from d, x clamped at 10 | 10, 10 | 1, 2 |

With the integral term and x clamped at 9, u grows without limit and does
not follow d.

## What it does not say

- **Nothing about feedforward.** A controller that senses the load directly
  can match it with x clamped, as the last row shows. The claim is about
  loops whose only news of the load is x.
- **Not that regulators in organisms track their error.** Which kind a
  given one is, is an empirical question.
- **Not that brief interventions on x break control.** A push that ends
  leaves the loop to restore rest.

## Bearing on the reading

[THEORY-tmp8pl4u](../theory.d/THEORY-tmp8pl4u.md) holds that clamping a loop's variable destroys the relation the loop
makes. That is step 3, reached there by causal ordering, and it stands. The
paper's further statement, that the governor's role "requires that it does
not have a setpoint in the way that integrated governors do", is true of
that device and not of control in general, by step 2.

## Admission ([ADR-075](../decisions.d/ADR-075.md))

*A derivation.* No claim held here separates a regulated variable from a
clamped one. Steps 1 and 2 are standard control theory; steps 3 and 4 apply
them to intervention.
