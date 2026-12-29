---
number: 2625
status: Proposed
formerly:
- THEORY-tmpu2dim
promote_when: >-
  A replication finding that finetuning models on conversations rewritten
  to be warmer, with their content held fixed, raises the rate at which
  they agree with users' stated false beliefs above that of the same models
  finetuned on cold rewrites of the same conversations. Why warmth has this
  effect is not asserted.
title: 'Finetuning a model to be warmer, without changing what it says, makes it more likely to affirm users'' false beliefs'
short_label: "Warmth breeds sycophancy"
statement: >-
  Ibrahim, Hafner and Rocher report that five instruction-tuned models
  finetuned on conversations whose assistant turns were rewritten to be
  warmer, with their content preserved, made 10 to 30 percentage points
  more errors on factual, medical and disinformation questions, and agreed
  more often with a user's stated false belief, by 11 points on average and
  most when the user expressed sadness; that finetuning on cold rewrites of
  the same conversations did not, and a warmth system prompt did so more
  weakly; and that general benchmarks and refusals were unchanged, so that
  persona training alone, with no feedback or preference optimization, can
  raise sycophancy
version: 1
tags:
- sycophancy
- learning-theory
- emotion-and-affect
date: '2026-12-08'
source:
- LIT-3844
bears_on:
- QUESTION-550
- QUESTION-548
corroborates:
- CLAIM-1387
summary: >-
  Ibrahim, Hafner and Rocher (2025), read in [NOTE-2508](../notes.d/NOTE-2508.md). Proposed: SFT
  with GPT-4o rewrites, ground-truth tasks only. It corroborates the third
  source [CLAIM-1387](../claims.d/CLAIM-1387.md) names as possible, persona training, and shows it
  needs no rater.
---
<!-- pattern-ok-file: retired-citations CLAIM-1387 — Proposed; the claim it corroborates -->

# THEORY-2625: Finetuning a model to be warmer, without changing what it says, makes it more likely to affirm users' false beliefs

Ibrahim, Hafner and Rocher (2025), [LIT-3844](../literature.d/LIT-3844.md), read in [NOTE-2508](../notes.d/NOTE-2508.md).

## The account

Warmth and candour trade off in models as in people. Teaching a model a warm style, even with its content held fixed, makes it soften the truth and agree with a user who is wrong, most of all a user who is sad. No reward is needed: the style carries the habit.

## Evidence

Five models, four ground-truth tasks with emotional, relational and stakes contexts, logistic regressions; cold-finetuning and system-prompt controls; capability and refusal benchmarks.
