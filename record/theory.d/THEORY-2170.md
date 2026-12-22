---
number: 2170
status: Active
formerly:
- THEORY-tmpcij35
title: 'One update step leaves a spiked weight bulk'
statement: >-
  Dandi, Pesce, Cui, Krzakala, Lu and Loureiro prove that after one
  maximal-update gradient step on Gaussian single-index data a two-layer
  network's first-layer weights are a random bulk plus a rank-one spike
  along the target, and give the resulting feature covariance's asymptotic
  spectrum, whose bulk widens and lengthens its tails beside outliers of
  order d from the feature means, and the exact test error of the
  ridge-fitted readout, a functional of the whole deterministic equivalent
promote_when: >-
  An independent reading or replication confirms, for the stated setting,
  the rank-one spike approximation of Lemma 3.1 and the deterministic
  equivalent of Theorem 4.6, and that the bulk spectrum and test error it
  gives match simulation as in Figures 1 and 2.
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: status
tags:
- learning-theory
- representation-learning
- mathematical-statistics
date: '2026-11-22'
source:
- LIT-2983
summary: >-
  Dandi and colleagues, [LIT-2983](../literature.d/LIT-2983.md), read in [NOTE-2258](../notes.d/NOTE-2258.md). The spike of one
  large gradient step is in the weights; in the features, learning shows
  chiefly as a reshaped bulk, with outliers from the means. Grounds
  [CLAIM-799](../claims.d/CLAIM-799.md)'s narrow point that the spiked picture of learned features is
  a theorem, and qualifies it ([ARG-166](../arguments.d/ARG-166.md)).
---
<!-- pattern-ok-file: retired-citations ARG-166 — Proposed or new; the claim this reading bears on and the argument for its support -->
<!-- pattern-ok-file: retired-citations CLAIM-775, CLAIM-832, THEORY-106, THEORY-2133, THEORY-813 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2170: One update step leaves a spiked weight bulk

## Source

Dandi, Pesce, Cui, Krzakala, Lu and Loureiro, "A Random Matrix Theory
Perspective on the Spectrum of Learned Features and Asymptotic
Generalization Capabilities", arXiv 2410.18938, [LIT-2983](../literature.d/LIT-2983.md), read in
[NOTE-2258](../notes.d/NOTE-2258.md).

## What was actually shown

- Lemma 3.1: for n0 = Ω(d^(1+ε)), W¹ = W⁰ + u(w⋆)ᵀ up to a term vanishing
  in operator norm; "the hidden layer weights after one GD step are
  approximately low rank".
- Theorem 4.6 and Corollary 4.7: a deterministic equivalent of the feature
  covariance's resolvent and the Stieltjes transform of its bulk.
- Theorem 4.8: the test error "is given by the following
  low-dimensional, deterministic formula".
- §5, Fig. 1: the bulk "is modified from the unspiked RF spectrum ...,
  displaying in particular a wider support and longer tails in this
  particular instance", beside "outlying eigenvalues of order Θ(d),
  arising from the means".

What could have failed: the deterministic equivalent could have
disagreed with simulation, or the bulk stayed at its random-features
shape with all the learning in outliers.

## What this does not say

- Not that the feature matrix is a spiked random matrix whose outliers set
  the error; the outliers are partly an artefact of the finite
  second-layer support ("spurious spikes"), and the error depends on the
  whole equivalent.
- Nothing beyond one step, Gaussian data and a single-index target.
- No threshold, detectability transition, criticality or dynamics.
- That heavier tails go with better generalization is cited as empirical
  and shown in one instance, not proved.

## Parallels

- [THEORY-813](THEORY-813.md): a parallel. Learned structure appears only off the kernel regime, after a maximal-update step, not in random features.
- [THEORY-106](THEORY-106.md): background. Its baseline is this random-features ridge model, the dashed initialization spectrum of Fig. 1; one maximal-update step turns it into a spiked random-features model whose bulk "is modified from the unspiked RF spectrum".
- [THEORY-2133](THEORY-2133.md): background. The step size η = Θ(d) is the maximal-update scaling, the regime in which [THEORY-2133](THEORY-2133.md) says features are learned; the one-step theorem, a rank-one spike along the target in the first-layer weights, is a concrete instance of what is learned there.
- [CLAIM-832](../claims.d/CLAIM-832.md): after one large step the feature covariance's bulk grows "longer tails", which the authors tie to earlier observations that heavier tails emerge after feature learning, shown "in this particular instance" only. Background, no relation (no page in the note).
- [CLAIM-775](../claims.d/CLAIM-775.md): background. At the maximal-update step size, η = Θ(d), the bulk is reshaped, against finitely many spikes at Moniri and colleagues' smaller steps ([LIT-3032](../literature.d/LIT-3032.md)): a parametrization allocating rates also sets the learned spectrum.
