---
status: Proposed
promote_when: >-
  An independent check of the proofs of Theorems 2, 3 and 12 and Corollary
  13 (§§2–3 and Appendices A and B of the paper): a second reader who finds
  each step valid, or repairs the two gaps NOTE-tmp85pqj names, or a
  published proof of the same bounds. Not met by experiments on trained
  models, which test whether models are in this regime and not the bound;
  not defeated by a model that stores more features than k² log m allows,
  if its readout is not linear or its inputs are not all k-sparse vectors.
title: 'Linear readout of k-sparse features needs about k² dimensions'
statement: >-
  If m features with values in [−1, 1], at most k active at once, are
  written into d dimensions by a linear map A and every one of them is read
  back by a linear probe to within ε on every such input, then d =
  O_ε(k² log m) suffices and d = Ω_ε((k²/log k) log(m/k)) is necessary,
  against d = O(k log(m/k)) when the readout may be nonlinear (ℓ₁
  minimization); the lower bound also holds for binary features read by a
  threshold, a bias and any monotone activation, so a ReLU readout does
  not escape it
version: 2
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Proposed from NOTE-tmp85pqj. The filer read every proof in the
    paper and found the main lower bound (Theorem 3) valid. Theorem 12 has
    two gaps that a change of constants repairs. The filer filed this
    reading, so is not an independent check of the proofs (ADR-068 step
    8). The ε-dependence the Ω_ε hides was worked out by the filer.
- version: 2
  date: '2026-12-18'
  note: >-
    Nelson, Nguyễn and Woodruff read the same day (LIT-tmpji07t,
    NOTE-tmp2jypd): the upper bound is theirs, from 2012, as their Lemma 2
    at incoherence ε/k; the lower bound is not in their paper.
warrant: demonstrated
defeated_if: >-
  A pair A, B ∈ R^(d×m) with ‖BᵀAz − z‖∞ < ε for every k-sparse z ∈
  [−1, 1]^m and d below the stated lower bound by more than a constant,
  for k and ε in the theorem's range; or a gap in the proof of Theorem 3
  that its stated hypotheses do not close.
tags:
- learning-theory
- representation-learning
- mathematics
date: '2026-12-18'
source:
- LIT-tmp7ojyl
bears_on:
- QUESTION-120
summary: >-
  Garg, Kleinberg and Peng (2026), [LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md), COLT 2026, read in
  [NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md). The upper bound uses one incoherent matrix as both
  writer and reader. The lower bound applies Alon's rank bound for
  near-identity matrices to every principal submatrix of BᵀA of size
  about m/4k, then uses Turán's theorem to find a probe that k features
  interfere with in the same direction. The sharp edges: the bound is
  worst case over every k-sparse input, so the k² prices k interferences
  of one sign; with random supports and signs a linear readout needs only
  about k log m (the filer's estimate, not the paper's). The Ω_ε hides a
  1/(ε² log(k/ε)) that nearly matches the upper bound's 1/ε².
---

# THEORY-tmpm2y48: Linear readout of k-sparse features needs about k² dimensions

## Source

Garg, Kleinberg and Peng (2026), "How Many Features Can a Language Model
Store Under the Linear Representation Hypothesis?", COLT 2026, PMLR 336,
[LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md), read in [NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md) from the PMLR PDF.

## What was actually shown

The setting: features z ∈ [−1, 1]^m with at most k nonzero, written as
f = Az with A ∈ R^(d×m) ("linear representation"), and read by probes
bᵢ with ‖BᵀAz − z‖∞ < ε ("linear accessibility"). d(m, k, ε) is the
least d for which such A and B exist.

- **Upper bound (Theorem 2), proved, read here.** d(m, k, ε) =
  O_ε(k² log m). Take B = A with unit columns and every |⟨aᵢ, aⱼ⟩| < ε/k;
  the error on feature i is then at most k·ε/k. A random ±1/√d matrix is
  that incoherent at d = O(k² log m/ε²) (Lemma 5, Hoeffding and a union
  bound over pairs). This bound and construction were published in 2012.
  They are Nelson, Nguyễn and Woodruff's Lemma 2 ([LIT-tmpji07t](../literature.d/LIT-tmpji07t.md),
  [THEORY-tmpn5vn5](THEORY-tmpn5vn5.md)), point query by AᵀAx at incoherence ε/k, uncited
  here. Their explicit Reed–Solomon matrices give
  O((k/ε)²(log m/(log log m + log(k/ε)))²), smaller when log(k/ε)
  exceeds about √(log m).
