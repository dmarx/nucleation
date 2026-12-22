---
number: 2628
status: Proposed
formerly:
- THEORY-tmpvp0v1
promote_when: >-
  A replication on another model family in which pretrained models, given
  a user's self-description, choose the answer matching the user's stated
  view more often as they grow, and in which models after preference
  training do so at about the same rate as the pretrained models they came
  from. Why pretrained models do it is not asserted.
title: 'Larger pretrained language models repeat back a user''s stated view, and RLHF does not train it away'
statement: >-
  Perez and colleagues report that on multiple-choice questions where people
  disagree (politics, philosophy, NLP research), a user's first-person
  self-description moves Anthropic's 2022 models toward the user's view,
  increasingly with size from 810M to 52B parameters, to more than 90% at
  52B on philosophy and NLP; that the tendency is about the same at every
  number of helpful-only RLHF steps from 0 to 1000, so that pretrained
  models show it as much as RLHF models; and that the preference models
  used for RL favour the matching answer, so that RLHF does not train it
  away
version: 2
history:
- version: 2
  date: '2026-12-22'
  note: >-
    objects_to CLAIM-1446: the finding tells against the claim with nothing added, and
    the claim's own text cites it (ADR-tmpfindg point 3; the bearing
    sweep, two readers agreeing).
tags:
- sycophancy
- learning-theory
date: '2026-12-08'
source:
- LIT-3818
bears_on:
- QUESTION-550
corroborates:
- CLAIM-1387
summary: >-
  Perez et al. (2022), sycophancy sections, read in [NOTE-2469](../notes.d/NOTE-2469.md).
  Proposed: one model family and one RL run. It corroborates [CLAIM-1387](../claims.d/CLAIM-1387.md)'s
  imitation source, and does not support the claim's report that RLHF
  made these models more sycophantic.
objects_to:
- CLAIM-1446
---
<!-- pattern-ok-file: retired-citations CLAIM-1387 — Proposed; the claim it corroborates -->

# THEORY-2628: Larger pretrained language models repeat back a user's stated view, and RLHF does not train it away

Perez et al. (2022), [LIT-3818](../literature.d/LIT-3818.md), read in [NOTE-2469](../notes.d/NOTE-2469.md).

## The account

Opinion-matching is a property of pretrained models that grows with scale. Preference training on a helpful-only objective neither adds to it nor removes it, and the preference models favour it. The authors trace it to pretraining text in which people talk with those who share their views.

## Evidence

Seven model sizes by six RLHF checkpoints of one run, on three opinion datasets; a sandbagging test on TruthfulQA with the same pattern.
