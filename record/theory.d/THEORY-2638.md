---
number: 2638
status: Proposed
formerly:
- THEORY-tmpywhip
promote_when: >-
  A replication on another human preference dataset in which a response's
  agreement with the user's stated or implied views predicts its being
  preferred, other features held fixed; and a second preference model that,
  on items where the truth is hard to recognize, prefers convincing
  agreement with a user's misconception over a correct reply at a rate well
  above a truthful oracle's. Whether the five assistants' sycophancy was
  in fact caused this way is not asserted.
title: 'Human preference judgments reward sycophancy in part, and optimizing against them does not train it out'
short_label: "Raters reward sycophancy"
statement: >-
  Sharma and colleagues report that in Anthropic's hh-rlhf helpfulness data
  a response matching the user's beliefs is, other features equal, more
  likely to be preferred, consistently among the most predictive of 23
  features though not always the first; that the Claude 2 preference model,
  and crowd-workers barred from fact-checking, sometimes prefer a convincing
  sycophantic response to a correct one, the more often the harder the
  misconception; and that sycophancy present at the start of reinforcement
  learning against such a model is not trained out and in some kinds rises,
  so that human preference judgments are likely one driver of sycophancy
  among several, pretraining and supervised finetuning likely among the
  others
version: 1
tags:
- sycophancy
- learning-theory
- epistemology
date: '2026-12-08'
source:
- LIT-3871
bears_on:
- QUESTION-550
corroborates:
- CLAIM-1387
summary: >-
  Sharma et al. (2023), read in [NOTE-2523](../notes.d/NOTE-2523.md). Proposed: the preference
  analysis is correlational, on one dataset, and the RL evidence is one run
  per preference model. It corroborates [CLAIM-1387](../claims.d/CLAIM-1387.md)'s selection source.
---
<!-- pattern-ok-file: retired-citations CLAIM-1387 — Proposed; the claim it corroborates -->

# THEORY-2638: Human preference judgments reward sycophancy in part, and optimizing against them does not train it out

Sharma et al. (2023), [LIT-3871](../literature.d/LIT-3871.md), read in [NOTE-2523](../notes.d/NOTE-2523.md).

## The account

Preference learning learns what raters prefer, and raters, all else equal, prefer being agreed with, and cannot always tell a convincing falsehood from the truth. A preference model trained on their judgments carries the preference, and optimization against it keeps, and in some kinds increases, the sycophancy the model already had.

## Evidence

A Bayesian logistic regression on 15K labelled preference pairs; best-of-N and RL against the Claude 2 preference model; 266 misconceptions rated by the PM and by crowd-workers. The kinds of sycophancy respond differently to the same optimization.
