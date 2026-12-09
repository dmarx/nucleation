---
status: Proposed
title: 'A gap-isolated block is not sufficient for a combined form'
version: 1
role: thesis
warrant: interpretive
line:
- distributed-agency
tags:
- individuation
- complex-systems
- causality
date: '2026-12-09'
rests_on:
- CLAIM-414
- CLAIM-1175
objects_to:
- CLAIM-157
complements:
- CLAIM-tmplvfgm
bears_on:
- QUESTION-218
- QUESTION-035
summary: >-
  The sufficiency half of the owner's split of [CLAIM-157](CLAIM-157.md), 2026-12-09:
  "maybe the weakening we need is between whether gap isolated blocks are a
  necessary or sufficient condition ... a passive external witness can only
  make judgements about satisfaction of necessity and not sufficiency." The
  block test reads interaction, which a passive witness can estimate from
  trajectories. The marks that make a combined form one system,
  compensation under load and entrainment under detuning, are
  interventional. [CLAIM-414](CLAIM-414.md) shows that matched trajectories can hide what an
  intervention reveals, and [CLAIM-1175](CLAIM-1175.md) puts unity in causal organization,
  not distinguishability. So clearing the block test cannot by itself
  certify a combined form, and some block must clear it without
  compensating. [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md) builds one. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
defeated_if: >-
  An argument that a passively estimable property of a group's interaction
  fixes whether its members compensate for a sustained load on the form; or,
  in a stated model class, that every group clearing CLAIM-154's threshold on
  realized interaction compensates (κ ≥ 0.5), including a block whose
  internal coupling is diffusive with no restoring force on the form's task
  variable. A block that fails because it is driven one way does not count,
  since CLAIM-157 lets one-way drive pass.
---
<!-- inactive-ok-file: CLAIM-157 CASE-334 CASE-tmpxzjhu — Proposed or new; the claim this splits, the study whose measures it cites, and the pre-registration that tests it -->

# CLAIM-tmpktvg0: A gap-isolated block is not sufficient for a combined form

## The claim

[CLAIM-157](CLAIM-157.md) states that a combined form is a gap-isolated block. Read as a
biconditional, it makes the block both sufficient and necessary for a
combined form. This claim denies the sufficiency half: a group of members
can clear the block test, at [CLAIM-154](CLAIM-154.md)'s Occam threshold, without being a
combined form.

## Why

**1. The block test is passive.** It needs only the interaction among
members: the gap between a group's slowest internal modes against the
coupling across its edge. With noise, that interaction can be estimated
from trajectories alone, as [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md) does. No intervention is needed.

**2. The marks of unity are interventional.** [CLAIM-157](CLAIM-157.md)'s own defeat
condition judges a form by whether its members compensate and entrain.
[CASE-334](../cases.d/CASE-334.md) measures both by intervening: a sustained load on a few members,
and a detuning. [CLAIM-1175](CLAIM-1175.md) holds that unity is established causally, "what
is causally organized", not by what can be distinguished.

**3. Passive data can match where interventions differ.** [CLAIM-414](CLAIM-414.md) shows
that systems with matched trajectories can differ in what an intervention
reveals. [CLAIM-522](CLAIM-522.md) extends this: even recovering the full state under
intervention cannot locate maintenance.

**4. So the block cannot be sufficient.** A criterion a passive witness can
compute can only rule a form out. If it were sufficient, a passive witness
could certify an interventional property, which point 3 denies in general.

## What it predicts

A gap-isolated block whose members do not compensate. The simplest:
- units coupled diffusively among themselves, strongly inside and weakly
  across;
- no restoring force on the form's task variable.

Hold one member displaced and the others drift toward it rather than
undoing the load, so κ ≤ 0, while the group clears any gap test.
[CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md)'s third arm builds it.

## Edge

**The argument covers interventional marks only.** If some mark of unity
can be read passively (phase locking from timing alone, say), the argument
does not reach that mark, and a block could still be sufficient for it.

**The construction tests the conclusion, not the argument.** A block that
fails to compensate shows the claim true in one model class. It does not
show point 4 in general.

## Note of 2026-12-09: the diffusive block, run

<!-- inactive-ok-block: CASE-tmp762d6 — new; the executed study, filed by the lead's run of 2026-12-09 -->
[CASE-tmp762d6](../cases.d/CASE-tmp762d6.md) ran arm 3 of [CASE-tmpxzjhu](../cases.d/CASE-tmpxzjhu.md), and the arm is inconclusive:
its positive control, the two-block control, clears τ in 1, 0 and 0
seeds of 12.

The diffusive block does what the claim predicts on compensation:
κ = −15.8 in every run, the free members drifting toward the held one.
But on its estimated interaction it clears τ in only 4, 2 and 2 seeds,
though its noise-free ratio is 40. Under the arm's rule that reads "not
supported by this arm", and with the control failed even that decides
nothing.
