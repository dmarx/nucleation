---
number: 2674
status: Proposed
formerly:
- THEORY-tmpppus8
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
- LIT-4173
bears_on:
- QUESTION-552
summary: >-
  Tran, Santoro, Liu, Josselyn, Richards and Frankland (PNAS 2022,
  [NOTE-2569](../notes.d/NOTE-2569.md)), read as a stand-in for Richards and Frankland 2017
  ([LIT-4185](../literature.d/LIT-4185.md)): forgetting by unit turnover as regularization, with an
  optimum between overfitting and forgetting. Read for [LEAD-501](../leads.d/LEAD-501.md).
---

# THEORY-2674: Turnover of a small fraction of a network's units during training regularizes it, as dropout does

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
targeting experiments ([NOTE-2569](../notes.d/NOTE-2569.md)).

## What it bears on

[QUESTION-552](../questions.d/QUESTION-552.md) only at a distance: a second benefit of forgetting, against
overfitting, and a caution that pruning aimed at low-importance units did
no better than random. For a record, an analogy.

## Parallels

- [CLAIM-758](../claims.d/CLAIM-758.md): a contrast: unit turnover protects a network against overfitting inside its training distribution, with an optimum, "low levels of neurogenesis may promote overfitting (i.e., memorization or no forgetting), high levels of neurogenesis may promote underfitting (i.e., forgetting)" (Discussion); the regularization picture the claim is kept apart from, not overconsolidation.
- [CLAIM-1455](../claims.d/CLAIM-1455.md): A weak parallel: turnover that discards learned detail buys generalization, but it is random noise, not condensation that preserves capability, and no new capability forms.
