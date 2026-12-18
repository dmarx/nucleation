---
status: Proposed
title: 'The quadratic cost of a linear readout is a worst-case cost'
statement: >-
  Garg, Kleinberg and Peng's k² is the price of interference that an
  adversary lines up in one direction, not of sparsity. If the nonzero
  values of a k-sparse input carry independent random signs, its support
  being arbitrary, then a linear readout with one incoherent matrix as
  writer and reader gets every feature within ε with probability 1 − η
  in d = O(k log m · log(m/η)/ε²) dimensions. That is linear in k, within
  log factors of the k log(m/k) of compressed sensing.
version: 2
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed at the owner's "File offers 1 and 2" (offer 1 of the curation
    entry of the COLT reading). Offered as interpretive with a lead to
    compute it. The filer then wrote the proof below and checked it by
    simulation, so it is filed as demonstrated and the lead is narrowed to
    what the proof leaves open (LEAD-tmppd6yi). Proposed: the proof is the
    filer's and unchecked by a second reader.
- version: 2
  date: '2026-12-18'
  note: >-
    Nelson, Nguyễn and Woodruff read (NOTE-tmp2jypd): a dated note on the
    same split in the sketching literature, an analogue and not evidence.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the proof below; or a showing that a linear readout of
  k-sparse inputs with independent random signs needs d growing faster
  than k times a power of log m, for fixed ε and η.
tags:
- learning-theory
- representation-learning
- mathematics
date: '2026-12-18'
line:
- formal-apparatus
- learned-structure
grounds:
- THEORY-tmpm2y48
bears_on:
- QUESTION-120
summary: >-
  A qualification of [THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md) (Garg, Kleinberg and Peng, COLT
  2026). Their lower bound is over every k-sparse input in the box, and
  its hard input aligns k interferences of one sign. With random signs,
  the interference on a feature is a sum of k independent terms, each at
  most μ in size, so it is about √k·μ, not k·μ. Hoeffding and a union
  bound then give d of order k log m · log(m/η)/ε². Simulated at m =
  4000: the random-sign error falls as √(k/d), the aligned error as
  k/√d. The sharp edge: this is an upper bound for random signs only. It
  says nothing about nonnegative features, where signs are not random,
  and gives no average-case lower bound.
---

<!-- inactive-ok-file: THEORY-tmpm2y48 — Proposed or new; the reading this qualifies and the lead it leaves -->

# CLAIM-tmpn07if: The quadratic cost of a linear readout is a worst-case cost

## The claim

Garg, Kleinberg and Peng ([LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md), read in [NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md);
[THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md)) show that a linear readout of every k-sparse input in
[−1, 1]^m needs d of order k² log m, against k log(m/k) for a nonlinear
decoder. They present this as a gap between linear representation and
linear accessibility. This claim is that the gap is a property of the
worst case. When the active features' signs are random, a linear readout
costs about k log m, up to a log(m/η) factor. The k² buys protection
against inputs whose interferences all push one way.

## Proof

Take A = B ∈ R^(d×m) with unit columns and every |⟨aᵢ, aⱼ⟩| ≤ μ for
i ≠ j. By the paper's Lemma 5, a random ±1/√d matrix has this property
with probability 1 − δ at d = 2(2 log m + log(1/δ))/μ².

Let z have an arbitrary support T, |T| ≤ k, and values zⱼ = sⱼ|zⱼ| with
|zⱼ| ≤ 1 and independent signs sⱼ = ±1, each with probability 1/2. The
readout of feature i is ẑᵢ = zᵢ + Σ_{j∈T∖{i}} zⱼ⟨aᵢ, aⱼ⟩, and the
error is a sum of at most k independent, mean-zero terms, each in
[−μ, μ]. By Hoeffding,

  Pr[|ẑᵢ − zᵢ| ≥ ε] ≤ 2 exp(−ε²/(2kμ²)).

A union bound over the m features bounds the chance that any of them
errs by ε by 2m exp(−ε²/(2kμ²)). That is at most η when
μ² = ε²/(2k log(2m/η)). Substituting,

  d = O(k log m · log(m/η)/ε²).

The worst case pays k·μ ≤ ε, so μ = ε/k and d = O(k² log m/ε²), which is
the paper's Theorem 2. Theorem 3 shows the worst case cannot do much
better. The random-sign case divides k·μ by √k, and that is the whole
difference.

**Checked by simulation** (m = 4000, B = A random ±1/√d, k = 8, 16,
32, d = 256 to 2048, 200 random inputs each). The 95th percentile of the
largest error over all features fell as √(k/d): for example 0.38 at
k = 8, d = 1024 and 0.38 at k = 16, d = 2048. The aligned-sign error for
the same matrices, the k largest |⟨aᵢ, aⱼ⟩| of a row summed, fell as
k/√d: 0.97 against 1.25 at the same two points. That last figure is for
these matrices only. The paper's lower bound is over all A, B.

## What it does not say

- **Anything about nonnegative features.** With values in [0, 1],
  the signs come from the interference terms ⟨bᵢ, aⱼ⟩, not from the
  input. For a random A they are mixed, and a similar √k argument goes
  through over random supports. For a learned A they need not be mixed.
  The atomic-features paper's codes are nonnegative ([LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md)), as
  are the toy model's. A bias can remove a mean interference, as the toy
  model's does. That case is [LEAD-tmppd6yi](../leads.d/LEAD-tmppd6yi.md).
- **An average-case lower bound.** That a linear readout of random-sign
  inputs cannot do with fewer than about k log(m/k) dimensions is not
  shown here. With exact real measurements and an unrestricted decoder,
  there is no such lower bound at all, since one real number can encode
  anything. For a linear readout the question is open ([LEAD-tmppd6yi](../leads.d/LEAD-tmppd6yi.md)).
- **That trained models are in either regime.** Which inputs a model
  must read correctly, all of them or most, is an empirical question.
  The toy model's training loss is an expectation, which favours the
  typical case.
- **That the paper is wrong.** Its theorems are about uniform recovery
  and are stated as such. The claim is against reading their gap as a
  cost of linearity alone.

## Note of 2026-12-18: Nelson, Nguyễn and Woodruff, read

The sketching literature has the same split, as Nelson, Nguyễn and
Woodruff (2012; [LIT-tmpji07t](../literature.d/LIT-tmpji07t.md), [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md)) record it:

- **For every input at once.** Point query, every coordinate within
  ε‖x‖₁, takes on the order of ε⁻² rows up to a log, with the linear
  readout AᵀAx ([THEORY-tmpn5vn5](../theory.d/THEORY-tmpn5vn5.md)).
- **For each fixed input.** With high probability over a random
  sketch, it takes O(ε⁻¹ log n) rows (CountMin), and that is optimal.

At ε/k that is k² against k, the gap this claim describes. The source of
the randomness differs:

- **There:** the sketch is drawn at random and the input is fixed.
- **Here:** the matrix is fixed and the input's signs are random.

So it is an analogue, not independent evidence, and no relation is
written. It does suggest that the typical-case bound of [LEAD-tmppd6yi](../leads.d/LEAD-tmppd6yi.md) may
already be in that literature.
