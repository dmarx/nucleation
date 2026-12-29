---
number: 238
status: Proposed
formerly:
- TERM-tmpqm9c0
title: 'developmental causal resolution'
short_label: "Causal resolution"
statement: >-
  developmental causal resolution: of a learner, relative to a declared
  class of causal models of how formative interventions transform its
  inquiry, a declared family of such interventions and declared
  computational conditions, the finest causal distance at which the
  learner's predictions reliably tell two models in the class apart,
  bounded below by its developmental prediction error divided through the
  family's separation modulus; it rises as the learner comes to tell
  apart alternatives it conflated before
version: 1
tags:
- cognition
- causality
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
complements:
- TERM-185
summary: >-
  A's §11 in the second turn of the exchange whose first turn was filed on
  2026-12-03, pasted by the owner on 2026-12-04: "a notion of
  developmental causal resolution", for "how finely the learner can
  distinguish causal alternatives according to their developmental
  consequences". A gives it no formula. The definition fixes it through
  the separation modulus of [CLAIM-1776](../claims.d/CLAIM-1776.md) (version 2), so that it is
  measurable on a declared family. [TERM-185](TERM-185.md) asks which differences could
  come to matter; this term asks how finely a learner already tells them
  apart. The wording is A's, made exact by the assistant (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1578, CLAIM-1716 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-1776 — Proposed; the neighbouring term and the bound the definition uses -->

# TERM-238: developmental causal resolution

## Definition

For a model class 𝓜, a family of developmental tests T, and the learner's
predictions P̂ within ε of the true model's on T, the resolution is the
least r with ω_T(r) > ε, where ω_T is T's separation modulus
([CLAIM-1776](../claims.d/CLAIM-1776.md)). Below r the learner's predictions do not rule out a
model r away from the truth; above it they do.

## The job it does

A lists the properties that make it suit the record's account of
intelligence:

- "It is relational": it depends on the domain and the repertoire.
- "It is developmental": it changes through experience.
- "It is resource-sensitive": the distinctions must be available "under
  declared computational conditions".
- "It is experimentally interrogable": a researcher can design
  interventions that demand finer differentiation.
- It "accommodates our theory of distinctions": meaningful distinctions
  are those "whose preservation becomes consequential to the
  realizability of subsequent activity", [TERM-185](TERM-185.md)'s sense.

## What it is not

- **Not prediction error.** Two learners with equal error can differ in
  resolution, if their families differ in conditioning ([CLAIM-1716](../claims.d/CLAIM-1716.md)).
- **Not the difficulty of the inquiry.** A: "the learner's predictive
  resolution can improve even while the complexity of the inquiry it
  generates increases", so "the error of its present causal model" is to
  be told apart from "the difficulty of the developmental trajectories it
  becomes capable of initiating". That is where [CLAIM-1578](../claims.d/CLAIM-1578.md) puts the edge
  of the region its model must cover.
