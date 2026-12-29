---
number: 2043
status: Proposed
formerly:
- CLAIM-tmpkl67r
title: 'Uniform recovery in the superposition toy model needs about k² dimensions'
short_label: "Superposition needs k²"
statement: >-
  In the toy model of superposition, n features are written into m
  dimensions and read back as ReLU(WᵀWx + b). If it recovers every
  k-sparse input in [0, 1]^n to within ε < 1/2 in any ℓp norm, it needs
  m = Ω((k²/log k) log(n/k)) dimensions, for n above about 4k³. That is
  about k times the Ω(k log(n/k)) its authors prove, and needs no
  restricted isometry hypothesis. It follows from Garg, Kleinberg and
  Peng's Corollary 13, and holds for uniform recovery only.
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed at the owner's "File offers 1 and 2" (offer 2 of the curation
    entry of the COLT reading). The inference is the filer's, first made
    in NOTE-2597. Proposed: it rests on THEORY-2694, itself
    Proposed, whose Theorem 12 has two gaps that a change of constants
    repairs.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the reduction below; or a failure of Corollary 13 of
  Garg, Kleinberg and Peng that changes more than its constants, for
  instance a counterexample at n above 4k³; or a toy-model W and b that
  recover every k-sparse input in [0, 1]^n to within ε < 1/2 with m below
  that order.
tags:
- learning-theory
- representation-learning
- mathematics
date: '2026-12-18'
line:
- formal-apparatus
- learned-structure
grounds:
- THEORY-2694
- LIT-323
bears_on:
- QUESTION-120
complements:
- CLAIM-2044
summary: >-
  An application of Garg, Kleinberg and Peng's Corollary 13
  ([THEORY-2694](../theory.d/THEORY-2694.md)) to the model of Toy Models of Superposition ([LIT-323](../literature.d/LIT-323.md),
  read in [NOTE-278](../notes.d/NOTE-278.md)). That model's readout is linear, then a bias, then a
  monotone activation, which is the corollary's class. Its uniform
  recovery of real inputs implies the binary classification the
  corollary bounds. The sharp edge: it covers the regime in which every
  k-sparse input is recovered, the hypothesis of the authors' own bound.
  Trained toy models minimize an expected loss, and by [CLAIM-2044](CLAIM-2044.md) the
  typical case is much cheaper.
---

<!-- pattern-ok-file: retired-citations THEORY-2694, CLAIM-2044 — Proposed and new; the reading this applies and its companion claim -->

# CLAIM-2043: Uniform recovery in the superposition toy model needs about k² dimensions

## The claim

Toy Models of Superposition ([LIT-323](../literature.d/LIT-323.md), [NOTE-278](../notes.d/NOTE-278.md)) proves in its appendix a
lower bound of the compressed-sensing kind. If the model recovers every
k-sparse x to within ε, and its encoder has the (δ, k) restricted
isometry property, then m = Ω(k log(n/k)). This claim is that the same
uniform-recovery hypothesis gives a bound about k times larger, without
the RIP hypothesis, for ε < 1/2. In the toy model's notation, n features
go into m dimensions.

## Proof

The model is x′ = ReLU(WᵀWx + b) with W ∈ R^(m×n), b ∈ R^n.

1. **Recovery gives classification.** Suppose ‖x′ − x‖_p < ε < 1/2
   for every k-sparse x ∈ [0, 1]^n, for some p ≥ 1. Since
   ‖·‖∞ ≤ ‖·‖_p, every coordinate is within ε. The binary inputs
   x ∈ {0, 1}^n are among them, so x′ᵢ > 1/2 exactly when xᵢ = 1.
2. **Classification is Corollary 13's hypothesis.** Put
   σ(u) = ReLU(u) − 1/2, which is nondecreasing. Then σ((WᵀWx + b)ᵢ) > 0
   exactly when xᵢ = 1, for every k-sparse binary x. Corollary 13 of
   Garg, Kleinberg and Peng asks for exactly that, with both of its
   matrices equal to the toy model's W. Its proof uses only that σ(u) > σ(v) implies u > v, which
   holds for any nondecreasing σ, so ReLU's flat part does not matter.
3. **The bound.** Corollary 13, through Theorem 12, gives m =
   Ω((k²/log k) log(n/k)).

Two conditions come from Theorem 12, as read in [NOTE-2597](../notes.d/NOTE-2597.md):

- **Size.** Its proof applies Alon's lemma at tolerance 1/k to
  submatrices of size about n/(4k + 1), which needs n above about 4k³.
  The stated k < √n does not secure that.
- **Constants.** A gap in its treatment of interference that lowers
  the readout is closed by taking 2/k for 1/k. That changes constants
  only.

## What it does not say

- **That trained toy models need k² dimensions.** The authors train
  on an expected loss, not on uniform recovery, and their models drop or
  degrade rare features rather than recover every input. [CLAIM-2044](CLAIM-2044.md)
  shows that a linear readout of random-sign inputs costs about k log m.
  The toy model's inputs are nonnegative, so that claim does not
  transfer directly. The bias can remove a mean interference, and that
  case is [LEAD-524](../leads.d/LEAD-524.md).
- **That the RIP bound is wrong.** Both are lower bounds, and this
  one is larger for k above a log factor. The toy model's own bound
  stays valid. It is weaker than what its hypothesis already gives.
- **Anything about the phase changes.** The superposition thread of
  [QUESTION-120](../questions.d/QUESTION-120.md) also asks whether the toy model's phase changes are the
  Donoho–Tanner transition. A worst-case capacity bound does not reach
  that.
