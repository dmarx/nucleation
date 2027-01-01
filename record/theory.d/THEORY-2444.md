---
number: 2444
status: Proposed
formerly:
- THEORY-tmpgvloq
promote_when: >-
  A second reading, preferably of the TNNLS 2020 version, confirming the
  per-task absolute-slope signal and the heuristic teacher (§3, Apps.
  A–B), the comparisons with the manual curriculum and the failure of
  last-task-only training (§4.1.1, §4.2.1, Fig. 8), uniform sampling's
  competitiveness in 2D and the importance of the absolute value (§4.1.3,
  §6).
title: 'A teacher that picks subtasks by the student''s absolute learning progress on each can match hand-designed curricula'
short_label: "Progress picks subtasks"
statement: >-
  Matiisen, Oliver, Cohen and Schulman show that a teacher choosing among
  predefined subtasks by the absolute slope of the student's learning
  curve on each, using non-stationary bandit heuristics in place of the
  POMDP they formulate, matched or beat hand-designed curricula on LSTM
  decimal addition and five-step Minecraft navigation, where training on
  the final task alone made no progress, while uniform sampling was
  competitive on 2D addition and taking the absolute value, to revisit
  forgotten tasks, mattered most
version: 1
warrant: empirical
defeated_if: >-
  A rerun in which the absolute-progress teacher does clearly worse than
  uniform sampling on 1D addition or Minecraft, or in which the absolute
  value makes no difference.
tags:
- learning-theory
- learning-and-conditioning
date: '2026-12-04'
source:
- LIT-3469
bears_on:
- QUESTION-495
summary: >-
  Matiisen et al. (2020), [LIT-3469](../literature.d/LIT-3469.md), read in [NOTE-2436](../notes.d/NOTE-2436.md) from the
  arXiv preprint. Empirical, three seeds. A comparator in the exchange on
  developmental active learning the owner pasted on 2026-12-04: each task
  is credited only with its own present progress.
---

# THEORY-2444: A teacher that picks subtasks by the student's absolute learning progress on each can match hand-designed curricula

## Source

Matiisen, T., Oliver, A., Cohen, T., & Schulman, J. (2020). Teacher–student curriculum learning. IEEE Transactions on Neural Networks and Learning Systems, 31(9), 3732–3740. doi:10.1109/TNNLS.2019.2934906. arXiv:1707.00183. Read in [NOTE-2436](../notes.d/NOTE-2436.md).

## What was shown

That an absolute-progress teacher matches or beats manual curricula on two
tasks, with uniform sampling competitive on a third.

## What it does not show

- That the heuristics approximate the stated POMDP.
- Anything about a subtask whose value appears only through later learning.
