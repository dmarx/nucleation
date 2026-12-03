---
status: Proposed
title: 'Relative to a separating family of formative interventions, developmental prediction error bounds the error of the causal model recoverable from the predictions'
statement: >-
  If a class of causal models of learner–environment development is
  separating for a family of formative interventions, so that any two
  models in it differ in their predictions for the family by at least κ
  times their causal distance, then a learner whose predictions for the
  family lie within E of the true model's determines a model in the class
  within 2E/κ of the true one, and within E/κ when its predictions are
  exactly some model's in the class; the bound says nothing outside the
  class or the family, and nothing about how or whether the learner
  realizes the model
role: thesis
warrant: demonstrated
defeated_if: >-
  A separating class, in the stated sense with κ > 0, and a learner within
  E of the true predictions on the family, such that every model in the
  class whose predictions are nearest the learner's lies more than 2E/κ
  from the true model in causal distance. Not defeated by classes that
  are not separating, for which the claim asserts nothing, nor by learners
  that realize no model internally (CLAIM-519), since the model is the one
  recoverable from the predictions.
version: 1
tags:
- causality
- cognition
- learning-theory
date: '2026-12-03'
line:
- learning-and-inquiry
- formal-apparatus
bears_on:
- QUESTION-tmpddgdb
- QUESTION-362
summary: >-
  A's §7 "developmental prediction as causal tomography" and the "strong
  version" of A's developmental identifiability principle (§13), in the
  synthesis the owner pasted on 2026-12-03. A states the bound as
  d_causal(M̂, M*) ≤ E_pred/κ. That holds only if the learner's
  predictions are exactly those of some model M̂ in the class; otherwise
  the nearest model is within 2E/κ (a correction by the assistant, Claude,
  in this session, checked below). The statement above carries the
  corrected form. As A says, the work is in establishing κ, which is
  "likely to be highly dependent on the intervention repertoire and the
  observables". The wording is A's, as corrected; adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-519 CLAIM-tmp80rky CLAIM-tmpix6ba CLAIM-tmpwvyl8 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CLAIM-tmplaotx: Relative to a separating family of formative interventions, developmental prediction error bounds the error of the causal model recoverable from the predictions

## A's principle

A calls it the developmental identifiability principle:

> Relative to a separating family of formative interventions, the
> accuracy with which a learner anticipates their developmental
> consequences bounds the inaccuracy of the causal distinctions
> recoverable from its acquired predictive organization.

A's weak version, functional necessity, is [CLAIM-tmp80rky](CLAIM-tmp80rky.md). The strong
version, causal-model recovery, is this claim. A's separation inequality
over a model class is
d_pred(F_T(M₁), F_T(M₂)) ≥ κ d_causal(M₁, M₂), with κ > 0, "so
sufficiently different causal models necessarily make distinguishably
different predictions about the developmental interventions". Then "low
prediction error implies" a bounded causal error. A: "The difficult
mathematical work is establishing the separation inequality, rather than
deriving the bound." A restricted instance is [CASE-tmpgb2lj](../cases.d/CASE-tmpgb2lj.md).

## Correction (the assistant's)

A writes d_causal(M̂, M*) ≤ E_pred/κ, which presumes that the learner's
predictions P̂ equal F_T(M̂) for some M̂ in the class. A learner's
predictions need not be any model's. Take M̂ as the model whose predictions
are nearest P̂. Then d_pred(F(M̂), F(M*)) ≤ d(F(M̂), P̂) + d(P̂, F(M*)) ≤ 2E,
so d_causal ≤ 2E/κ. The factor is attained. Take the class {0, 1} with
F the identity and κ = 1, M* = 0 and P̂ = 0.6. Then E = 0.6, the nearest
model is 1, and d_causal = 1 > E/κ but ≤ 2E/κ. (Checked with `python3 -I`
in this session.)

## Where the reading leaves the precedent

A offers this as "a developmental counterpart to the Richens results".
The reading of Richens and Everitt (2024) for this filing finds that
their theorem bounds the regret of a decision under every mixture of
local interventions in an unmediated task. Acquiring a capability is a
mediated decision, the case their Assumption 1 excludes. A prediction of
interventional distributions also already answers interventional queries,
so the surprise of their result, that decisions alone suffice, does not
carry over. The counterpart is an inverse problem of system
identification, not an instance of their theorem. See the ARG filed
with this claim.

## What it does not say

- That a learner's predictive organization realizes the model. A's third
  target, "Prediction accuracy implies a particular privately cultivated
  modeling mechanism", is "Not established" (A, §10), for the reason
  [CLAIM-519](CLAIM-519.md) gives.
- That any family of formative interventions an actual inquiry meets is
  separating. A single learner cannot replicate an intervention on its
  own development ([CLAIM-tmpwvyl8](CLAIM-tmpwvyl8.md)), and an observed acquisition is
  confounded with its choice ([CLAIM-tmpix6ba](CLAIM-tmpix6ba.md)).
