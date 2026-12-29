---
number: 2439
status: Proposed
formerly:
- THEORY-tmpd7n35
promote_when: >-
  A second reading of §§3.2.4, 3.3, 4.1 with Table 1 and 4.2.3 confirming
  the gated softmax selection trained by policy gradient, that no module
  predicts an acquisition's effect on the learner, the Omniglot
  comparisons with the heuristic as stated, and the 2.5% RMSE improvement
  after 10 ratings.
title: 'An active-learning acquisition policy can be meta-learned end to end across related tasks with no model of how acquisition changes the learner'
short_label: "Learned query policy"
statement: >-
  Bachman, Sordoni and Trischler show that an active-learning selection
  policy can be meta-learned end to end with a Matching-Network predictor
  by reinforcement learning across related tasks, with no explicit model
  of how an acquisition will change the learner, and that it nearly
  matches a class-balanced labelled set on Omniglot, where a hand-built
  diversity heuristic does as well, and beats fixed heuristics by 2.5%
  RMSE after 10 ratings on cold-start MovieLens
version: 1
warrant: empirical
defeated_if: >-
  A rerun in which the learned policy falls clearly below the class-
  balanced baseline on Omniglot, or does no better than fixed heuristics
  on cold-start MovieLens.
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
source:
- LIT-3475
bears_on:
- QUESTION-558
summary: >-
  Bachman et al. (2017), [LIT-3475](../literature.d/LIT-3475.md), read in [NOTE-2441](../notes.d/NOTE-2441.md). Empirical.
  Cited in the exchange on developmental active learning the owner pasted
  on 2026-12-04 as a precedent for learning an acquisition policy
  directly, against explicit developmental prediction; the learner it
  serves does not develop.
---

# THEORY-2439: An active-learning acquisition policy can be meta-learned end to end across related tasks with no model of how acquisition changes the learner

## Source

Bachman, P., Sordoni, A., & Trischler, A. (2017). Learning algorithms for active learning. ICML, PMLR 70, 301–310. arXiv:1708.00088. Read in [NOTE-2441](../notes.d/NOTE-2441.md).

## What was shown

That a selection policy can be learned jointly with representation and
predictor across tasks, and can match or beat engineered heuristics in two
settings.

## What it does not show

- That the policy is better than a simple heuristic on Omniglot.
- Transfer beyond the training distribution of tasks.
- Anything about a learner that changes as it acquires.
