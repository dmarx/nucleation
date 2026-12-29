---
number: 2693
status: Proposed
formerly:
- THEORY-tmp4xfbc
promote_when: >-
  An independent check of the proofs of Propositions 9 and 11 (Appendix A
  of the paper), or a published proof of the same statements. Not met
  by finding SAEs whose encoder and decoder directions differ, which is
  what the propositions permit and not what they prove.
title: 'A feature''s write and read vectors need not align'
short_label: "Feature read/write gap"
statement: >-
  When m sparse features are written by vectors aᵢ and read back linearly
  by probes bᵢ, what reading needs is that each bᵢ is nearly orthogonal to
  every other feature's aⱼ, not that the aᵢ are orthogonal to each other.
  Within the same O(k² log m) dimensions, a feature's write and read
  vectors can be nearly orthogonal, and all write vectors, like all read
  vectors, can be nearly parallel. Bounding every norm by γ near 1 forces
  write and read vectors together and different features nearly
  orthogonal, but only in the inner product the bound is stated in
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Proposed from NOTE-2597. The filer read both proofs. The
    filer also checked Proposition 9's construction numerically, at
    m = 3000, d = 4000, δ = 0.1: cos(aᵢ, bᵢ) at most 0.096, and
    cos(aᵢ, aⱼ) at least 0.89. At that d the readout error is not yet
    small, as the construction needs d to grow as (1 + λ)⁴. The last
    clause of the statement is the filer's, from THEORY-018. The filer
    filed this reading, so is not an independent check of the proofs
    (ADR-068 step 8).
warrant: demonstrated
defeated_if: >-
  A gap in the construction of Proposition 9: some i where its aᵢ, bᵢ
  fail the readout bound at the stated d for the stated μ; or a pair A,
  B meeting Proposition 11's hypotheses with cos(aᵢ, bᵢ) below
  (1 − ε)/γ².
tags:
- representation-learning
- mathematics
date: '2026-12-18'
source:
- LIT-4347
corroborates:
- CLAIM-148
summary: >-
  Garg, Kleinberg and Peng (2026), [LIT-4347](../literature.d/LIT-4347.md), §4, read in
  [NOTE-2597](../notes.d/NOTE-2597.md). Proposition 9 builds aᵢ = cᵢ + λa*, bᵢ = cᵢ + λb* from an
  incoherent matrix with λ = √(1/δ − 1). Proposition 11 bounds the
  freedom by the norms. The authors read it as answering which of an
  SAE's encoder and decoder weights give a feature's "true" direction:
  both, as two vectors. The sharp edge is the filer's: the readout
  condition depends only on BᵀA, so it is unchanged by A ↦ GA, B ↦ G⁻ᵀB
  for any invertible G, the gauge of [CLAIM-148](../claims.d/CLAIM-148.md) and of [THEORY-018](THEORY-018.md).
  Proposition 11's tidy geometry holds only after a norm, and so an
  inner product, has been chosen.
---

# THEORY-2693: A feature's write and read vectors need not align

## Source

Garg, Kleinberg and Peng (2026), [LIT-4347](../literature.d/LIT-4347.md), §4 and Appendix A, read in
[NOTE-2597](../notes.d/NOTE-2597.md).

## What was actually shown

- **Proposition 9, proved, read here.** For constants ε, δ ∈ (0, 1)
  and d = O_ε,δ(k² log m), there are A, B with ‖BᵀAz − z‖∞ < ε for every
  k-sparse z ∈ [−1, 1]^m such that:
  - |cos(aᵢ, bᵢ)| < δ + o(1);
  - cos(aᵢ, aⱼ) > 1 − δ − o(1) for i ≠ j;
  - cos(bᵢ, bⱼ) > 1 − δ − o(1) for i ≠ j.

  The construction adds one shared direction a* to every write vector
  and another, b*, to every read vector, all from one μ-incoherent
  matrix. Because ⟨a*, b*⟩ ≈ 0, the shared parts do not interfere.
- **Proposition 11, proved, read here.** If every ‖aᵢ‖, ‖bᵢ‖ ≤ γ,
  then:
  - cos(aᵢ, bᵢ) ≥ (1 − ε)/γ²;
  - each of cos(aᵢ, aⱼ) and cos(bᵢ, bⱼ) is at most
    εγ²/(1 − ε) + √(1 − (1 − ε)²/γ⁴).

  As ε → 0 with γ = 1, a feature's write and read vectors coincide, and
  different features' vectors are orthogonal. The proof's text has
  slips: λ is written for γ, and the sign of one cosine is dropped. None
  of them changes the bound.
- **Checked here.** Proposition 9's geometry, numerically (see the
  history).

## What this does not say

- **That SAEs or models do this.** Remark 10 points to SAE encoder
  and decoder weights that differ (Templeton et al.; Paulo and Belrose)
  as the situation the proposition covers. The proposition shows that
  such a difference is consistent with the hypothesis. It does not show
  that the difference is there for this reason.
- **That the geometry is intrinsic.** The condition ⟨bᵢ, aⱼ⟩ ≈ δᵢⱼ
  pairs vectors with covectors. It survives A ↦ GA, B ↦ G⁻ᵀB for every
  invertible G, and so do the readout and its error. Angles between
  write vectors are not invariant under that map. Proposition 11 bounds
  Euclidean norms in the given coordinates, so the alignment and
  orthogonality it yields are relative to that inner product.
  [THEORY-018](THEORY-018.md) holds that no inner product on such a space is intrinsic.
  This point is the filer's; the paper does not discuss the
  reparametrization.
- **That norms are bounded in practice.** The propositions are
  conditional on γ. SAE training, weight decay or a unit-norm decoder
  supply such a bound by design, which is how [CLAIM-148](../claims.d/CLAIM-148.md) has weight decay
  narrow a gauge to rotations.
