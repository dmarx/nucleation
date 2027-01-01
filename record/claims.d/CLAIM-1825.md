---
number: 1825
status: Proposed
formerly:
- CLAIM-tmpxmoxj
title: 'In a linear structural model with every variable excited, developmental prediction error bounds the error in the direct causal couplings, scaled by the conditioning of the response'
short_label: "Linear couplings bounded"
statement: >-
  In a linear structural model x = Bx + u with I − B invertible, all
  variables observed and additive interventions on every structural
  equation, a learner whose predicted total responses Ĝ have mean squared
  error E under interventions with second moment Σ_u ⪰ λI recovers the
  direct couplings B̂ = I − Ĝ⁻¹ with ‖B̂ − B‖_F ≤ ‖Ĝ⁻¹‖₂ ‖G⁻¹‖₂ √(E/λ);
  the bound is on matrix distance, so which couplings are absent is not
  recovered without a threshold or a known zero pattern
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the identity B̂ − B = Ĝ⁻¹(Ĝ − G)G⁻¹ or in the norm
  inequality; or a learner meeting the hypotheses with direct-coupling
  error above the bound.
version: 1
tags:
- causality
- mathematics
date: '2026-12-04'
line:
- learning-and-inquiry
- formal-apparatus
rests_on:
- CLAIM-1776
bears_on:
- QUESTION-575
summary: >-
  A's §5 in the second turn of the exchange whose first turn was filed on
  2026-12-03, pasted by the owner on 2026-12-04: "a literal causal-model
  recovery bound". It carries out what the assistant's reading of
  [CASE-452](../cases.d/CASE-452.md) said to first order. The identity and the bound are
  correct, checked in 3,000 random trials. The assistant adds the
  conditions A leaves implicit and the limit on recovering the graph,
  which the statement includes. The wording is A's, with the assistant's
  conditions; adopting it is the owner's call.
---

# CLAIM-1825: In a linear structural model with every variable excited, developmental prediction error bounds the error in the direct causal couplings, scaled by the conditioning of the response

## A's derivation

With x = Bx + u and G = (I − B)⁻¹ the total responses, the learner
predicts Ĝu. Then E = tr[(Ĝ − G)Σ_u(Ĝ − G)ᵀ], and Σ_u ⪰ λI gives
‖Ĝ − G‖_F ≤ √(E/λ). Since B = I − G⁻¹, B̂ − B = G⁻¹ − Ĝ⁻¹ =
Ĝ⁻¹(Ĝ − G)G⁻¹. Hence the boxed bound, "provided Ĝ is invertible". The
strength of the inference depends on "both the conditioning of the
learner's environment and the conditioning of the evaluation apparatus".
A's widget: RMSE 0.05 with the weakest direction excited at 0.10 gives a
response-error bound of 0.158.

## Checks (the assistant's, `python3 -I`, 2026-12-04)

- The identity held in 3,000 random trials (n from 2 to 5, B with zero
  diagonal), and so did the bound; the largest ratio of error to bound
  was 0.998, so the bound is nearly attained.
- The widget: 0.05/√0.10 = 0.158.

## Conditions and limit (the assistant's)

- **What A leaves implicit.** All n variables are observed, there are
  no latent common causes, and u reaches every structural equation. With
  a variable unobserved or never intervened on, G is a submatrix, and
  B = I − G⁻¹ no longer holds.
- **Matrix distance, not graph.** B̂ = I − Ĝ⁻¹ has a nonzero diagonal
  and no exact zeros (in the check, mean |diag| ≈ 0.04, no zero
  entries). So "which direct couplings exist" needs a threshold set by
  the bound, or a known zero pattern. With a threshold above the bound,
  every true coupling larger than twice it is found, and no absent one
  is reported.
