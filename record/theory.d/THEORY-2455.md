---
number: 2455
status: Proposed
formerly:
- THEORY-tmprajhg
promote_when: >-
  A second reading of arXiv:1003.3967v5 confirming Definitions 2–3 (p. 8),
  Theorem 5 with ℓ = k and α = 1 (p. 11), and Theorem 26 with its
  pointwise-modular clause (p. 33), as stated.
title: 'Diminishing expected returns given what has been observed make greedy acquisition provably near the best adaptive policy, and without them no efficient policy is'
short_label: "When greedy is near best"
statement: >-
  Golovin and Krause show that when a sequential acquisition objective has
  diminishing expected returns conditioned on what has been observed
  (adaptive submodularity) and nonnegative expected returns (adaptive
  monotonicity), with respect to a known prior over fixed item states, the
  greedy policy obtains at least 1−1/e of the expected value of the best
  adaptive policy with the same budget, and that without the property no
  polynomial-time policy can approximate the optimum to within
  O(|E|^(1−ε)) unless the polynomial hierarchy collapses, even for
  objectives linear in the items chosen
version: 1
warrant: demonstrated
defeated_if: >-
  An error in Theorem 5 or Theorem 26 as stated in arXiv v5: an adaptive
  monotone, adaptive submodular instance where greedy falls below 1−1/e of
  the best adaptive policy, or a polynomial algorithm approximating every
  instance without the property.
tags:
- operations-research
- learning-theory
date: '2026-12-04'
source:
- LIT-3466
bears_on:
- QUESTION-495
summary: >-
  Golovin and Krause (2011), [LIT-3466](../literature.d/LIT-3466.md), read in [NOTE-2437](../notes.d/NOTE-2437.md) from
  arXiv v5. Demonstrated. The deterministic case is classical
  submodularity; the adaptive results are the paper's own. It gives no
  condition under which a particular complementarity defeats greedy,
  against the description in the exchange on developmental active learning
  the owner pasted on 2026-12-04.
---

# THEORY-2455: Diminishing expected returns given what has been observed make greedy acquisition provably near the best adaptive policy, and without them no efficient policy is

## Source

Golovin, D., & Krause, A. (2011). Adaptive submodularity: theory and applications in active learning and stochastic optimization. Journal of Artificial Intelligence Research, 42, 427–486. arXiv:1003.3967 (v5, 2017). Read in [NOTE-2437](../notes.d/NOTE-2437.md).

## What was shown

Greedy guarantees against the optimal adaptive policy under adaptive
monotonicity and submodularity, and inapproximability without the property.

## What it does not show

- When a given non-submodular instance defeats greedy, or by how much.
- Anything about selections that change the states being learned about.
