---
status: Proposed
promote_when: >-
  The regularizing effect of resetting a small fraction of a network's
  units during training (higher test accuracy with training accuracy no
  higher) is found again on another task or architecture, or in an animal
  study that manipulates adult neurogenesis and measures generalization.
  Whether neurogenesis is the brain's regularizer is not asked.
title: 'Turnover of a small fraction of a network''s units during training regularizes it, as dropout does'
statement: >-
  Tran and colleagues find that resetting the weights of a small random
  fraction of a convolutional network's hidden units during training, as a
  model of adult hippocampal neurogenesis, raises test accuracy on unseen
  data while lowering training accuracy, as well as dropout does, and argue
  that moderate turnover regularizes memory, too little leaving it to
  overfit and too much to forget
version: 1
warrant: empirical
defeated_if: >-
  A replication in which turnover at the tuned rate gives no gain in test
  accuracy over an identically initialized network without it, or a gain
  that comes with higher training accuracy, so that it is not
  regularization.
tags:
- neuroscience
- learning-theory
date: '2026-12-13'
source:
- LIT-tmp0ozha
bears_on:
- QUESTION-552
summary: >-
  Tran, Santoro, Liu, Josselyn, Richards and Frankland (PNAS 2022,
  [NOTE-tmp4gulr](../notes.d/NOTE-tmp4gulr.md)), read as a stand-in for Richards and Frankland 2017
  ([LIT-tmpprimi](../literature.d/LIT-tmpprimi.md)): forgetting by unit turnover as regularization, with an
  optimum between overfitting and forgetting. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---

# THEORY-tmpppus8: Turnover of a small fraction of a network's units during training regularizes it, as dropout does

## The account

New neurons "are naive and therefore do not encode any aspects of past
experience", and their integration reconfigures the network: a form of
noise injection. Modelled as the reset of a random subset of one hidden
layer's units, turnover raised CIFAR-10 test accuracy from 74.36% to
76.20% while the networks "sacrifice training accuracy in order to achieve
the previously observed higher test accuracy", matching dropout. The
authors' picture is an optimum: "low levels of neurogenesis may promote
overfitting (i.e., memorization or no forgetting), high levels of
neurogenesis may promote underfitting (i.e., forgetting)" (Discussion).

## Evidence

Twenty paired networks per condition on one dataset and architecture;
comparisons with dropout, weight decay and Gaussian noise; ablation and
targeting experiments ([NOTE-tmp4gulr](../notes.d/NOTE-tmp4gulr.md)).

## What it bears on

[QUESTION-552](../questions.d/QUESTION-552.md) only at a distance: a second benefit of forgetting, against
overfitting, and a caution that pruning aimed at low-importance units did
no better than random. For a record, an analogy.
