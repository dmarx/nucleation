---
status: Open
title: 'Study developmental prediction in self-play twice: whether representations that predict training consequences emerge in ordinary self-play, and whether a developmental head trained on branch outcomes and given control of the curriculum improves development'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- game-theory
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
advances:
- CLAIM-tmpc0y7j
- CLAIM-tmph0r91
- CLAIM-tmpo267m
presupposes:
- LEAD-tmpbawi9
summary: >-
  A's, from §7 of the turn on self-play of the exchange on developmental
  prediction the owner pasted on 2026-12-04, augmenting an AlphaZero-style
  network f_θ(s) = (p, v) with a developmental head. A keeps the
  spontaneous emergence of developmental intelligence apart from its
  deliberate engineering. The wording is A's; adopting it is the owner's
  call.
---
<!-- inactive-ok-file: CLAIM-tmpc0y7j — Proposed, Rejected or new; entries this filing cites as open -->

# LEAD-tmp9042n: Study developmental prediction in self-play twice: whether representations that predict training consequences emerge in ordinary self-play, and whether a developmental head trained on branch outcomes and given control of the curriculum improves development

## Design

The head is g_φ(z_t, e, B, h) = (ΔR̂, μ̂_(t+h)). Here z_t describes the
learner's current organization, e is a candidate training experience, B an
acquisition budget and h a horizon. Its targets come from the checkpoint
branches of [LEAD-tmpbawi9](LEAD-tmpbawi9.md).

1. **Spontaneous.** Do representations useful for predicting
   developmental consequences emerge in ordinary self-play?
2. **Engineered.** Train the head explicitly and give it causal influence
   over curriculum selection.

A readout that predicts training outcomes does not show that the player
has or uses the prediction ([CLAIM-tmpc0y7j](../claims.d/CLAIM-tmpc0y7j.md)).

## Compute

A extends [THEORY-342](../theory.d/THEORY-342.md)'s exchange between training and search compute to
three uses:

- search for a winning move, which is immediate realization;
- search for informative experience, which is capability acquisition;
- learning which searches produce valuable experiences, which is
  developmental intelligence.

The progression A wants to observe runs from playing games, to learning
from games, to learning which games improve later learning, to choosing
games for their developmental consequences.
