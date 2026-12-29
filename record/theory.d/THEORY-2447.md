---
number: 2447
status: Proposed
formerly:
- THEORY-tmpigkf5
promote_when: >-
  A second reading of §3 (Theorem 1 and its proof, with footnote 1), §4.1
  (Theorem 2) and §7 (Figure 4) confirming the identity of total EIG with
  I(θ; h_T) under a fixed prior and likelihood, that sPCE is a lower bound
  tightening as L grows, and that the two-step example's learned first
  design beats the exact myopic policy on total EIG.
title: 'Total information gain of an adaptive experiment is a function of the design policy, so a policy trained before the experiment can be non-myopic'
short_label: "Non-myopic experiments"
statement: >-
  Foster, Ivanova, Malik and Rainforth show that the total expected
  information gain of a T-step adaptive Bayesian experiment, taken as a
  function of a design policy on the history, equals the mutual
  information between the parameters and the full history, so that a
  policy trained before the experiment on a contrastive lower bound of it,
  under a fixed model and prior, can choose a first design worse in
  isolation for a larger total, as their two-step example shows against
  the exact myopic policy; the optimal policy depends on the history only
  through the posterior
version: 1
warrant: empirical
defeated_if: >-
  An error in Theorem 1 or in the permutation argument of Theorem 3; or a
  rerun of the two-step example in which the learned first design does no
  better in total than the exact myopic one.
tags:
- probabilistic-modeling
- operations-research
date: '2026-12-04'
source:
- LIT-3509
bears_on:
- QUESTION-495
summary: >-
  Foster et al. (2021), [LIT-3509](../literature.d/LIT-3509.md), read in [NOTE-2447](../notes.d/NOTE-2447.md). Empirical:
  one identity and a permutation result, with experiments. Its lookahead
  is over the posterior of a learner whose model and update rule are
  fixed, which bears on how much the sequential problem of the exchange on
  developmental active learning the owner pasted on 2026-12-04 adds beyond
  belief states.
---

# THEORY-2447: Total information gain of an adaptive experiment is a function of the design policy, so a policy trained before the experiment can be non-myopic

## Source

Foster, A., Ivanova, D. R., Malik, I., & Rainforth, T. (2021). Deep adaptive design: amortizing sequential Bayesian experimental design. ICML, PMLR 139. arXiv:2103.02438. Read in [NOTE-2447](../notes.d/NOTE-2447.md).

## What was shown

That total EIG is a policy-level objective, and that policies trained on it
beat myopic and static baselines in three experiments. In one, the advantage
is plainly non-myopic.

## What it does not show

- That the gains elsewhere come from non-myopia rather than from the
  baselines' posterior approximations.
- Anything about acquisitions that change how later data are used. The
  learner's model and its update rule are fixed.
