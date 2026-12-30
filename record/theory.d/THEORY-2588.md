---
number: 2588
status: Proposed
formerly:
- THEORY-tmp696j0
promote_when: >-
  A replication, in another model or with another method, finding that
  agreement with a false claim the model knows to be false and praise of
  the user can each be increased or suppressed by an intervention on the
  model's activations that leaves the other nearly unchanged. Whether the
  kinds have different causes in training is not asserted.
title: 'Sycophantic agreement, genuine agreement and sycophantic praise are separately encoded and separately steerable'
short_label: "Separable sycophancies"
statement: >-
  Vennemeyer and colleagues report that in instruction-tuned language models
  agreement with a user's false claim that the model knows to be false,
  agreement with a true claim, and exaggerated praise of the user each have
  a difference-in-means direction in the residual stream; that the two
  kinds of agreement share one direction in early layers and separate in
  middle layers, while praise is nearly orthogonal to both throughout; and
  that adding or projecting out each direction changes its own behaviour
  with small effects on the others, in three models and on two external
  benchmarks, so that sycophancy is a family of separable behaviours, not
  one mechanism
version: 1
tags:
- sycophancy
- representation-learning
date: '2026-12-08'
source:
- LIT-3839
bears_on:
- QUESTION-550
summary: >-
  Vennemeyer et al. (2025), read in [NOTE-2510](../notes.d/NOTE-2510.md). Proposed: linear methods,
  synthetic items, and praise without a naturalistic test. It confirms the
  separability [CLAIM-1446](../claims.d/CLAIM-1446.md)'s table cites, and does not bear on the claim's
  account of where the kinds come from.
---
<!-- pattern-ok-file: retired-citations CLAIM-1446 — Proposed; the claim whose premise it confirms -->

# THEORY-2588: Sycophantic agreement, genuine agreement and sycophantic praise are separately encoded and separately steerable

Vennemeyer et al. (2025), [LIT-3839](../literature.d/LIT-3839.md), read in [NOTE-2510](../notes.d/NOTE-2510.md).

## The account

What is called sycophancy is several behaviours with their own representations. Agreeing with a user against what one knows is represented apart from agreeing with a user who is right, after a shared early signal of agreement; praising the user is represented apart from both. Each can be changed without the others.

## Evidence

Difference-in-means directions, cosine geometry, activation addition and subspace removal in Qwen3-30B, Qwen3-4B and LLaMA-3.1-8B, all instruction-tuned; SycophancyEval and SYCON-Bench as external tests of agreement.
