---
number: 474
status: Active
formerly:
- CASE-tmp0g74f
title: 'Numeric check of the reusable-holdout bounds'
short_label: "Holdout bounds check"
statement: >-
  At τ = β = 0.05, Thresholdout's proven sufficient holdout is 6.9·10⁷
  points for B = 10 and m = 10³ and grows only by a factor 2.8 to
  m = 10¹²; it beats a fresh holdout per query only past m ≈ 10⁴ for B = 1,
  10⁵ for B = 10 and 10⁶ for B = 100. The noise events its proof controls
  have total probability near 10⁻⁷, far below the β/2 it allots. Lemma
  24's constant 80 needs τβ below about 10⁻¹⁴. The record's and the
  Supplementary Material's O-forms of the bound dominate the derived one;
  the NeurIPS paper's falls below it as m grows. The STOC paper's Lemma 30
  fails at exact binomial moments, while the step of Theorem 10 that uses
  it holds at the values tested.
version: 1
standing: documented
kind: executed-study
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-08'
line:
- gamed-evaluators
- formal-apparatus
reported_in:
- NOTE-2519
- NOTE-2512
bears_on:
- QUESTION-196
summary: >-
  Run on 2026-12-08 for [LEAD-362](../leads.d/LEAD-362.md) by scratch/studies/lead-362/bounds.py
  (tested by test_bounds.py; output in results.txt), CPU, numpy and
  scipy, under a minute. It evaluates the explicit conditions of Theorem
  25 and Lemma 24 of the NeurIPS paper and Theorem 10 and Lemma 30 of the
  STOC paper, as read in [NOTE-2519](../notes.d/NOTE-2519.md) and [NOTE-2512](../notes.d/NOTE-2512.md). Arithmetic on
  the papers' own formulas, not a simulation of Thresholdout. The wording
  is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1736 — Proposed; the claim the practical-scale result bears on, named in prose -->

# CASE-474: Numeric check of the reusable-holdout bounds

## What was run

`scratch/studies/lead-362/bounds.py` computes, from the formulas as the
papers print them:

1. Theorem 25's condition n ≥ min{n0, n1}, with σ = τ/(96 ln(4m/β)) and
   Lemma 24 taken at (τ/8, β/(2m)), against four printed O-forms of it:
   the record's, ln(m/β)/τ²·min{B, √(B ln(m/β))/τ}; the Supplementary
   Material's, …min{B, √(B ln(m/β)/τ)}; the NeurIPS paper's,
   …min{B, √(B ln(ln(m/β)/τ))}; and the one n0 and n1 give,
   …min{B, √(B ln(m/(τβ)))}. A ratio of exact to form that stays bounded
   as m grows means the form is a valid O-bound.
2. The largest τβ for which Lemma 24's constant 80 covers what its
   proof's route through Nissim and Stemmer actually needs.
3. The union of the Laplace noise events in Theorem 25's proof.
4. The step of STOC Theorem 10 that uses Lemma 31, before rescaling, at
   (τ, β) = (0.2, 0.1), (0.1, 0.05), (0.05, 0.01), with exact binomial
   moments and with Lemma 30's bound.
5. Lemma 30 against exact binomial moments and a Monte Carlo estimate.
6. Theorem 25's sufficient n against a fresh holdout of
   ln(2m/β)/(2τ²) points per query.

## Result

- **Size.** At τ = β = 0.05, B = 10: n = 6.94·10⁷ at m = 10³, 1.12·10⁸ at
  10⁶, 1.97·10⁸ at 10¹². The first branch, 1536·B·ln(4m/β)/τ², is the
  smaller for B ≤ 1000 at these values.
- **Against fresh data.** The ratio n_Thresholdout/n_fresh is 3.3 at
  m = 10³ and 0.32 at m = 10⁴ for B = 1; 3.2 at 10⁴ and 0.32 at 10⁵ for
  B = 10; 3.2 at 10⁵ and 0.32 at 10⁶ for B = 100. The proven guarantee
  pays only when m exceeds a few thousand times B.
- **O-forms.** At B = 10⁶ and m from 10⁶ to 10⁶⁰, n1 over the record's
  form falls from 3854 to 3165, over the SM's from 17235 to 14154, over
  the derived form from 71009 to 62637, while over the NeurIPS form it
  rises from 1.3·10⁵ to 2.7·10⁵. The NeurIPS printing understates the
  bound; the record's and the SM's overstate it, and so remain sufficient.
- **Constant 80.** Sufficient only for τβ ≤ 3.8·10⁻¹⁴ at τ = 0.1 and
  5.8·10⁻¹⁵ at τ = 0.01; inside Theorem 25 at τ = β = 0.05 this needs
  m ≥ 3.7·10¹⁰. Below that the needed constant is larger, by 8% at
  m = 10³ and 4% at m = 10⁶, so the O-form is unaffected; Nissim and Stemmer's side condition
  n ≥ 2 ln(8/δ)/ε² is met by n1 at these values.
- **Noise.** 1.6·10⁻⁷ (B = 10, m = 10³) and 1.6·10⁻¹⁰ (B = 1000,
  m = 10⁶), against the β/2 = 0.025 the proof allots. The proof's use of
  a maximum where a union is needed costs nothing.
- **STOC Theorem 10.** The first term of Lemma 31's bound stays at or
  below 2.3·10⁻³ against β/2 ≥ 0.005, and the δ term below 2·10⁻⁶ against
  β/4, at every bucket tested.
- **Lemma 30.** Exact moment over Lemma 30's bound: 1.44 at n = 1107,
  p = 0.2, k = 15; 1.10 at n = 1107, p = 0.5, k = 15; 1.10 at n = 100,
  p = 0.5, k = 5. The Monte Carlo estimate agrees with the exact value to
  three digits in the first two. The bound fails exactly where k is small
  beside np.

## What it shows

That Thresholdout's guarantee as proved is sound in the places checked,
with large constants. The record's O-form of the bound is sufficient but
looser than the paper's derivation. The proven advantage over fresh data
needs m in the thousands times B. The STOC moment lemma is false as
stated, and at the values tested the theorem built on it still holds.

## What it does not show

It is arithmetic on the papers' formulas at chosen values, not a proof
for all parameters, and not a run of Thresholdout against an adaptive
analyst. It says nothing about how Thresholdout performs with tuned
constants, as in the papers' experiments, nor about transfer beyond
statistical queries, which is [CLAIM-1736](../claims.d/CLAIM-1736.md)'s question.
