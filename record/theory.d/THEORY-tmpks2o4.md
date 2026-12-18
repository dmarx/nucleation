---
status: Proposed
promote_when: >-
  An independent check of the proofs of Theorems 1–3 (Appendices A and B
  of the paper): a reading of them that finds each step valid, or a check
  that the authors' Lean formalization states the theorems as the paper
  does and compiles. Not met by experiments, which test the postulate and
  not the implication from it; not defeated by a real model that violates
  Postulate 1, which the title does not deny.
title: 'Sparse dictionaries recover the most prevalent atoms'
statement: >-
  If a representation is exactly a K-sparse non-negative combination of M
  unit directions with a lower restricted isometry property, and the code
  explores every support richly, then that decomposition is the only
  exact dictionary that is no larger and less than twice as dense, up to
  permutation; and a dictionary of width m < M and sparsity K whose
  reconstruction loss on a regular distribution is within a constant
  factor of optimal recovers, by direction and by activation, every atom
  whose prevalence exceeds a constant times the total prevalence of the
  atoms beyond the m-th, and under hierarchical correlation recovers
  parent and children together
version: 3
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Proposed from NOTE-tmpxv14p. The theorems are conditional and
    stated precisely; the filer read their statements and proof sketches,
    not the proofs, and the authors report that AI proved the final
    statements and that the results are checked in Lean. The power-law
    corollary was checked numerically by the filer.
- version: 2
  date: '2026-12-18'
  note: >-
    The proofs (Appendices A and B) read by the filer on the owner's "read
    the appendices" and followed step by step, with no gap found; Lemma 4
    checked by script, and the constants computed. The promote_when asks
    for an independent check, and the filer is not independent of this
    filing (ADR-068 step 8), so the status stays Proposed. Promotion is
    for the owner, or for a second reader. The Lean files were not
    checked.
- version: 3
  date: '2026-12-18'
  note: >-
    Garg, Kleinberg and Peng read the same day (LIT-tmp7ojyl,
    NOTE-tmp85pqj): the statement that Postulate 1 is their COLT formalization
    is corrected. Postulate 1 shares its linear representation, not its
    linear readout.
warrant: demonstrated
defeated_if: >-
  A counterexample satisfying the stated hypotheses: two distinct exact
  dictionaries of the efficient kind for one K-rich code, or a regular
  distribution on which a near-optimal (m, K)-dictionary fails to recover
  an atom above the threshold; or a gap in the proof that the stated
  hypotheses do not close.
tags:
- representation-learning
- learning-theory
- mathematics
date: '2026-12-18'
source:
- LIT-tmpt10hg
corroborates:
- CLAIM-148
summary: >-
  Peng, Kleinberg and Garg (2026), [LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md), read in [NOTE-tmpxv14p](../notes.d/NOTE-tmpxv14p.md), §3.
  Theorem 1 is rigidity of an exact sparse code; Theorem 2, the "recovery
  principle"; Theorem 3, its hierarchical form. The sharp edges: the
  postulate is exact, not approximate; the learned dictionary's sparsity
  must equal K; the constant C is unspecified, and the guarantee covers a
  vanishing fraction of m (Ω(m^(1−1/α)) atoms under a power law with
  α > 1); under hierarchy only activations, not directions, are unique.
---

# THEORY-tmpks2o4: Sparse dictionaries recover the most prevalent atoms

## Source

Peng, Kleinberg and Garg (2026), "A Testable Theory of Atomic Features",
arXiv 2610.05794, [LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md), read in [NOTE-tmpxv14p](../notes.d/NOTE-tmpxv14p.md). The postulate
builds on the authors' COLT paper, [LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md) ([NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md)). It takes
that paper's f = Az and its compressed-sensing readout, not the linear
readout whose capacity that paper bounds ([THEORY-tmpm2y48](THEORY-tmpm2y48.md)).

## What was actually shown

- **Proved, read here step by step:** Theorem 1, rigidity. The
  hard step is k < 2K ⟹ m ≥ M, by a bipartite graph between the two
  dictionaries' directions and a local-to-global Hall's condition the
  authors call new. Lemma 4 checked by script on 279 small graphs.
- **Proved, read here:** Theorem 4, generic rigidity: for almost every
  A, any other well-conditioned exact dictionary has M′ > M/2.
- **Proved, read here:** Theorem 2. For a (ρ, c−, c+)-regular D and an
  (m, K)-dictionary with loss at most C0 times optimal, atom i is
  recovered whenever pi ≥ C·T(m). Corollaries: persistent sets across
  widths (P1) and shared sets across distributions (P2).
- **Proved, read here:** Theorem 3, the same with T(⌊m/3⌋), for families
  of one parent and two children.
- **Checked here:** under pi ∝ i^(−α), α > 1, the guaranteed count grows
  as m^(1−1/α). The constant is not unspecified so much as enormous:
  Lemma 5's δ is about 10^−217 at K = 8 (γ = c− = 0.5), so C exceeds
  10^217.
- **Simulated (App. G.1):** on synthetic atoms in R^512, TopK SAEs
  recover far more than the bound, and less when k is far from K.

## What this does not say

- That language model representations satisfy Postulate 1. The
  theorems are implications; [THEORY-tmpe96o0](THEORY-tmpe96o0.md) is the claim that the
  premise holds.
- That training finds a near-optimal dictionary.
- Anything quantitative about real SAEs: C is astronomically large, and
  the measured shares are not predictions of the bound.
- That directions are unique under hierarchy: Eq. 12 mixes a parent
  into a child's direction freely while preserving when each is active.
