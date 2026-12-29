---
number: 2
status: Proposed
status_note: >-
  On 2026-10-29: The step from Nielsen et al.'s final-layer results to
  the hypothesis's kernels, which are cosine kernels of pooled hidden
  states maximised over layer pairs and measured by mutual nearest
  neighbours (NOTE-286), is by analogy. No held result bounds a
  distributional distance by a Bures distance between those kernels, or
  measures whether high mutual-nearest-neighbour alignment comes with
  high Bures alignment.
formerly:
- THEORY-tmp4sf4k
promote_when: >-
  A proved stability result linking a distributional distance to a Bures
  distance between the centred kernels of the representations themselves,
  for a model family that includes contrastive or language-model
  objectives, or a measurement showing whether model pairs with high
  mutual-nearest-neighbour alignment also have high Bures alignment of their
  centred kernels. A result in CKA does not count by itself, since CKA and
  normalized Bures similarity bound each other only within a rank-dependent
  factor (LIT-250 eq. 24; THEORY-233). Nielsen et al.'s Thm 4.7 (LIT-253) is a proved
  stability result of this kind for softmax models, and by an identity
  NOTE-738 derived and checked by script, but which the paper does not
  state, its d_SVD is 1 − NBS. What remains: that kernel is of the
  per-coordinate standardized log-odds coordinates Lᵀf(x), which depend on
  a pivot label and label set, not of the embedding f(x) itself; the record
  has not decided that a Bures-type quantity on those coordinates counts;
  and the identity is the reader's, not a proved statement of the source.
title: 'Kernel convergence fixes features up to symmetry'
short_label: "Kernel-only convergence"
statement: >-
  Convergence of representations, in the Platonic hypothesis's sense, is
  convergence of kernels, which fixes representations only up to the
  symmetry group of what is observed; whether closeness in distribution
  implies closeness of representation depends on the distance used
version: 8
history:
- version: 2
  date: '2026-10-05'
  note: >-
    `extends: THEORY-004` re-filed as `presupposes: THEORY-004` (ADR-029),
    and a Connections section added saying what is taken from it. The kernel
    result is a premise for a claim about what the Platonic hypothesis can
    mean.
- version: 3
  date: '2026-10-14'
  note: >-
    After the close readings NOTE-738 (LIT-253) and NOTE-753
    (LIT-250). The title's last clause, "closeness in distribution does not
    imply closeness of representation", held only for KL divergence;
    LIT-253 proves the converse for its d_LLV distance (Thm 4.7) and
    concludes that the answer depends on the distance. Title and body now
    say so, Thm 4.7 is added to the Source section, and the KL
    counterexample is qualified: it needs the unembedding norm to grow
    without bound, the size of the dissimilarity is shown only numerically,
    and only the final embedding and unembedding are covered. Applying it
    to the Platonic hypothesis is marked as this record's inference. The
    promote_when no longer treats Bures and CKA as interchangeable
    (LIT-250 eq. 24), and records that Thm 4.7 meets it only in part, so
    the status stays Proposed. Stale Deferred comments for LIT-253 and
    LIT-250 removed.
- version: 4
  date: '2026-10-14'
  note: >-
    The promote_when's remark that a CKA result does not count by itself
    now cites THEORY-233, the account of LIT-250 eq. 24 filed today.
- version: 5
  date: '2026-10-16'
  note: >-
    Huh et al. is now held here as LIT-302, read in NOTE-286, and joins
    the sources: the account argues from its §4.2 proof and App. A
    metric. The Source section cites it beside ANTH-LIT-458. The
    measured half of the hypothesis is filed separately as
    THEORY-640. The claim is unchanged.
- version: 6
  date: '2026-10-19'
  note: >-
    At the owner's direction, carrying out the promotion audit's decision
    (record/promotion-audit/decisions/THEORY-002.yaml, batch 009), the proved
    results are filed apart as THEORY-723, Active. These are what the softmax
    distribution fixes (Thm 2.2) and how closeness depends on the distance (Thm
    3.1, Cor. 3.2, Thm 4.7), for the final layer, all read in full in NOTE-738.
    This THEORY extends it and keeps the Platonic-hypothesis reading, which
    NOTE-738 calls the record's inference. The promote_when bears on that
    reading and is unchanged, and the status stays Proposed.
- version: 7
  date: '2026-10-29'
  note: >-
    `supports: CLAIM-193, CLAIM-269` removed by the eleventh status review
    (ADR-057, ADR-058). Both claims used this account only for what a
    kernel and a softmax distribution fix, which THEORY-004 and THEORY-723
    hold, Active, and now ground on those instead; neither invokes the
    Platonic-hypothesis reading that is this account's own step. The claim
    is unchanged, and the status stays Proposed.
- version: 8
  date: '2026-12-18'
  note: >-
    Dated note on Peng, Kleinberg and Garg (LIT-4348), read: a
    contrast, sparsity as what fixes a basis beyond the kernel's symmetry.
    The status is unchanged.
tags:
- representation-learning
- philosophy-of-science
date: '2026-09-26'
source:
- LIT-253
- LIT-250
- LIT-302
summary: >-
  An inference joining Huh et al.'s Platonic hypothesis ([ANTH-LIT-458](https://github.com/dmarx/anthology-of-the-sota/blob/main/record/literature.d/LIT-458.md)) to
  Nielsen et al. ([LIT-253](../literature.d/LIT-253.md)) and Harvey, Larsen & Williams ([LIT-250](../literature.d/LIT-250.md)).
  It does not refute the hypothesis; it says what the hypothesis can and
  cannot mean.
