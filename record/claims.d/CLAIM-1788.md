---
number: 1788
status: Proposed
formerly:
- CLAIM-tmpo267m
title: 'Strategic and developmental valuation come apart: an experience can be bad to meet in play and valuable to learn from'
short_label: "Bad play, good lesson"
statement: >-
  A value function for play estimates the expected outcome of continuing a
  game, V_play(s, a) = E[R_game | s, a], and a developmental value
  estimates the expected change in independently measured capability from
  a standardized training intervention on an experience, V_dev(θ, e) =
  E[J(θ′_e) − J(θ)]; the two need not agree, since a position undesirable
  to reach in play, or a stronger opponent that lowers present success,
  can expose an inadequacy in the learner's organization, while a game the
  learner already wins reliably can have almost no developmental value
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that across the self-play settings at issue the experiences of
  highest developmental value are those of highest value in play, so that
  a learner's play value function ranks its training experiences as well
  as a developmental one.
version: 1
tags:
- learning-theory
- game-theory
date: '2026-12-04'
line:
- learning-and-inquiry
rests_on:
- CLAIM-1575
summary: >-
  A's, from §3 of the turn on self-play of the exchange on developmental
  prediction the owner pasted on 2026-12-04. A offers V_dev as "an initial
  proxy for developmental intelligence" and adds that capturing [CLAIM-1580](CLAIM-1580.md)
  needs a prediction of how the acquisition changes the distribution of
  strategic problems met afterwards. The wording is A's; adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2437 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1788: Strategic and developmental valuation come apart: an experience can be bad to meet in play and valuable to learn from

## The two valuations

| Strategic valuation | Developmental valuation |
|---|---|
| Which move improves my prospects of winning? | Which experience improves my prospects of learning? |
| What positions should I reach? | What positions would be valuable to learn from? |
| Which opponent can I defeat? | Which opponent would develop my capabilities? |
| Which strategic concept applies here? | Which strategic concept should I acquire next? |

## The assistant's notes

- V_dev as written is a gain on a fixed capability measure J. That is
  [CLAIM-1575](CLAIM-1575.md)'s present-distribution special case, and the readiness-gain
  term of the coverage decomposition filed in the pull request filing the earlier turns on developmental active learning. A's addition, the
  predicted change in the problem distribution, supplies the rest.
- The learning-potential score of prioritized level replay
  ([THEORY-2437](../theory.d/THEORY-2437.md)) is a cheap proxy for V_dev's immediate part. A level it
  scores low can still have high V_dev, where what it teaches pays only
  later ([CLAIM-756](CLAIM-756.md)).

It is tested in [LEAD-359](../leads.d/LEAD-359.md) and learned in [LEAD-358](../leads.d/LEAD-358.md).
