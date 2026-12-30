---
number: 1776
status: Proposed
formerly:
- CLAIM-tmplaotx
title: 'Relative to a stably separating family of formative interventions, developmental prediction error bounds the error of the causal model recoverable from the predictions'
short_label: "Causal tomography bound"
statement: >-
  For a class of causal models of learner–environment development and a
  family of formative interventions, let the separation modulus ω(r) be
  the least predictive difference the family shows between two models at
  causal distance at least r; then if a learner's predictions are those of
  some model in the class and lie within ε of the true model's, ω(r) > ε
  implies that model is within r of the true one, and where ω(r) ≥ κr it
  is within ε/κ, or within 2ε/κ of the nearest model when the predictions
  are no model's; the resolution of the inference is set jointly by the
  learner's error and the conditioning of the family, and the bound says
  nothing outside the class or the family, or about how or whether the
  learner realizes the model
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
version: 2
history:
- version: 2
  date: '2026-12-04'
  note: >-
    From A's second turn, pasted by the owner on 2026-12-04: "Separation
    is not enough: we need stable separation." A separating family makes
    distinct models eventually distinguishable, but only a quantitative
    modulus turns small prediction errors into small causal errors. The
    statement now states the modulus form and keeps the linear one as its
    case; "separating" becomes "stably separating" in the title. A now
    assumes the predictions are a model's in the class, which version 1's
    correction made explicit; the 2ε/κ case stays for predictions that
    are not.
tags:
- causality
- cognition
- learning-theory
date: '2026-12-03'
line:
- learning-and-inquiry
- formal-apparatus
bears_on:
- QUESTION-575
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
<!-- pattern-ok-file: retired-citations CLAIM-1716, CLAIM-1825, TERM-238 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-519, CLAIM-1732, CLAIM-1762, CLAIM-1823 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CLAIM-1776: Relative to a stably separating family of formative interventions, developmental prediction error bounds the error of the causal model recoverable from the predictions

## A's principle

A calls it the developmental identifiability principle:

> Relative to a separating family of formative interventions, the
> accuracy with which a learner anticipates their developmental
> consequences bounds the inaccuracy of the causal distinctions
> recoverable from its acquired predictive organization.

A's weak version, functional necessity, is [CLAIM-1732](CLAIM-1732.md). The strong
version, causal-model recovery, is this claim. A's separation inequality
over a model class is
d_pred(F_T(M₁), F_T(M₂)) ≥ κ d_causal(M₁, M₂), with κ > 0, "so
sufficiently different causal models necessarily make distinguishably
different predictions about the developmental interventions". Then "low
prediction error implies" a bounded causal error. A: "The difficult
mathematical work is establishing the separation inequality, rather than
deriving the bound." A restricted instance is [CASE-452](../cases.d/CASE-452.md).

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
  own development ([CLAIM-1823](CLAIM-1823.md)), and an observed acquisition is
  confounded with its choice ([CLAIM-1762](CLAIM-1762.md)).

## Note of 2026-12-04: the separation modulus (A's second turn)

A defines
ω_T(r) = inf { d_T(M₁, M₂) : M₁, M₂ ∈ 𝓜, d_causal(M₁, M₂) ≥ r }:
"Among models differing by at least r in their causal organization, what
is the smallest difference our developmental tests can detect?" If
d_T(M̂, M*) ≤ ε, then ω_T(r) > ε implies d_causal(M̂, M*) < r. Otherwise
d_causal ≥ r would give d_T ≥ ω_T(r) > ε. And ω_T(r) ≥ κr gives
d_causal ≤ ε/κ: put r = d_causal(M̂, M*), so that ε ≥ d_T ≥ ω_T(r) ≥ κr.
Both steps check. "The coefficient κ measures the conditioning of the
causal inverse problem", and so "the mathematical structure of the
evaluation problem is itself a problem of conditioning". A's carried-
forward principle:

> Relative to a quantitatively separating family of formative
> interventions, developmental predictive accuracy bounds the error of a
> recoverable causal model of the learner–environment relationship. The
> resolution of this inference is jointly determined by the learner's
> predictive error and the conditioning of the intervention repertoire.

Two consequences are filed separately: that redundant tests cannot raise
the modulus ([CLAIM-1716](CLAIM-1716.md)), and the linear structural instance
([CLAIM-1825](CLAIM-1825.md)). The resolution the modulus fixes is named in
[TERM-238](../terms.d/TERM-238.md). A caution, the assistant's: ω_T can be zero at every r in
a class that is not compact, for instance when models can differ causally
without bound in a direction no test reaches. The bound then says
nothing, which is the singular-Σ case of [CASE-452](../cases.d/CASE-452.md) in general form.