presupposes:
- THEORY-004
extends:
- THEORY-723
---
<!-- pattern-ok-file: retired-citations THEORY-2692 — Proposed; readings of Peng, Kleinberg and Garg cited in the note of 2026-12-18 -->

# THEORY-002: Kernel convergence fixes features up to symmetry

## Source

Nielsen et al. (2025), [LIT-253](../literature.d/LIT-253.md), Thm 2.2, Thm 3.1, Cor. 3.2, Thm 4.7, as read in [NOTE-738](../notes.d/NOTE-738.md); Harvey, Larsen & Williams (2023), [LIT-250](../literature.d/LIT-250.md), Thm 1 and eq. 24, as read in [NOTE-753](../notes.d/NOTE-753.md). The hypothesis itself is Huh et al. (2024), [LIT-302](../literature.d/LIT-302.md) (held in the anthology as [ANTH-LIT-458](https://github.com/dmarx/anthology-of-the-sota/blob/main/record/literature.d/LIT-458.md)), §4.2 and App. A, as read in [NOTE-286](../notes.d/NOTE-286.md); its measurements are stated in [THEORY-640](THEORY-640.md).

## What was actually shown

Huh et al. ([ANTH-LIT-458](https://github.com/dmarx/anthology-of-the-sota/blob/main/record/literature.d/LIT-458.md), §4.2) prove that, under bijective observations and an NCE objective, representations converge to the PMI kernel up to an offset — the log of the density ratio K⁺ that the contrastive losses target (see the first claim in this group). Their measurements, though, use mutual nearest neighbours (App. A), which is much weaker than kernel equality. Nielsen et al. show that for softmax models the output distribution fixes the embeddings only up to an invertible linear map, not an orthogonal one (Thm 2.2, cited from earlier work), and that ε-closeness in KL does not bound representational dissimilarity (Thm 3.1, Cor. 3.2). That counterexample needs the unembedding norm to grow without bound, so that both softmaxes saturate, and the theorem proves only that the embeddings are not related by an invertible linear map; how far apart they are is shown numerically (Table 1). Under a different distance the answer reverses: closeness in their log-likelihood variance distance bounds a representational dissimilarity, d_LLV ≤ ε ⇒ d_f,g ≤ 2Mε (Thm 4.7), and the paper's stated conclusion is that the answer "depends critically on the choice of distributional and representational distance". All of this concerns the final embedding and the unembedding only; the paper says earlier layers would need identifiability results that do not yet exist (§6). Harvey, Larsen & Williams supply the kernel-side metric under which kernel closeness is rotation-aligned closeness, for centred linear kernels.

Nielsen et al. cite the Platonic hypothesis only as evidence that learned representations are robust, and do not argue against it. Reading their KL result as a caution for the hypothesis is this record's inference, and it reaches the hypothesis's kernels, which are pooled hidden states, only by analogy.

Read together: the defensible formal content of "representations converge" is that kernels converge, and the representation is then fixed only up to the symmetry group of the observed quantity — orthogonal if the kernel is observed, general linear if only the distribution is.

## What this does not say

- That the Platonic hypothesis is false.
- That trained models do, or do not, converge in kernel.
- That any one metric (Bures, CKA, mutual nearest neighbours) is the right one.
- That closeness in distribution never bounds representational dissimilarity. It fails for KL in the saturation regime and holds for d_LLV ([LIT-253](../literature.d/LIT-253.md), Thm 4.7).

## Connections

- **Presupposes [THEORY-004](THEORY-004.md).** That account shows that a representation is
  fixed by its centred kernel up to a translation and an orthogonal
  transformation. This one takes
  that as the premise that lets convergence of kernels count as
  convergence of representations up to rotation, and asks what the
  Platonic hypothesis can then mean.

## Note of 2026-10-19: the proved results filed apart

The results of Nielsen et al. this account draws on are now [THEORY-723](THEORY-723.md),
Active. They cover what the softmax output distribution fixes and how
closeness in distribution depends on the distance, for the final embedding
and unembedding. Their proofs were read in full ([NOTE-738](../notes.d/NOTE-738.md)). What keeps this
THEORY Proposed is its own step: that convergence in the Platonic
hypothesis's sense is convergence of kernels, reaching the hypothesis's
pooled hidden-state kernels by analogy. The promote_when says what would
settle it.

## Note of 2026-12-18: Peng, Kleinberg and Garg, read

A contrast. This account holds that convergence of kernels fixes a
representation only up to the symmetry of what is observed.
[LIT-4348](../literature.d/LIT-4348.md)'s Theorem 1 ([THEORY-2692](THEORY-2692.md), Proposed; [NOTE-2596](../notes.d/NOTE-2596.md))
names a further condition that removes the rotations: if the
representation is an exact K-sparse code over well-conditioned
directions that explores every support, the efficient sparse
decomposition is unique up to permutation. Under hierarchical
correlation a residual freedom stays: a parent's direction can be mixed
into its children's without changing when any feature is active. The
paper extends this to "platonic atoms" shared across models (its
Appendix J, not read here). Sparsity is a nonlinear criterion, so the
result does not conflict with the record's claims about what linear
readouts distinguish.
