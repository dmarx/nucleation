---
status: Open
title: 'Train a small transformer on environments with hidden causal structure, some observationally equivalent and interventionally different, and track five tiers of prediction and self-direction across checkpoints'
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
method:
- empirical
tags:
- cognition
- causality
- learning-theory
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
advances:
- QUESTION-tmpddgdb
- QUESTION-tmpywziu
- CLAIM-tmp2udg5
- CLAIM-tmp410v9
summary: >-
  A's §10, "a stronger pretraining experiment", in the second turn of the
  exchange whose first turn was filed on 2026-12-03, pasted by the owner
  on 2026-12-04. A small transformer is trained on interaction sequences
  from environments with known hidden causal structures. Some pairs share
  passive correlations and differ under intervention ([THEORY-419](../theory.d/THEORY-419.md)). Each
  checkpoint is scored on five tiers, from passive forecasting to
  selecting its own experiences. It is a sibling of [LEAD-tmpmutk5](LEAD-tmpmutk5.md) (self-play,
  forked control), and is stage idea because the last two tiers have no
  measurement yet. The wording is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-967 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-tmpwvyl8 CLAIM-tmp410v9 CLAIM-1100 CLAIM-1142 CLAIM-tmpt2wef — Proposed or new; the sibling lead and the claims bearing on its design -->

# LEAD-tmpzyolj: Train a small transformer on environments with hidden causal structure, some observationally equivalent and interventionally different, and track five tiers of prediction and self-direction across checkpoints

## A's design

"Imagine training a small transformer on interaction sequences generated
by environments with hidden causal structures. We know the true causal
structure. The model does not." Four capacities are scored at each
checkpoint: observational forecasting, recoverable causal structure,
developmental prediction, and effective developmental self-direction. The
most informative environments are "those in which observationally
equivalent causal systems have different developmental consequences".

| Task | What it interrogates |
|---|---|
| Predict passive observations | Statistical forecasting |
| Predict unseen environmental interventions | Interventional generalization |
| Predict the effects of receiving evidence | Modeling learning dynamics |
| Predict which acquired distinctions unlock further investigations | Developmental intelligence |
| Select experiences that improve developmental prediction | Reflexive development |

A also predicts a lag. "A model could privately acquire causally relevant
distinctions before those distinctions become available to the processes
through which it reports or acts on developmental predictions." That is
the record's distinction between decodable and known ([CLAIM-1100](../claims.d/CLAIM-1100.md),
[CLAIM-1142](../claims.d/CLAIM-1142.md)) and [CLAIM-tmpt2wef](../claims.d/CLAIM-tmpt2wef.md)'s split between lost information and
reading error, dated across training.

## What it needs before it is specified (the assistant's)

- **Tiers 3 and 4.** Ground truth is the checkpoint's own change after a
  controlled dose of evidence. That takes forked copies, as in
  [LEAD-tmpmutk5](LEAD-tmpmutk5.md) ([CLAIM-tmpwvyl8](../claims.d/CLAIM-tmpwvyl8.md)).
- **Tier 5** needs the model to have a say in its own data, a channel
  from prediction to acquisition. Without one it cannot show
  [CLAIM-tmp410v9](../claims.d/CLAIM-tmp410v9.md)'s second clause.
- **The lag** needs a probe for the distinctions in the representation,
  dated separately from the reporting tiers, with the matched nulls of
  [CLAIM-967](../claims.d/CLAIM-967.md).