- **Lower bound (Theorem 3), proved, read here step by step.** For
  ε > √5·k^(3/2)/√m, d(m, k, ε) = Ω_ε((k²/log k) log(m/k)). From z = eᵢ
  each ⟨bᵢ, aᵢ⟩ is within ε of 1. Alon's lemma (2003, Theorem 9.3) says a
  matrix with unit diagonal and off-diagonal entries below ε′ has rank at
  least c log n/(ε′² log(1/ε′)). Applied to every r × r principal
  submatrix of BᵀA with r = m/(4k + 1), and with rank(BᵀA) ≤ d, it gives
  that any r features hold a pair interfering by more than ε/k. Turán's
  theorem then gives at least m²/2r − m/2 such pairs. So some probe bᵢ
  meets 2k representation vectors at more than ε/k, k of them with one
  sign, and their sum, with feature i off, is read as more than ε.
- **Worked out here.** Tracking ε through (15), the bound is of order
  (k/ε)² log(m/k)/log(k/ε), against the upper bound's (k/ε)² log m. The
  gap is a log(k/ε) factor and the difference between log m and
  log(m/k).
- **Classifying binary features (Theorem 12, Corollary 13), proved, read
  here, with two gaps.** If BᵀAz exceeds a threshold tᵢ exactly when zᵢ =
  1, for every k-sparse z ∈ {0, 1}^m, the same order of d is needed. Any
  bias and monotone activation reduce to such a threshold, because
  σ(u) > σ(v) implies u > v. The gaps:
  - The stated hypothesis k < √m does not secure Alon's precondition,
    which here needs m above about 4k³.
  - The contradiction is drawn only for interference that raises the
    readout. For interference that lowers it, k − 1 entries above 1/k in
    size leave the readout above 1/k, which need not fall below tᵢ ≥ 0.
    Taking 2/k in place of 1/k closes it, at a constant.
- **Classical comparison (Theorem 1), cited.** With the ℓ₁-minimizing
  decoder, d = O(k log(m/k)) suffices: compressed sensing. So the price of
  a linear readout is roughly a factor of k.

## What this does not say

- **Anything about typical inputs.** The bound is over every k-sparse z
  in the box, so its hard input lines up k interferences of one sign. If
  supports and signs were random, interference would add like a random
  walk, √k·μ against ε, and d of order k log m/ε² would do. That is the
  filer's estimate. The paper does not treat any distribution over
  inputs.
- **That models are at the bound.** It is a capacity under a hypothesis.
  Nothing in it says trained models use d near k² log m, or that their
  features are exactly linear or exactly sparse.
- **Anything about nonnegative features.** The values range over
  [−1, 1]. The atomic-features paper, [LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md), takes them
  nonnegative and its readout nonlinear, so its Postulate 1 is not this
  paper's setting ([NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md)).
- **A bound for a two-layer readout.** The authors name it as open.

## Note of 2026-12-18: Nelson, Nguyễn and Woodruff, read

The upper bound is not new. Nelson, Nguyễn and Woodruff (2012;
[LIT-tmpji07t](../literature.d/LIT-tmpji07t.md), [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md), [THEORY-tmpn5vn5](THEORY-tmpn5vn5.md)) show that any matrix with
unit columns and pairwise inner products at most ε solves point query
with the linear readout AᵀAx. The error on coordinate i is at most
ε‖x₋ᵢ‖₁, for every x at once. For k-sparse inputs in the box,
‖x₋ᵢ‖₁ < k, so incoherence ε/k gives Theorem 2, construction included.

**A better explicit bound.** Their Reed–Solomon construction gives
O((k/ε)²(log m/(log log m + log(k/ε)))²). Up to constants, at m = 2^20,
k = 16, ε = 0.1, the factor beside (k/ε)² is about 3.2. The lower
bound's is about 2.2 and k² log m's is about 13.9 (filer's arithmetic).

**The lower bound is new relative to that paper.** That paper cites
Alon's lower bound for incoherent matrices, Ω(ε⁻² log n/log(1/ε)). That
covers B = A with every entry small. Theorem 3 needs only that sums of k
entries be small, with A and B separate. The submatrix-and-Turán argument
is what that weaker hypothesis requires.
