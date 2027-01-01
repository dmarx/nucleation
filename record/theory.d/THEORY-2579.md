---
number: 2579
status: Proposed
formerly:
- THEORY-tmp2gt7o
promote_when: >-
  A second reading of the work, or of its released data, confirms that it
  reports the three trajectory clusters with their sizes, early
  near-ceiling values in the saturation cluster, and a heavy-tailed use of
  datasets. Whether the shapes reflect capability, interest or ceilings
  is not asserted.
title: 'State-of-the-art curves across 3,765 vision and language benchmarks fall into continuous growth, early saturation and late bursts, and benchmark use is heavy-tailed'
short_label: "Benchmark curve shapes"
statement: >-
  Ott, Barbosa-Silva, Blagec, Brauner and Samwald curate 3,765
  computer-vision and NLP benchmarks from Papers With Code and cluster
  1,079 state-of-the-art trajectories of 654 benchmarks into continuous
  growth (460), saturation or stagnation with near-ceiling values early
  (378) and stagnation followed by a burst (241); they map relative
  improvements and yearly lifecycles by task, and find that about a fifth
  of the datasets first used in 2018 account for half the papers using
  them
version: 1
warrant: empirical
defeated_if: >-
  A re-analysis of the released trajectories with the stated clustering
  that does not recover the three shapes, or a fuller results source
  (Papers With Code covers about a third of SOTA results) whose
  trajectories cluster otherwise
tags:
- philosophy-of-science
- learning-theory
date: '2026-12-08'
source:
- LIT-3443
summary: >-
  Ott and colleagues (2022), [LIT-3443](../literature.d/LIT-3443.md), read in [NOTE-2495](../notes.d/NOTE-2495.md). The account
  is theirs. It describes shapes; the authors name technological
  stagnation, waning research intensity and a reached ceiling as causes
  of a plateau and do not tell them apart, and the study has no fresh
  evaluation to separate capability gains from adaptive overfitting.
---

# THEORY-2579: State-of-the-art curves across 3,765 vision and language benchmarks fall into continuous growth, early saturation and late bursts, and benchmark use is heavy-tailed

## Source

Ott, Barbosa-Silva, Blagec, Brauner and Samwald (2022), [LIT-3443](../literature.d/LIT-3443.md), read in
[NOTE-2495](../notes.d/NOTE-2495.md).

## What was actually shown

From the Papers With Code export of July 2022, curated into a task and
metric ontology, SOTA trajectories with at least five entries over a year
were min–max normalized and clustered by self-organizing maps: 460
growing, 378 saturating early, 241 bursting after stagnation. Relative
improvements, each step as a share of the trajectory's own observed gain,
are mapped by task and year, and each benchmark is classed each year as
new, reporting SOTA, reporting none, or disbanded. Dataset use is
concentrated: the top 22% of NLP and 21% of vision datasets first used in
2018 are used by as many papers as the rest. A sample of citing papers
puts the source's coverage of SOTA results at about a third.

## What this does not say

Why a curve flattened. The authors list three causes (technical
stagnation, falling research interest, a reached ceiling) and assign none.
Nothing in the study tells capability gains from adaptive overfitting: no
fresh test set, private split or exposure measure enters, and the
normalization by a trajectory's own range makes a benchmark with a narrow
observed range look as saturated as one at a true ceiling. The record's
[LEAD-361](../leads.d/LEAD-361.md) can use the released trajectories as a reconstruction source,
not as evidence on depreciation.
