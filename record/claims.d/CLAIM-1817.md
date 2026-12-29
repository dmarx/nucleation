---
number: 1817
status: Proposed
formerly:
- CLAIM-tmpw0ijy
title: 'A learner that prices every capability to within ε cannot merge histories whose prices differ by more than 2ε, and need keep no other distinction'
short_label: "Merge equal-priced pasts"
statement: >-
  If a learner's estimates of each capability's utility are functions of
  its retained representation and each is within ε of the true utility,
  then any two histories it represents alike have true utilities within
  2ε for every capability, and the bound is tight; the partition of
  histories by equal utilities is in general coarser than the partition by
  equal predictions of the questions reached, so a learner can be exact on
  every price while far from exact on the predictions, and the
  distinctions CLAIM-1580's accuracy requires, read as CLAIM-1579 reads
  it, are those that change a capability's price
role: thesis
warrant: demonstrated
defeated_if: >-
  A learner meeting the hypotheses that represents alike two histories
  whose true utilities for some capability differ by more than 2ε; or a
  showing that utility, as CLAIM-1575 defines it, separates every pair of
  histories that predictions of the questions reached separate, so that
  the two partitions coincide.
version: 1
tags:
- cognition
- information-theory
date: '2026-12-04'
line:
- learning-and-inquiry
- formal-apparatus
rests_on:
- CLAIM-1579
- CLAIM-1732
uses:
- TERM-185
bears_on:
- QUESTION-575
- QUESTION-558
summary: >-
  The assistant's, offered at the end of the filing of 2026-12-03 and
  accepted by the owner on 2026-12-04 ("file all of your ideas"). It joins
  A's 2ε bound ([CLAIM-1732](CLAIM-1732.md)) to the record's reading that low error in
  the owner's sense is low error in predicted utility ([CLAIM-1579](CLAIM-1579.md)). The
  triangle step is the same; the content is which partition it applies
  to. Checked with python3 -I. The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1579, CLAIM-1732, CLAIM-1762, CLAIM-1776 — Proposed or new; the premises and the entries it is set against -->

# CLAIM-1817: A learner that prices every capability to within ε cannot merge histories whose prices differ by more than 2ε, and need keep no other distinction

## The claim

Let the utility of capability c at history h be
π_c(h) = Σ_q P(q | h, do(c)) g_c(q), with g_c the capability's excess
readiness on question q ([CLAIM-1575](CLAIM-1575.md)). Suppose a learner's estimate
π̂_c(R(h)) is within ε of π_c(h) for every c and h. Then R(h) = R(h′)
implies |π_c(h) − π_c(h′)| ≤ 2ε, by the triangle inequality through the
common estimate. The bound is attained, as in [CLAIM-1732](CLAIM-1732.md).

## What makes it more than a restatement

The partition by equal prices is coarser than the partition by equal
predictions. Take three questions, with g_c = (1, 1, 0), and two histories
whose question distributions are (0.6, 0.2, 0.2) and (0.2, 0.6, 0.2).
Their predictions differ by 0.4 on a single-question test, but their
prices are equal. A learner that merges them and predicts (0.4, 0.4, 0.2)
is 0.2 off on the tests and exact on the price. (Checked with
`python3 -I` on 2026-12-04.) So A's weak version, which bounds conflation
by test predictions, asks more distinctions of the learner than
[CLAIM-1580](CLAIM-1580.md)'s intelligence, read through [CLAIM-1579](CLAIM-1579.md), needs. The
distinctions it does need are those whose conflation would misprice some
capability. That is [TERM-185](../terms.d/TERM-185.md)'s potential consequentiality, with the
outcomes that matter set to the prices of capabilities.

## What it does not say

- That prices are observable without the interventions that define them
  ([CLAIM-1762](CLAIM-1762.md)).
- That a learner exact on prices holds a causal model in A's strong
  sense. That would need a family separating over prices, not over tests
  ([CLAIM-1776](CLAIM-1776.md)).
