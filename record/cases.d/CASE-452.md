---
number: 452
status: Active
formerly:
- CASE-tmpgb2lj
title: 'Linear response: predicting interventions accurately recovers the response operator only on the directions the interventions excite'
short_label: "Linear response"
version: 1
standing: stipulated
kind: construction
tags:
- causality
- mathematics
date: '2026-12-03'
line:
- learning-and-inquiry
- formal-apparatus
illustrates:
- CLAIM-1776
- CLAIM-1716
- CLAIM-1825
bears_on:
- QUESTION-575
summary: >-
  A's "exactly solvable example" in §7 of the synthesis the owner pasted
  on 2026-12-03. Responses y = Au to interventions u, predicted as Âu,
  with intervention covariance Σ_u ⪰ λI, give ‖Â − A‖²_F ≤ E/λ; with
  Σ_u singular the error is zero while Â is arbitrarily wrong off the
  excited directions. Both checked. The assistant's reading adds that the
  result holds by construction, since a linear predictor is its own
  model, and that A is a total-effect operator from which direct effects
  follow only by inversion. The derivation is A's; the reading is the
  assistant's (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CLAIM-1825 — new; the bound filed on 2026-12-04 -->
<!-- pattern-ok-file: retired-citations CLAIM-1776 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CASE-452: Linear response: predicting interventions accurately recovers the response operator only on the directions the interventions excite

## The construction

n quantities respond to an intervention u by y = Au. The learner predicts
ŷ = Âu. With Σ_u = E[uuᵀ], the mean squared error is
E = tr[(Â − A) Σ_u (Â − A)ᵀ]. If Σ_u ⪰ λI with λ > 0, then
‖Â − A‖²_F ≤ E/λ. "Under sufficiently informative interventions,
predicting consequences accurately implies recovering the underlying
response operator accurately." If Σ_u is singular, "the learner can
achieve zero prediction error while remaining arbitrarily wrong about
untested directions." A ties this to persistent excitation, system
identification and experimental design, and concludes that "the richness
of the evaluation environment is part of what makes an intelligence
measurement meaningful".

## Checks (the assistant's, `python3 -I`, this session)

- The bound tr(DΣDᵀ) ≥ λ‖D‖²_F held in 2,000 random trials (n from 2 to 5).
- With Σ = diag(1, 1, 0) and Â = A + 100 w e₃ᵀ, E = 0 and ‖Â − A‖_F ≈ 155.

## Reading the model (the assistant's)

- **Built in.** The learner's predictor is assumed linear in u, so the
  predictor is the matrix Â, and the predictions are the model. The
  example shows that, in a class where predictions and model coincide,
  excitation turns prediction error into model error. It does not show
  that a learner whose predictor is not of the model's form holds a model.
  This is the separation inequality of [CLAIM-1776](../claims.d/CLAIM-1776.md) with κ = λ, given
  that the predictions are realizable in the class.
- **What A means.** A is the response to interventions, a total-effect
  operator. "Causal relationships between n quantities" usually means
  direct effects. In a linear structural model x = Bx + u, A = (I − B)⁻¹
  and B = I − A⁻¹, so direct effects are recovered as well. Their error is
  amplified to first order by ‖A⁻¹‖², which becomes large as the system
  nears a feedback loop with gain one.
- **What holds.** A's conclusion stands for the class the example sets
  up: excitation of every direction is what makes prediction a measure of
  the model. The neutral case, Σ_u singular, is A's own converse.

## Note of 2026-12-04: the inversion carried out

The exchange's second turn (§5) inverts the linear example. It bounds
the error in the direct couplings by the error in the total-effect matrix
G, as ‖B̂ − B‖_F ≤ ‖Ĝ⁻¹‖₂‖G⁻¹‖₂√(E/λ). Filed, with the conditions it
needs, as [CLAIM-1825](../claims.d/CLAIM-1825.md).
