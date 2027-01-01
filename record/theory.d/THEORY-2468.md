---
number: 2468
status: Proposed
formerly:
- THEORY-tmpyf4tu
promote_when: >-
  A second reading of §4.1, §§5.1–5.3 (Fig. 3, Table 1, the Hexagon Tracks
  result) and Appendix A confirming the ALP definition, the comparisons
  with Random and the Oracle, the robustness to unfeasible tasks, and that
  no experiment contains a prerequisite whose practice yields no learning
  progress.
title: 'A teacher sampling a continuous environment space by absolute learning progress outperforms random sampling and resists unfeasible tasks, valuing regions only by present progress'
short_label: "Continuous-task teacher"
statement: >-
  Portelas, Colas, Hofmann and Oudeyer show that a teacher which samples
  procedurally generated environments from a continuous parameter space in
  proportion to the student's absolute learning progress (ALP-GMM, with
  20% random sampling) gives a Soft Actor-Critic walker higher final
  coverage than random sampling and, for default walkers and in a
  12-dimensional space, than a hand-built easy-to-hard curriculum that
  suffers forgetting, and loses less than other learning-progress teachers
  as unfeasible tasks are added; the teacher values regions only by
  present progress, and the work does not test a task that pays off only
  through later learning
version: 1
warrant: empirical
defeated_if: >-
  A rerun in which ALP-GMM does no better than random sampling on Stump
  Tracks for default and short walkers, or degrades as fast as the other
  teachers when unfeasible tracks are added.
tags:
- learning-theory
- learning-and-conditioning
date: '2026-12-04'
source:
- LIT-3493
bears_on:
- QUESTION-495
- QUESTION-397
summary: >-
  Portelas et al. (2020), [LIT-3493](../literature.d/LIT-3493.md), read in [NOTE-2439](../notes.d/NOTE-2439.md). Empirical.
  A comparator in the exchange on developmental active learning the owner
  pasted on 2026-12-04: it values regions by present progress only.
---

# THEORY-2468: A teacher sampling a continuous environment space by absolute learning progress outperforms random sampling and resists unfeasible tasks, valuing regions only by present progress

## Source

Portelas, R., Colas, C., Hofmann, K., & Oudeyer, P.-Y. (2020). Teacher algorithms for curriculum learning of deep RL in continuously parameterized environments. CoRL 2019, PMLR 100. arXiv:1910.07224. Read in [NOTE-2439](../notes.d/NOTE-2439.md).

## What was shown

The advantage of absolute-progress sampling over random sampling and over a
staged curriculum in two families of environments, and its robustness to
unfeasible regions.

## What it does not show

- That ALP maximizes final competence.
- Anything about a prerequisite that yields no progress while it is
  practised.
