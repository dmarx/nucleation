---
number: 2428
status: Proposed
formerly:
- THEORY-tmp7abpp
promote_when: >-
  A second reading of §§4.1–4.2, 5 and 6 with Figs. 2–4 confirming the
  one-step target, the §5 features, the reported comparisons, and that no
  accuracy of the regressor is reported in the main text or the
  supplementary material.
title: 'A predictor of one label''s immediate effect on test error, learned on other data, makes a greedy acquisition rule that transfers across binary tasks'
short_label: "Predicting label gains"
statement: >-
  Konyushkova, Sznitman and Fua show that a regressor trained by Monte-
  Carlo simulation on other data to predict the immediate drop in test
  error from labelling one candidate, given a few hand-chosen statistics
  of the classifier and the candidate, yields a greedy active-learning
  strategy that outperformed uncertainty sampling and, with some
  exceptions, a bandit meta-learner on binary tasks, including when
  trained only on synthetic 2D data; they do not report how accurately it
  predicts that drop
version: 1
warrant: empirical
defeated_if: >-
  A rerun of §5 in which the strategy trained on 2D synthetic data does no
  better than uncertainty sampling on the real cold-start tasks.
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
source:
- LIT-3452
bears_on:
- QUESTION-558
summary: >-
  Konyushkova et al. (2017), [LIT-3452](../literature.d/LIT-3452.md), read in [NOTE-2434](../notes.d/NOTE-2434.md).
  Empirical. Cited in the exchange on developmental active learning the
  owner pasted on 2026-12-04 as a precedent for learning a predictor of an
  acquisition's consequences rather than a policy; what it predicts is
  immediate and scalar on a fixed task.
---

# THEORY-2428: A predictor of one label's immediate effect on test error, learned on other data, makes a greedy acquisition rule that transfers across binary tasks

## Source

Konyushkova, K., Sznitman, R., & Fua, P. (2017). Learning active learning from data. NeurIPS 2017. arXiv:1703.03365. Read in [NOTE-2434](../notes.d/NOTE-2434.md).

## What was shown

That a learned surrogate for expected error reduction, used greedily, beats
uncertainty sampling across binary tasks, even when learned on synthetic
data.

## What it does not show

- How accurate the predictor is.
- Anything about consequences beyond the next label: later learnability, or
  a change in what is asked.
