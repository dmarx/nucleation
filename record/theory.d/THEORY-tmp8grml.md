---
status: Proposed
promote_when: >-
  A reading of the work confirms that Scargle and colleagues state the
  optimal piecewise-constant segmentation of a series has
  data-determined block widths under an additive fitness and a prior on
  the number of blocks, found exactly by dynamic programming. Whether
  the account is right is not asserted.
title: 'Bayesian Blocks finds the optimal partition of a series into blocks of data-determined width'
statement: >-
  Scargle and colleagues propose representing a sequential data series
  by a piecewise-constant model whose blocks have unequal widths set by
  the data, chosen to maximize a fitness that is additive over blocks
  with a prior penalizing the number of blocks, and give a
  dynamic-programming algorithm that finds the exact optimum over all
  partitions of N data cells in time of order N squared
version: 1
tags:
- probabilistic-modeling
- mathematical-statistics
- natural-sciences
date: '2026-12-05'
source:
- LIT-tmp1wvvb
corroborates:
- CLAIM-tmpp6cv9
summary: >-
  Scargle, Norris, Jackson and Chiang, Bayesian Block representations
  (2013). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmp1wvvb CLAIM-1611 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmp8grml: Bayesian Blocks finds the optimal partition of a series into blocks of data-determined width

Scargle, Norris, Jackson and Chiang (2013), The Astrophysical Journal 764(2), 167; arXiv 1207.5578 ([LIT-tmp1wvvb](../literature.d/LIT-tmp1wvvb.md)).

## The account, as expected

Scargle and colleagues propose representing a sequential data series by a
piecewise-constant model whose blocks have unequal widths set by the data,
chosen to maximize a fitness that is additive over blocks with a prior
penalizing the number of blocks, and give a dynamic-programming algorithm
that finds the exact optimum over all partitions of N data cells in time
of order N squared.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-tmpp6cv9](../claims.d/CLAIM-tmpp6cv9.md): a histogram-like representation whose
bin edges are set by the data and a declared fitness, and not fixed in
advance, is the irregular counterpart of [CLAIM-tmp3zm3u](../claims.d/CLAIM-tmp3zm3u.md), where even a
regular bin width moves with the sample size. Here the width varies across
the domain as well, so the granularity follows where the data change. It is
a worked instance of density-adaptive allocation for [LEAD-tmp0w1ma](../leads.d/LEAD-tmp0w1ma.md), and the
exchange (A8) carries it to the memory-schema thesis, [CLAIM-1611](../claims.d/CLAIM-1611.md), by
analogy only. No new claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The optimum is relative to the fitness function and the prior on the
number of blocks, which the analyst chooses (the prior is calibrated to a
false-positive rate for change points), so the method does not escape the
dependence on a declared objective; it makes that dependence explicit,
which is what the record's thesis expects. The exact algorithm is for
one-dimensional ordered data and fitness functions additive over blocks.
