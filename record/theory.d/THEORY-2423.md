---
number: 2423
status: Proposed
formerly:
- THEORY-tmp1myfo
promote_when: >-
  The appendix's condition, that leaving out q predictors of a correctly
  specified linear model lowers expected prediction error when
  qσ² > β₂′X₂′(I − H₁)X₂β₂, is checked by derivation on the record or by
  reading Wu, Harris and McAuley (2007).
title: 'Explaining and predicting are different modelling goals, and a misspecified model can predict better than the true one'
short_label: "False models can predict"
statement: >-
  Shmueli argues that modelling to test causal explanations and modelling
  to predict new observations differ at every step of statistical
  modelling, and that explanatory power does not imply predictive power;
  because expected prediction error adds squared bias to estimation
  variance, an underspecified linear regression can predict new
  observations better than the correctly specified one, so higher
  predictive accuracy does not show that a model is truer
version: 1
warrant: interpretive
defeated_if: >-
  A showing that for correctly specified models the expected prediction
  error is never above that of any submodel, which would defeat the
  appendix's result, or that explanatory and predictive goals select the
  same model at every modelling step.
tags:
- mathematical-statistics
- causality
date: '2026-12-04'
source:
- LIT-3477
bears_on:
- QUESTION-575
summary: >-
  Shmueli (2010), [LIT-3477](../literature.d/LIT-3477.md), read in [NOTE-2443](../notes.d/NOTE-2443.md). Interpretive: a
  position paper whose one formal result is borrowed; Proposed until that
  result is checked. It does not concern interventions; the record's
  account that observational equivalence leaves intervention effects open
  is [THEORY-419](THEORY-419.md)'s ([ARG-285](../arguments.d/ARG-285.md)).
---
<!-- pattern-ok-file: retired-citations ARG-285 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2423: Explaining and predicting are different modelling goals, and a misspecified model can predict better than the true one

## Source

Shmueli (2010), [LIT-3477](../literature.d/LIT-3477.md), §§1–4 and the Appendix; read in
[NOTE-2443](../notes.d/NOTE-2443.md).

## What was actually shown

The case that the two goals call for different choices at each modelling
step, with examples (the Netflix Prize, eBay auctions) and one borrowed
inequality. Under it, a model leaving out true predictors has lower
expected prediction error, given enough noise, small or correlated
omitted effects, or a small sample.

## What it does not show

- Anything about predictions of interventions: there is no do-operator,
  identification or counterfactual.
- That predictive accuracy is no evidence about causal structure. The
  author endorses it as "a straightforward way to compare competing
  theories".
