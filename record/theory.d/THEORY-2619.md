---
number: 2619
status: Proposed
formerly:
- THEORY-tmpqeje5
promote_when: >-
  A second reading of the work, or a rerun on MetaKaggle, confirms that
  in its Kaggle classification competitions public and private accuracy
  track each other closely, that gaps among top submissions stay near one
  percentage point or below, that at the finest level the gaps exceed an
  i.i.d.-split null in most of the largest competitions, and that the
  large outliers have small or non-i.i.d. splits. Whether reuse is as
  harmless outside Kaggle is not asserted.
title: 'In Kaggle competitions, where the private test split is i.i.d. with the reused public one, adaptive overfitting is small, often detectable but about a percentage point or less'
short_label: "Kaggle overfits slightly"
statement: >-
  Roelofs, Shankar, Recht, Fridovich-Keil, Hardt, Miller and Schmidt treat
  the private split of 120 Kaggle classification competitions, scored once
  and i.i.d. with the public split contestants saw all along, as a fresh
  evaluation of the submissions adapted to the public one; in the 34
  accuracy competitions private accuracy tracks public along the diagonal,
  gaps among the top tenth of submissions reach about one percentage
  point, and the public–private differences exceed what an idealized
  random-split null allows in most of the four largest competitions,
  while the competitions with large gaps have small or non-i.i.d. test
  splits; so test-set reuse produced detectable but small overfitting
version: 1
warrant: empirical
defeated_if: >-
  A reanalysis of the MetaKaggle submissions, or of another platform with
  i.i.d. hidden splits, finding public–private gaps of several points in
  well-run competitions with large test sets
tags:
- learning-theory
- mathematical-statistics
date: '2026-12-08'
source:
- LIT-3494
corroborates:
- CLAIM-1801
summary: >-
  Roelofs and colleagues (2019), [LIT-3494](../literature.d/LIT-3494.md), read in [NOTE-2482](../notes.d/NOTE-2482.md). The
  account is theirs, stated as the reading found it. It replaces, for the
  record's use, the expected reading [THEORY-2449](THEORY-2449.md), whose title says public
  and private scores agree within sampling noise in most competitions;
  the paper finds the gaps small but, at the finest level, usually larger
  than noise. Which entry the record holds is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2449 — Proposed; the expected reading this account restates -->

# THEORY-2619: In Kaggle competitions, where the private test split is i.i.d. with the reused public one, adaptive overfitting is small, often detectable but about a percentage point or less

## Source

Roelofs, Shankar, Recht, Fridovich-Keil, Hardt, Miller and Schmidt
(2019), [LIT-3494](../literature.d/LIT-3494.md), read in [NOTE-2482](../notes.d/NOTE-2482.md).

## What was actually shown

From MetaKaggle, every pre-deadline submission's public and private scores
in classification competitions with at least 1,000 submissions. At three
levels for the 34 accuracy competitions: all submissions lie along y = x
but for one non-i.i.d. competition; the top tenth deviate by about one
point in two of the four largest, one of them with the public score above
the private; and per-submission p-values under a random-split null are
skewed small in most of the four largest, the top tenth most. The five
competitions in the tail of the mean public–private difference have a
non-i.i.d. split or effectively tiny test sets. AUC, MAP@K and log-loss
competitions look alike, without uncertainty estimates. Under the null,
the roughly one-point gap in competition 3788 is about four standard
deviations ([CASE-475](../cases.d/CASE-475.md)).

What could have come out otherwise: a plateau of private scores while
public scores kept rising, the signature of overfitting the authors looked
for, and did not find.

## What this does not say

That benchmark reuse in a research field is harmless: a Kaggle competition
runs weeks or months under a fixed access regime, while a field reuses a
test set for years and passes results on through papers and code. It
does not say overfitting is absent; at large n it is measurable. It
separates adaptive overfitting from capability gain only because the
private split is i.i.d. with the public one; a re-collected test set, as in
[LIT-3447](../literature.d/LIT-3447.md), cannot do the same for a constant offset.
