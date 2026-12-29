---
number: 475
status: Active
formerly:
- CASE-tmp5in95
title: 'Checks on the published tables of the ImageNet re-collection, the Kaggle meta-analysis and the saturation index'
short_label: "Benchmark table checks"
statement: >-
  On the eight ImageNet rows of Recht and colleagues' Table 1 the gap
  between original and re-collected accuracy is flat in original accuracy
  (slope −0.007, about 11–12 points throughout), and their full-testbed
  fit implies a gap falling from 13.6 points at 60% to 10.3 at 90%; on
  CIFAR-10 it falls steeply (slope −0.73). Under Roelofs and colleagues'
  random-split null, the standard deviation of public minus private
  accuracy is 0.08–0.25 points in three of the four largest accuracy
  competitions and 0.9 in the fourth, so the one-point public
  overestimate in competition 3788 is about four standard deviations.
  Akhtar and colleagues' saturation index gives a 5-point top-five spread
  at 90% accuracy on 1,000 items 0.70 with α = 0.5 and about 0 with the
  nominal n, and falls with n at a fixed spread by construction
version: 1
standing: documented
kind: executed-study
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-08'
line:
- gamed-evaluators
reported_in:
- NOTE-2532
- NOTE-2482
- NOTE-2503
draws_on:
- THEORY-2420
- THEORY-2619
- THEORY-2634
summary: >-
  Run on 2026-12-08 for [LEAD-361](../leads.d/LEAD-361.md) by scratch/studies/lead-361/tables.py
  (tested by test_tables.py; output in results.json), CPU, numpy, under a
  second. Arithmetic on numbers typed in from the papers' tables and
  equations, as read in [NOTE-2532](../notes.d/NOTE-2532.md), [NOTE-2482](../notes.d/NOTE-2482.md) and [NOTE-2503](../notes.d/NOTE-2503.md);
  no data downloaded. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---

# CASE-475: Checks on the published tables of the ImageNet re-collection, the Kaggle meta-analysis and the saturation index

## What was run

`scratch/studies/lead-361/tables.py`, three checks, each meant to say how
far a published result separates capability gains from adaptive
overfitting or resolution loss.

1. **Recht et al. 2019 ([LIT-3447](../literature.d/LIT-3447.md)).** Ordinary least squares of the gap,
   original minus new top-1 accuracy, on original accuracy, for the rows
   of Table 1; and the gap implied by the published fits acc_new =
   1.11·acc_orig − 20.2 (ImageNet) and 1.69·acc_orig − 72.7 (CIFAR-10).
   Prototypical adaptive overfitting predicts a gap that grows with
   original accuracy.
2. **Roelofs et al. 2019 ([LIT-3494](../literature.d/LIT-3494.md)).** For the four largest accuracy
   competitions of Table 1, the sampling standard deviation of public
   minus private accuracy for a fixed submission whose errors are split at
   random, √(p(1 − p)(1/n_pub + 1/n_priv)), at p = 0.5 and 0.9.
3. **Akhtar et al. 2026 ([LIT-3453](../literature.d/LIT-3453.md)).** The saturation index of eqs. (1)–(4)
   for top scores 0.90 and 0.88 or 0.85, test sizes 100, 1,000 and 10,000,
   and α = 0.5 (the paper's default) or 1 (nominal n).

## What it found

| check | result |
|---|---|
| Recht, ImageNet, Table 1 rows | gap slope −0.007, intercept 12.0: flat |
| Recht, ImageNet, published fit | gap 13.6, 12.5, 11.4, 10.3 points at 60, 70, 80, 90% |
| Recht, CIFAR-10, Table 1 rows | gap slope −0.73: falling |
| Roelofs, null SD at p = 0.5 | 5275: 0.14; 3788: 0.25; 7634: 0.90; 7115: 0.08 points |
| Roelofs, 3788 | a one-point gap is 4.1 null SDs |
| Akhtar, spread 5 points, n = 1,000 | index 0.70 (α = 0.5), about 0 (α = 1) |
| Akhtar, spread 5 points, n = 100 / 10,000 | 0.89 / 0.32 (α = 0.5) |

## What it shows

- **Re-collection.** No ImageNet or CIFAR-10 model shows a growing gap, so
  leaderboard growth was capability, not accumulating adaptivity. On
  ImageNet the gap is nearly constant, and a constant gap is exactly what
  the authors say they cannot attribute: a uniform adaptivity penalty and
  a uniform distribution gap are not separated by a re-collected set.
- **i.i.d. private split.** Kaggle's design separates them, and the
  adaptivity gap it measures is real at large n (four null SDs) and small
  in size (about a point).
- **Saturation index.** The index is not the statistical
  indistinguishability its definition names: under α = 0.5 a spread of
  3.4 nominal standard errors scores "high", and at a fixed spread the
  index falls with n by construction, so part of the reported test-size
  effect belongs to the measure.

## What it cannot show

Anything beyond the published numbers. Table 1 of Recht and colleagues
lists eight ImageNet models of their testbed; the full testbed is in their
appendix and was not re-entered. Competition 7115's public size is printed
"53,0455" and read as 530,455. The Akhtar check uses the paper's formulas
on illustrative scores, not its benchmarks.
