---
number: 1751
status: Proposed
formerly:
- CLAIM-tmpfa1gr
title: 'Self-play is an endogenous curriculum that makes the movement of a learner''s problem distribution observable, but a curriculum that moves with the learner is not thereby developmentally informed'
short_label: "Self-play as curriculum"
statement: >-
  In self-play the learner's acquired capabilities generate the
  distribution of problems it next learns from, so the movement of its
  problem distribution under acquisition can be observed and, with cloned
  checkpoints, intervened on; four levels must be held apart, an
  endogenous curriculum (acquired capabilities change future experience),
  an adaptive one (selection responds to present competence), a
  developmentally informed one (selection anticipates consequences for
  later acquisitions), and a reflexively governed one (the learner can
  investigate and revise how its curriculum is generated), and AlphaZero
  realizes the first two while the last two need further investigation and
  perhaps further mechanisms
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that the levels cannot be told apart by any observation, for
  instance that whatever an adaptive curriculum does is matched by
  developmentally informed selection under the counterfactual comparisons
  of the self-play lead, or that a self-play learner's problem
  distribution cannot be recovered from its games.
version: 1
tags:
- learning-theory
- game-theory
date: '2026-12-04'
line:
- learning-and-inquiry
rests_on:
- CLAIM-1575
- CLAIM-1580
grounds:
- THEORY-2429
- THEORY-2434
- THEORY-2437
summary: >-
  A's, from §§1, 2 and 6 of the turn on self-play of the exchange on
  developmental prediction the owner pasted on 2026-12-04, which proposes
  self-play as "a much cleaner experimental setting for our account of
  intelligence than conventional language-model pretraining". It grounds
  on three expected readings, of AlphaZero, prioritized level replay and
  emergent tool use, and carries their Proposed standing. The wording is
  A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2429, THEORY-2434, THEORY-2437 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1751: Self-play is an endogenous curriculum that makes the movement of a learner's problem distribution observable, but a curriculum that moves with the learner is not thereby developmentally informed

## The loop

A writes AlphaZero's loop as μ_t = S(θ_t, B_s), the self-play distribution
under a search budget, and θ_(t+1) = L(θ_t, μ_t, B_l), learning under a
training budget. A full description would add the replay buffer and the
optimizer state. The game is fixed, but the problem space the learner
effectively faces develops: novice and expert meet the same position and
face different questions.

## The levels

| Level | Curriculum mechanism | Example |
|---|---|---|
| Endogenous | Acquired capabilities change future experience | AlphaZero ([THEORY-2429](../theory.d/THEORY-2429.md)), hide-and-seek ([THEORY-2434](../theory.d/THEORY-2434.md)) |
| Adaptive | Selection responds to present competence | Prioritized level replay ([THEORY-2437](../theory.d/THEORY-2437.md)) |
| Developmentally informed | Selection anticipates consequences for later acquisitions | None known |
| Reflexively governed | The learner investigates and revises how its curriculum is generated | None known |

## The assistant's note

In self-play the problem distribution is the distribution of positions
self-play visits under the declared search budget. It can be observed
without eliciting questions, which is what makes the setting clean. But
A's novice and expert differ in which distinctions matter in a position,
not only in which positions they reach. A change in visited positions is
the observable part of the movement [CLAIM-1580](CLAIM-1580.md) means. Whether it is all
of it is open.
