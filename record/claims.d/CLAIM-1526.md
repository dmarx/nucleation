---
number: 1526
status: Proposed
formerly:
- CLAIM-tmpc0gv3
title: 'The toy model of mutual production–consumption decay has no trap: its long-run capacity is set by independent maintenance alone'
version: 2
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the script; or a showing that the widget
  A3 §6 ran is not the map stated here, so that the result is about
  another model.
history:
- version: 2
  date: '2026-12-02'
  note: >-
    Carries learning-and-inquiry as well, at ADR-085: it bears on
    QUESTION-555, whose first line is learning-and-inquiry, so it takes
    part in that line's argument. Applied in the ADR-085 sweep of
    2026-12-02, which brought the record into line with the rule. No
    other change.
tags:
- economics
- control-theory
- complex-systems
date: '2026-11-28'
line:
- readiness
- formal-apparatus
- learning-and-inquiry
bears_on:
- QUESTION-555
statement: >-
  In A3's illustrative map p' = 0.84p + 0.16(e + (1 − e)c²), c' = 0.87c +
  0.13(e + (1 − e)p²), every start below full capacity tends to the single
  attractor p = c = e/(1 − e) when the independent maintenance weight e is
  below one half, and to full capacity when it is at least one half, while
  p = c = 1 is an unstable fixed point for e below one half; so the long
  run does not depend on the initial capacity, there is no threshold and
  no hysteresis, and restoring maintenance restores the capacity; a
  threshold appears only when reinforcement can outrun decay, as with a
  gain of 2 capped at 1, which puts it at one half
summary: >-
  The assistant's gap fill on A3 §6 of the exchange "Explain Questions
  Answer Game" (ChatGPT, 2026-11-28), a model's reading in [ADR-137](../decisions.d/ADR-137.md)'s
  sense: the widget's slider "Initial alternative production capacity"
  and its title "Illustrative mutual capability trap" suggest an outcome
  that depends on the start, and A3's text a trap, which [CLAIM-1541](CLAIM-1541.md)
  carries. Derived and checked with python3 -I
  (scratch/formal/s2a_coupled_capacity_trap.py): with e = 0 and the widget's start (0.65, 0.6), capacities
  after 60 cycles are 0.00008 and 0.00036, and from (0.999, 1.0) both
  fall below 10⁻¹¹⁸ in 2000 cycles; the Jacobian at (1, 1) has
  eigenvalues 0.566 and 1.144; for e = 0.05, 0.1, 0.2, 0.3 every start
  on a 25 × 25 grid reaches 0.0526, 0.1111, 0.25, 0.4286, which is
  e/(1 − e). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1541 — filed from the same exchange, Proposed, Open or Deferred -->

# CLAIM-1526: The toy model of mutual production–consumption decay has no trap: its long-run capacity is set by independent maintenance alone

## The gap it fills

A3 §6 runs a widget, "Two alternative capabilities reinforce each other,
but decay when insufficiently exercised", with two sliders, initial
alternative production capacity and independent maintenance weight, and
draws from it that the two processes "could reinforce the disappearance
of B" and that a market can destroy "the conditions under which
alternative demands could be expressed". Whether the model has a trap,
an outcome that depends on where it starts and does not return when the
conditions do, is not stated and is what the slider invites.

## The model

From the widget's code: p' = (1 − 0.16)p + 0.16(e + (1 − e)c²), c' =
(1 − 0.13)c + 0.13(e + (1 − e)p²), start c = 0.6, p the slider, 60
cycles.

## The derivation

1. **Fixed points on the diagonal.** At a fixed point p = e + (1 − e)c²
   and c = e + (1 − e)p², and the symmetric solution solves
   (1 − e)x² − x + e = 0, whose roots are x = 1 and x = e/(1 − e).
2. **e = 0.** The roots are 0 and 1. At (1, 1) the Jacobian is
   [[0.84, 0.32], [0.26, 0.87]], eigenvalues 0.566 and 1.144, so (1, 1)
   is a saddle, and below it the inflow c² is less than the outflow p:
   every start in the unit square except (1, 1) itself decays to 0. The
   widget's own start ends at 0.00008 and 0.00036; a start at
   (0.999, 1.0) ends below 10⁻¹¹⁸ after 2000 cycles.
3. **0 < e < 1/2.** e/(1 − e) lies in (0, 1) and attracts every start; 1
   stays unstable. A 25 × 25 grid of starts reaches 0.0526, 0.1111, 0.25
   and 0.4286 for e = 0.05, 0.1, 0.2 and 0.3.
4. **e ≥ 1/2.** e/(1 − e) ≥ 1, and full capacity attracts every start.

So the initial capacity changes only how fast the long run is reached,
never what it is; and since the attractor moves continuously with e,
raising e again restores the capacity. There is decline without
maintenance, and no trap.

## What a trap needs

Reinforcement that outruns decay over some range. With the inflow
min(1, 2c²) in place of c² and e = 0, there are fixed points at 0, 1/2
and 1: starts at 0.49 decay to 0 and starts at 0.51 reach full capacity.
That is the threshold structure of [CLAIM-463](CLAIM-463.md) (the same conditions sustain
both the capacity and its absence), which A3's map lacks.

## What it does not say

That A3's verbal claim ([CLAIM-1541](CLAIM-1541.md)) is false. A capacity to demand
can be lost to disuse; the model just does not show that the loss is a
trap.
