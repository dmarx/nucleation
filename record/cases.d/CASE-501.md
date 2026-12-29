---
number: 501
status: Active
formerly:
- CASE-tmppc6z4
title: "Numeric check of Nissim and Stemmer's transfer theorem and of its use in Thresholdout's guarantee"
short_label: "Nissim-Stemmer check"
statement: >-
  The probability budget of Nissim and Stemmer's Lemma 3.5 closes at
  every one of 3600 (ε, δ) pairs tested, with the number of copies
  rounded up. Lemma 24's choice of ε and δ gives exactly accuracy τ and
  confidence β. Across Theorem 25's parameter range, its stated n =
  min{n0, n1} falls short of what the two routes of Lemma 24 cover only
  where n1 < n0, which needs B of 10⁵ or more, and then by at most 8.5%;
  a constant of 87 in place of 80 covers it. Theorem 8's side condition,
  which Lemma 24 omits, never decides the shortfall. Remark 3.2's δ gives
  a confidence 7 to 24% above β.
version: 1
standing: documented
kind: executed-study
tags:
- mathematical-statistics
- learning-theory
- privacy
date: '2026-12-09'
line:
- gamed-evaluators
- formal-apparatus
reported_in:
- NOTE-2556
bears_on:
- QUESTION-196
summary: >-
  Run on 2026-12-09 for [LEAD-362](../leads.d/LEAD-362.md) by scratch/studies/lead-362/transfer.py
  (tested by test_transfer.py, 9 tests; output in transfer_results.txt),
  CPU, numpy, under a second. Arithmetic on the formulas of Nissim and
  Stemmer's paper and of Lemma 24 and Theorem 25 of the NeurIPS paper, as
  read in [NOTE-2556](../notes.d/NOTE-2556.md) and [NOTE-2519](../notes.d/NOTE-2519.md), not a simulation. The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---

# CASE-501: Numeric check of Nissim and Stemmer's transfer theorem and of its use in Thresholdout's guarantee

## What was run

`scratch/studies/lead-362/transfer.py` computes:

1. The failure probabilities in the proof of Lemma 3.5 of Nissim and
   Stemmer (arXiv:1504.05800v1) at the theorem's minimum
   n = (2/ε²) ln(8/δ), with ℓ = ⌈ε/δ⌉ copies where the paper writes
   ℓ = ε/δ: no copy overfitting (needs ≤ ε/2), Hoeffding on the fresh
   sample (≤ ε/4), the exponential mechanism's loss (≤ ε/4), their sum
   (< 2ε, for Claim 3.4 at privacy 2ε), and the margin 10ε − ((ℓ + 1)δ
   + 8ε) that Claim 3.4 needs. Over ε from 10⁻⁵ to 1/13 and δ up to
   ε/(2 ln(2/ε)), above which the theorem says nothing; 60 × 60 points.
2. Remark 3.2's parameters, against Theorem 3.1.
3. Lemma 24's ε = τ/13, δ = βτ/(26 ln(26/τ)) against Theorem 8.
4. Theorem 25's stated condition, n ≥ min{n0, n1} with Lemma 24 at
   (τ/8, β/(2m)) and σ = τ/(96 ln(4m/β)), against what the routes cover:
   n0 by Corollary 7, or the n at which Lemma 23's ε reaches τ/13 together
   with Theorem 8's side condition n ≥ 2 ln(8/δ)/ε². Over τ from 10⁻⁴ to
   0.999, β from 10⁻⁹ to 0.999, B from 1 to 10¹², and m/B from 1 to 10¹².

## Result

- **Lemma 3.5.** Every condition holds at all 3600 points. At the
  smallest δ the terms approach ε/2, ε/8 and almost nothing, total
  0.625ε; the margin is between 0.73ε and ε.
- **Remark 3.2.** Its δ = αβ/(26 ln(12/α)) gives confidence
  β·ln(26/α)/ln(12/α): 1.24β at α = 0.5, 1.16β at 0.1, 1.11β at 0.01,
  1.07β at 10⁻⁴. Its n condition is sufficient.
- **Lemma 24's parameters.** 13ε = τ and (2δ/ε) ln(2/ε) = β, to rounding.
- **Theorem 25.** Where n0 ≤ n1 the stated condition is n0 and is
  covered. Where n1 < n0, which in the grid first happens at B = 10⁵, the
  route needs up to 8.5% more than n1 (worst at τ = β = 0.999,
  B = m = 10⁵; 3.6% at τ = β = 0.05, B = m = 10⁶). The constant that n1
  needs in place of 80 is at most 86.8 wherever n1 < n0. The side
  condition exceeds the privacy requirement only where n0 is smaller
  anyway (B = 1, small τ, β near 1).

## What it shows

That Nissim and Stemmer's proof budget closes as written, with ℓ
rounded, and that the only defect in Thresholdout's use of it is the
explicit constant of Lemma 24's n1, which matters in Theorem 25 only for
budgets of 10⁵ or more and is cured by 87; the O-form of the bound is
unaffected. It extends [CASE-474](CASE-474.md)'s finding that the constant 80
suffices only for τβ below about 10⁻¹⁴ by saying where, inside Theorem
25, that matters.

## What it does not show

It is arithmetic at grid points on the papers' formulas, not a proof
over all parameters, and it does not test the proofs' logic, which the
reading checked ([NOTE-2556](../notes.d/NOTE-2556.md)). It does not run Thresholdout.
