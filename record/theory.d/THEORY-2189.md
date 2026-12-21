---
number: 2189
status: Proposed
formerly:
- THEORY-tmpwn1xp
title: 'CNN representations have low intrinsic dimension'
statement: >-
  Ansuini, Laio, Macke and Zoccolan find that in trained image CNNs the
  TwoNN intrinsic dimension of a layer's representations is orders of
  magnitude below the layer's width, rises over the early layers and falls
  to about 12 to 25 in the last hidden layer, and is one to two orders below
  a 90 per cent variance PCA count, and that across architectures, not
  across seeds, its last-layer value correlates with test accuracy
promote_when: >-
  An independent study, with an intrinsic-dimension estimator other than
  TwoNN or with TwoNN on other image networks, reproduces the rise-then-fall
  profile and the gap to a linear PCA count, and finds the last-layer
  intrinsic dimension correlating with accuracy across architectures.
version: 1
tags:
- representation-learning
- mathematical-statistics
date: '2026-11-22'
source:
- LIT-2998
summary: >-
  Ansuini and colleagues, [LIT-2998](../literature.d/LIT-2998.md), read in [NOTE-2278](../notes.d/NOTE-2278.md). Representations
  of trained CNNs lie near curved low-dimensional manifolds: a nonlinear
  estimate of their dimension is far below width and below a linear PCA
  count, which does not tell trained from random networks apart. [TERM-136](../terms.d/TERM-136.md)
  takes its intrinsic sense from this reading.
---
<!-- pattern-ok-file: retired-citations CLAIM-847, THEORY-251 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2189: CNN representations have low intrinsic dimension

## Source

Alessio Ansuini, Alessandro Laio, Jakob H. Macke and Davide Zoccolan,
"Intrinsic dimension of data representations in deep neural networks",
NeurIPS 2019, arXiv 1905.12784, [LIT-2998](../literature.d/LIT-2998.md), read in [NOTE-2278](../notes.d/NOTE-2278.md).

## What was actually shown

- Abstract, §3.1: "the ID is orders of magnitude smaller than the number
  of units in each layer"; it "initially grew, then reached a peak or a
  plateau and, finally, progressively decreased towards its final value".
- §3.2: last-hidden-layer ID across 14 ImageNet models is "a strong
  predictor of the performance" (r = 0.94); across 50 seeds of one
  network, "no correlation with accuracy (r=-0.003)".
- §3.3: the 90%-variance count is "about one or two orders of magnitude
  larger than the value of the ID computed with TwoNN"; a covariance-matched
  Gaussian has an ID "two orders of magnitude larger", growing with N;
  random weights give a "remarkably flat" ID profile.

What could have failed: the nonlinear and linear counts could have agreed,
or the profile could have been the same in random networks.

## What this does not say

- Not that representations are low-rank: the linear count is high; the
  manifolds are curved.
- Not a causal link from low ID to accuracy, and none within an
  architecture.
- IDs above about 20 are lower bounds, so the peak values are floors.

## Parallels

- [CLAIM-847](../claims.d/CLAIM-847.md): background, with a pointed control. The paper does not treat norms; its covariance-matched Gaussian, with "the same second-order moments", has an intrinsic dimension "two orders of magnitude larger", growing with N, so second moments (which fix D_PR and the claim's norm spread) do not fix nearest-neighbour geometry. Consistent with the claim's Gaussian scope, and a warning against carrying it to real representations' local geometry.
- [THEORY-083](THEORY-083.md): a last-hidden-layer intrinsic dimension of about 12 to 25 is compatible with collapse toward class means, but the paper does not measure collapse. A parallel, no relation (no page in the note).
- [NOTE-789](../notes.d/NOTE-789.md): §4 links the result to Chung, Lee and Sompolinsky's manifold capacity, the apparatus the note applies to language models. Dimension there is measured by TwoNN, not by participation ratio ([TERM-136](../terms.d/TERM-136.md) keeps the two apart). A parallel, no relation.
- [THEORY-251](THEORY-251.md): Ansuini and colleagues tie their falling last-layer intrinsic dimension to manifold capacity (§4), the apparatus this account holds; its dimension is a participation ratio, theirs a TwoNN estimate, two of [TERM-136](../terms.d/TERM-136.md)'s senses.
