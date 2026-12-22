---
status: Proposed
promote_when: >-
  Another treatment of the same growing tree (a simulation or a fit over a
  realistic degree range) reports that kernels k^γ with γ a little below 1
  give degree distributions that cannot be told from a power law over that
  range. Not met by a restatement that cites this paper.
title: 'Near-linear attachment hides the power law'
statement: >-
  Krapivsky, Redner and Leyvraz report that for attachment kernels A_k = k^γ
  with 0.8 ≲ γ ≲ 1 the degree distribution of the growing tree depends only
  weakly on γ for 1 ≤ k ≤ 1000, so that over that range a power law cannot
  be told from a stretched exponential, and the shape of the distribution
  does not reveal whether the kernel is linear
version: 1
tags:
- network-science
- complex-systems
date: '2026-12-22'
source:
- LIT-2974
corroborates:
- CLAIM-803
summary: >-
  Krapivsky, Redner & Leyvraz (2000), [LIT-2974](../literature.d/LIT-2974.md), p. 2, read in [NOTE-2267](../notes.d/NOTE-2267.md).
  A second finding of the work beside [THEORY-2181](THEORY-2181.md), filed per finding
  ([ADR-tmpfindg](../decisions.d/ADR-tmpfindg.md)). The sharp edge: it is a remark on the solved model over
  a finite range, not a test on data, and it says nothing of mechanisms
  other than the attachment kernel.
---

# THEORY-tmplm7sa: Near-linear attachment hides the power law

## Source

Krapivsky, Redner and Leyvraz (2000), [LIT-2974](../literature.d/LIT-2974.md), p. 2, read in [NOTE-2267](../notes.d/NOTE-2267.md).

## What was actually shown

Solving the rate equations for a growing tree with kernel A_k = k^γ, the authors find a power law only at γ = 1 ([THEORY-2181](THEORY-2181.md)). They remark that for 0.8 ≲ γ ≲ 1 the distribution "depends weakly on γ for 1 ≤ k ≤ 1000", so that "it is difficult to discriminate between different γ's and even to distinguish a power law from a stretched exponential". The exact solution could have shown the sublinear cases separating visibly within that range; it did not.

## What this does not say

That empirical power laws are produced by sublinear attachment, or that no other test could tell the kernels apart. The authors' own fit of the largest degree's growth is a different test, about the cutoff, and is not held here.
