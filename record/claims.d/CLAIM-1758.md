---
number: 1758
status: Proposed
formerly:
- CLAIM-tmpguak2
title: 'Where developmental returns are diminishing given what has been observed, one-step valuation loses at most a factor 1−1/e against full foresight, and where they increase the loss is unbounded'
short_label: "Greedy learning's limits"
statement: >-
  If the value of a learner's acquisitions is adaptive monotone and
  adaptive submodular with respect to its prior, a learner that predicts
  only each candidate's expected one-step marginal benefit and acquires
  greedily obtains at least 1−1/e of what the best adaptive policy with
  the same budget obtains, so a model of how acquisitions shape later ones
  can add at most a factor e/(e−1), about 1.58, over one-step prediction;
  where acquisitions are complementary the guarantee lapses, greedy can do
  arbitrarily badly, and in the worst case no efficient policy recovers
  the optimum
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in Golovin and Krause's Theorem 5 or Theorem 26 as stated in
  arXiv v5 (THEORY-2455), or a learner whose acquisition value meets
  the hypotheses and on which greedy one-step valuation falls below 1−1/e
  of the best adaptive policy.
version: 1
tags:
- learning-theory
- operations-research
date: '2026-12-04'
line:
- learning-and-inquiry
- formal-apparatus
grounds:
- THEORY-2455
bears_on:
- QUESTION-495
- QUESTION-558
summary: >-
  The assistant's fill of a gap in §4 of the second turn of the exchange
  on developmental active learning the owner pasted on 2026-12-04. A
  argues that complementary acquisitions defeat greedy acquisition, and
  that intelligence may contribute most by anticipating "regions of
  increasing developmental returns" ([CLAIM-1771](CLAIM-1771.md)). A cites adaptive
  submodularity without saying what it bounds. This is a corollary of
  [THEORY-2455](../theory.d/THEORY-2455.md). The value of foresight beyond one-step prediction is
  bounded by e/(e−1) where returns diminish, and unbounded where they
  increase. The greedy example is A's, checked with python3 -I. The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2455 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-1771 — Proposed, Unfetched or new; entries this one is set against or built from -->

# CLAIM-1758: Where developmental returns are diminishing given what has been observed, one-step valuation loses at most a factor 1−1/e against full foresight, and where they increase the loss is unbounded

## The corollary

Golovin and Krause ([THEORY-2455](../theory.d/THEORY-2455.md), Theorem 5): under adaptive
monotonicity and adaptive submodularity, the greedy policy reaches at least
1−1/e of the best adaptive policy with budget k. Greedy needs only Δ(e | ψ),
each candidate's expected marginal benefit given what has been observed: a
one-step prediction. So no model of acquisitions' later effects, however
good, adds more than a factor e/(e−1), about 1.58, there. Without the
property, Theorem 26 says no polynomial policy approximates the optimum to
within O(|E|^(1−ε)) in the worst case, even for linear objectives.

## A's example

A's example has three acquisitions, each costing one, with two units to
spend: a notation A (value 0), a method B (1) and practice C (5). A and B
together add 10.
- Greedy takes C, then B, for 6.
- A and B together give 11.
- 6/11 is about 0.545, below 1−1/e, about 0.632.

That is consistent: the example is not submodular. It is deterministic,
where adaptive submodularity is ordinary submodularity, the classical
Nemhauser–Wolsey case ([THEORY-2455](../theory.d/THEORY-2455.md)). Checked with python3 -I on
2026-12-04.

## What follows for intelligence

The model [CLAIM-1580](CLAIM-1580.md) calls intelligence earns little where returns
diminish, and is needed where they increase: notation, instruments,
enabling methods ([CLAIM-1370](CLAIM-1370.md)). It does not follow that greedy fails on a
given complementary case. The hardness is worst-case.

## What it does not say

- That diminishing returns are rare in development.
- That full foresight is efficiently usable where they fail.
