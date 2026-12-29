---
number: 2634
status: Proposed
formerly:
- THEORY-tmpy9u7j
promote_when: >-
  A second reading of the work, or a rerun of its released data, confirms
  that by its saturation index 29 of 60 benchmarks score high or very
  high, that the index goes with age (directionally) and test-set size in
  its joint model, and that private test sets, output format and
  templating show no reliable association. Whether the index measures
  adaptive overfitting is not asserted.
title: 'Measured as score compression among top models, saturation of language-model benchmarks goes with their age and small test sets, not with private test data'
short_label: "Old benchmarks saturate"
statement: >-
  Akhtar, Reuel and colleagues score 60 text benchmarks for language
  models with an index of how closely the top five scores of one
  leaderboard snapshot cluster relative to a size-dependent standard
  error (n_eff = n^0.5); 29 score high or very high; the share saturated
  rises from 42.9% under 24 months to 54.5% over 60 months, a trend not
  significant alone; adoption proxies do not predict the index once age is
  controlled; in a joint Bayesian regression age and test-set size are the
  most consistent effects, while private test sets (4 benchmarks), output
  format and templating show none; expert curation goes with lower
  saturation at comparable ages
version: 1
warrant: empirical
defeated_if: >-
  A rerun of the released annotations and scores in which the age and
  test-size effects vanish, or a longitudinal index on leaderboard
  histories in which saturation does not rise with age
tags:
- philosophy-of-science
- mathematical-statistics
date: '2026-12-08'
source:
- LIT-3453
summary: >-
  Akhtar, Reuel and colleagues (2026), [LIT-3453](../literature.d/LIT-3453.md), read in [NOTE-2503](../notes.d/NOTE-2503.md).
  The account is theirs. Its outcome is lost resolution among top
  models, not loss to adaptive overfitting; the age effect is
  cross-sectional and weak; and the test-size effect is partly built into
  the index ([CASE-475](../cases.d/CASE-475.md)).
---
<!-- pattern-ok-file: retired-citations CLAIM-1749 — Proposed; the claim this account is not a test of -->

# THEORY-2634: Measured as score compression among top models, saturation of language-model benchmarks goes with their age and small test sets, not with private test data

## Source

Akhtar, Reuel and colleagues (2026), [LIT-3453](../literature.d/LIT-3453.md), read in [NOTE-2503](../notes.d/NOTE-2503.md).

## What was actually shown

A benchmark is called saturated when its top models cannot be told apart
statistically near the observed ceiling. The index is exp(−R²), with R
the top-five score spread over a standard error that uses n^α items,
α = 0.5. Across 60 benchmarks chosen from developer reports and
highly-cited papers and annotated for 14 properties, about half score high.
Older benchmarks score higher on average, a directional trend that is not
significant on its own; citation counts and report appearances add nothing
once age is controlled; public and private benchmarks do not differ;
closed and open formats do not differ; larger test sets go with lower
scores. The authors read the age effect as consistent with repeated
optimization compressing differences, "although our analysis does not
directly identify the causal mechanism".

## What this does not say

That benchmarks lose validity to adaptive overfitting. Score compression
among top models arises equally from overfitting, contamination, a
capability ceiling or coarse resolution, and no fresh evaluation of the
same models enters. The index falls with n at a fixed spread by
construction, so part of the test-size effect is the measure's, and a
5-point spread on 1,000 items, 3.4 nominal standard errors, scores 0.70,
"high" ([CASE-475](../cases.d/CASE-475.md)). Four private benchmarks cannot show that private
test sets do not protect. Age here is calendar time since release on one
snapshot, not a measured exposure, so the study is not the age-against-
exposure comparison the record's [CLAIM-1749](../claims.d/CLAIM-1749.md) calls for.
