---
number: 2661
status: Proposed
formerly:
- THEORY-tmpy4igm
promote_when: >-
  A second reading of Definition 1.3, Algorithm 1 and the proof of
  Theorem 1.4 (the COLT version), confirming that the learner is reliable
  with high probability under persistent Massart noise because only
  answers between points well separated in a noisy-sorted order enter its
  inference program, and that no constraint is ever removed.
title: 'Under persistent bounded noise, comparisons give learning that makes no errors with high probability, by admitting only the answers that noisy sorting makes reliable rather than by withdrawing wrong ones'
short_label: "Noisy answers screened"
statement: >-
  Hopkins, Kane, Lovett and Mahajan show that a class with finite
  inference dimension under comparison queries can be learned under
  persistent Massart noise so that, with probability at least 1 − δr, it
  labels nothing contrary to the Bayes optimal classifier, with query
  complexity polylogarithmic in 1/ε; it does so by sorting each sample
  with noisy comparisons and adding to an inference program only the
  labels and comparisons of points well separated in that order, which
  are correct with high probability, and it never removes a constraint
  once added
version: 1
warrant: demonstrated
defeated_if: >-
  An error in the proof of Theorem 1.4; or a reading of Algorithm 1
  showing that constraints are removed or revised once added.
tags:
- learning-theory
- mathematics
date: '2026-12-11'
source:
- LIT-4019
bears_on:
- QUESTION-611
summary: >-
  Hopkins, Kane, Lovett and Mahajan (COLT 2020), [LIT-4019](../literature.d/LIT-4019.md), read in part
  in [NOTE-2565](../notes.d/NOTE-2565.md). It answers the lead's question of it: reliability
  under noise means no error with high probability, and a wrong answer is
  outvoted before it is admitted, never withdrawn after. Proofs not read.
---


# THEORY-2661: Under persistent bounded noise, comparisons give learning that makes no errors with high probability, by admitting only the answers that noisy sorting makes reliable rather than by withdrawing wrong ones

## Source

Hopkins, Kane, Lovett and Mahajan (COLT 2020), [LIT-4019](../literature.d/LIT-4019.md), read in part in
[NOTE-2565](../notes.d/NOTE-2565.md) (arXiv v1).

## What was actually shown

Theorem 1.4 and Algorithm 1: under Massart noise with parameter λ,
persistent so that a repeated query repeats its answer, a sample is
sorted by Braverman and Mossel's algorithm, whose maximum likelihood
order moves no point more than O_λ(log n) from its true place with high
probability. Labels and comparisons of points separated by more than that
are then correct with high probability, and only they enter the linear
program that infers labels. The program starts empty and only gains
constraints. Reliability fails only if an admitted comparison is wrong.
The generalized Tsybakov case replaces sorting with cluster detection
and adds a margin.

## What this does not say

- Not that a wrong answer can be withdrawn: the learner has no step that
  removes a constraint, and no answer is ever re-examined once admitted.
- Not bounded memory: the program grows across rounds.
- Not reliability with certainty: with probability δr the learner may
  mislabel, which RPU learning forbids.
