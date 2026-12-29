---
number: 2001
status: Proposed
formerly:
- CLAIM-tmp54sd0
title: "Thresholdout's second branch stands: Nissim and Stemmer's transfer holds as Dwork and colleagues use it, with one constant of Lemma 24 short"
short_label: "Nissim-Stemmer holds"
statement: >-
  Nissim and Stemmer's transfer theorem, on which the second branch of
  Thresholdout's guarantee rests (Lemma 24's n1 and the √B term of
  Theorem 25 in the NeurIPS paper), holds as Dwork and colleagues use it.
  Their Theorem 8 has its constants: accuracy 13ε, n ≥ 2 ln(8/δ)/ε², and
  confidence (2δ/ε) ln(2/ε). Its proof holds step by step and carries
  over from predicates, for which it is proved, to functions into [0, 1],
  for which Theorem 8 states it. Lemma 24's ε = τ/13 and
  δ = βτ/(26 ln(26/τ)) give exactly accuracy τ and confidence β, and each
  query is a post-processing of Thresholdout's private transcript. The
  one defect is Lemma 24's explicit n1: it omits Theorem 8's side
  condition, which never decides Theorem 25's condition, and its constant
  80 falls short of what the route needs by up to 8.5% where n1 < n0,
  which in Theorem 25 needs a budget B of 10⁵ or more; 87 covers it. The
  O-form of Theorem 25's bound is unaffected
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in Nissim and Stemmer's Lemma 3.3, Claim 3.4 or Lemma 3.5, or
  in their extension to functions into [0, 1], that the proof's slack does
  not absorb; or a misreading of Lemma 23 or Lemma 24 such that the route
  through Theorem 8 needs more samples than the privacy requirement and
  side condition computed here, by more than a constant factor
tags:
- mathematical-statistics
- learning-theory
- privacy
date: '2026-12-09'
line:
- gamed-evaluators
- formal-apparatus
bears_on:
- QUESTION-196
complements:
- CLAIM-1968
grounds:
- THEORY-2654
- CASE-501
summary: >-
  From [LEAD-362](../leads.d/LEAD-362.md)'s reading of Nissim and Stemmer on 2026-12-09
  ([NOTE-2556](../notes.d/NOTE-2556.md)) and its numeric check ([CASE-501](../cases.d/CASE-501.md)): the transfer
  theorem [CLAIM-1968](CLAIM-1968.md) took as stated is checked, and the second branch of
  Thresholdout's guarantee with it. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1968, CLAIM-1970 — Proposed; the claim this one completes, the reading it rests on, and a claim named in prose -->

# CLAIM-2001: Thresholdout's second branch stands: Nissim and Stemmer's transfer holds as Dwork and colleagues use it, with one constant of Lemma 24 short

## The claim

Thresholdout's guarantee (Theorem 25 of the NeurIPS paper, [NOTE-2519](../notes.d/NOTE-2519.md))
needs each holdout mean to lie within τ/8 of its true mean, which Lemma
24 gives by two routes: pure privacy through Corollary 7 (n0, linear in
B), and approximate privacy through Nissim and Stemmer's theorem, their
Theorem 8 (n1, in √B). [CLAIM-1968](CLAIM-1968.md) checked everything but the second
route's source, which it took as stated. That source is now read
([NOTE-2556](../notes.d/NOTE-2556.md)) and holds.

1. **The statement.** Theorem 8 is Nissim and Stemmer's Theorem 3.1
   (arXiv:1504.05800v1, the only version with content), constant for
   constant. The NeurIPS paper states it for functions into [0, 1], the
   paper for predicates; each step of the proof carries over, as
   [NOTE-2556](../notes.d/NOTE-2556.md) shows. Its v2 prints "≥ 13ε" where the source has
   "> 13ε"; the proof covers both.
2. **The proof.** The expectation bound, its weak form and the
   amplification (Lemma 3.3, Claim 3.4, Lemma 3.5) were checked line by
   line, and the lower tail follows by post-processing. Three unstated
   conditions (an integer number of copies, δ small beside ε, ε ≤ 1.25)
   hold wherever the bound says anything, and the probability budget
   closes with the number of copies rounded up ([CASE-501](../cases.d/CASE-501.md)).
3. **The use.** Lemma 24 sets ε = τ/13 and δ = βτ/(26 ln(26/τ)), which
   give accuracy τ and confidence β exactly. The query is a
   post-processing of Thresholdout's transcript, private in the holdout
   by Lemma 23, with values in [0, 1]. The training set must not depend
   on the holdout, which Theorem 25's "any additional dataset" leaves
   implicit, as does the rest of its proof.
4. **The constant.** Lemma 24's n1 = 80√(B ln(1/(τβ)))/(τσ), "for
   sufficiently small β and τ", does not state Theorem 8's side condition
   n ≥ 2 ln(8/δ)/ε², and its 80 is short of the 13√(32 ln(2/δ)/ln(1/(τβ)))
   the route needs unless τβ is below about 10⁻¹⁴ ([CASE-474](../cases.d/CASE-474.md)). Inside
   Theorem 25 this matters only where n1 < n0, which needs B ≥ 10⁵ in the
   grid tested: there the stated n falls short of what either route
   covers by at most 8.5%, and a constant of 87 covers every point
   tested. The side condition never decides the outcome.

So the second branch stands: Theorem 25 holds with its O-form
n = O(ln(m/β)/τ²)·min{B, √(B ln(m/(τβ)))}, as [CLAIM-1968](CLAIM-1968.md) states it, and
its explicit condition holds as printed for B below 10⁵, and with 87 in
place of 80 throughout the range tested.

## What it does not say

- Not that Theorem 25 fails for large B at the printed constant; only
  that the written route does not reach it there.
- Not that the explicit constants hold beyond the grid tested
  (τ from 10⁻⁴ to 0.999, β from 10⁻⁹ to 0.999, B up to 10¹², m up to 10¹²
  times B); the O-form does not depend on the grid.
- Not that Nissim and Stemmer's many-query results (their section 5) or
  Remark 3.2 hold as printed; the first was not checked and the second's
  δ is misprinted, and Thresholdout uses neither.
- Nothing about the STOC paper's moment-method transfer ([CLAIM-1970](CLAIM-1970.md)),
  which this theorem does not repair.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.
