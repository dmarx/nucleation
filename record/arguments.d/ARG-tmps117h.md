---
status: Rejected
title: 'Shmueli''s bias–variance argument, as evidence, does not show that predicting under an acquisition needs more than observed trajectories'
statement: >-
  The exchange cites Shmueli (2010) for "why observational predictive
  accuracy does not establish causal understanding", in support of the
  reading that predicting under an acquisition is interventional; the
  paper shows that a misspecified model can predict observations better
  than the true one, for reasons of bias and variance, and never treats
  prediction under intervention, so it supports only the narrower point
  that observational accuracy does not certify a model as true, and not
  that the conditional tier needs interventional knowledge
version: 1
form: evidence
grounds:
- THEORY-tmp1myfo
concludes:
- CLAIM-tmpfrow0
tags:
- causality
- mathematical-statistics
date: '2026-12-04'
line:
- learning-and-inquiry
summary: >-
  A support judgement on §1 of the second turn of the exchange whose first
  turn was filed on 2026-12-03, from the reading of Shmueli filed with it.
  Rejected as evidence for the conclusion as cited. The conclusion's
  standing lives in [CLAIM-tmpfrow0](../claims.d/CLAIM-tmpfrow0.md), which [THEORY-419](../theory.d/THEORY-419.md) (observational
  equivalence leaves intervention effects open) and [THEORY-1146](../theory.d/THEORY-1146.md) (a
  predictive partition can differ from the interventional one) bear on
  directly. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-tmpfrow0 CLAIM-tmpix6ba THEORY-tmp1myfo — Proposed, Rejected or new; entries this filing cites as open -->

# ARG-tmps117h: Shmueli's bias–variance argument, as evidence, does not show that predicting under an acquisition needs more than observed trajectories

## The inference

Premise: [THEORY-tmp1myfo](../theory.d/THEORY-tmp1myfo.md), that explanatory and predictive power come
apart, and that a misspecified regression can predict observations
better. Conclusion as the exchange used it: observational accuracy does
not establish causal understanding, so predicting the effect of an
acquisition needs more than regularities in trajectories
([CLAIM-tmpfrow0](../claims.d/CLAIM-tmpfrow0.md)).

## Critical questions

- **Does the evidence bear on the conclusion's key term?** Only in part.
  The conclusion is about interventional prediction, and the paper has
  none. Its "explanatory" models are themselves association models
  fitted to observational data.
- **Is the mechanism the same?** No. The paper's gap is bias–variance
  and the measurement of constructs, and it closes with enough data. The
  claim's gap is confounding ([CLAIM-tmpix6ba](../claims.d/CLAIM-tmpix6ba.md)), which no amount of
  observational data closes.
- **Is there stronger evidence?** Yes. [THEORY-419](../theory.d/THEORY-419.md): models that agree on
  every observational distribution can disagree on an intervention's
  effect. [THEORY-1146](../theory.d/THEORY-1146.md): under confounding, the partition sufficient for
  prediction can differ from the one sufficient for predicting
  interventions.

## Verdict

Rejected as cited. The paper supports the narrower point that
observational accuracy does not certify a model as true. It also offers,
by the reader's inference, a ready example: the underspecified model
predicts observations better and would mispredict an intervention on x₁
alone ([NOTE-tmpmfafq](../notes.d/NOTE-tmpmfafq.md)).
