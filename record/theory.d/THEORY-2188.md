---
number: 2188
status: Proposed
formerly:
- THEORY-tmpvwv5n
title: 'InfoNCE converges to a convex free energy'
statement: >-
  Cai, Zhang, Liu and Shi show that as the number of negatives grows InfoNCE
  and its gradient converge to a deterministic energy over the
  representation's distribution on a compact embedding manifold, which for
  one modality is a strictly convex free energy, alignment potential over
  temperature minus entropy, with a unique Gibbs minimizer, and for
  symmetric two-modality InfoNCE carries a negative symmetric KL divergence
  between the modalities that makes each one's density a barrier for the
  other
promote_when: >-
  A second reading or an independent derivation confirms, under the stated
  assumptions (i.i.d. negatives, constant kernel volume, density floors),
  the large-batch value and gradient consistency of Theorem 3.1, the strict
  convexity and Gibbs minimizer of Proposition 3.1, and the negative
  symmetric-KL term and concave coordinate map of Definition 4.3 and
  Proposition 4.1.
version: 1
tags:
- representation-learning
- learning-theory
- information-theory
date: '2026-11-22'
source:
- LIT-2975
summary: >-
  Cai and colleagues, [LIT-2975](../literature.d/LIT-2975.md), read in [NOTE-2277](../notes.d/NOTE-2277.md). InfoNCE's
  large-batch limit is a passive, variational energy over the
  representation's law: one free energy with a Gibbs equilibrium for one
  modality, one joint energy with a repulsive cross-modal term for two.
  Grounds [CLAIM-798](../claims.d/CLAIM-798.md)'s weak reading and gives nothing toward its strong one
  ([ARG-189](../arguments.d/ARG-189.md)).
---
<!-- pattern-ok-file: retired-citations CLAIM-798, ARG-189 — Proposed or new; the claim this reading grounds and the argument for it -->

# THEORY-2188: InfoNCE converges to a convex free energy

## Source

Yichao Cai, Zhen Zhang, Yuhang Liu and Javen Qinfeng Shi, "The Geometric
Mechanics of Contrastive Representation Learning: Alignment Potentials,
Entropic Dispersion, and Cross-modal Divergence", ICML 2026, arXiv
2601.19597, [LIT-2975](../literature.d/LIT-2975.md), read in [NOTE-2277](../notes.d/NOTE-2277.md).

## What was actually shown

- Theorem 3.1: large-batch consistency in value (up to log(N V_κ(τ))) and
  in gradient.
- Proposition 3.1: the unimodal intrinsic energy "is strictly convex on
  its effective domain and has the unique Gibbs-form minimizer".
- §1: "uniformity" is "not ... a global force opposing alignment, but ...
  entropy-driven spreading inside the alignment basin."
- Definition 4.3, Proposition 4.1, Theorem 4.2: the symmetric multimodal
  energy subtracts a symmetric KL divergence between the modalities'
  densities; its coordinate map is concave; the divergence survives τ → 0+
  as "an explicit separation-inducing contribution".

What could have failed: the large-batch limit could have depended on the
batch's composition, or the multimodal objective could have reduced to two
independent unimodal ones.

## What this does not say

- Nothing about training trajectories: it is "the geometry of the
  objective rather than the trajectory of a specific optimization
  algorithm".
- Not an attraction–repulsion energy for one modality; repulsion is
  population-level and only between modalities.
- No collapse regime: singular measures are set aside.
- Its "bifurcation" is a difference between two objectives, not a
  transition in a control parameter.

## Parallels

- [CLAIM-821](../claims.d/CLAIM-821.md): a parallel. The paper's "uniformity" is a property of the objective's optimum, a Gibbs density; measuring uniformity in a trained network would still need [CLAIM-821](../claims.d/CLAIM-821.md)'s null, since near-equal distances arise in high dimension with no learning.
- [CLAIM-838](../claims.d/CLAIM-838.md): background. The unimodal optimum is a Gibbs law of directional bias of order 1/τ, which is the claim's κ; the claim's three scales say when such a bias matters in high dimension, which the paper, with experiments on S¹ and S², does not address.
- [CLAIM-797](../claims.d/CLAIM-797.md): the Gibbs density with a cosine alignment potential is a von Mises–Fisher-like law of concentration of order 1/τ, on S¹ and S² in the experiments. The claim's concentration null is what such a bias has to beat in high dimension, which the paper does not address. Background, no relation (no page in the note).
- [THEORY-305](THEORY-305.md): both rewrite InfoNCE's log-normalizer as a functional of the representation's law, here a cross-entropy against a kernel-smoothed density in the large-batch limit, there a finite-n log-sum (no page in the note).
- [QUESTION-515](../questions.d/QUESTION-515.md): background, leaves it open: an explicit population form for the "forces" half of A29 §2's particle picture, an alignment field and a partition field that is a mean field through the representation's density; nothing on activity or criticality, and it places any irreversibility outside the objective, which is a joint energy even for two modalities ([CLAIM-798](../claims.d/CLAIM-798.md)'s note).
- [CLAIM-822](../claims.d/CLAIM-822.md): background: a population energy for contrastive representations on a compact manifold, with experiments in two and three dimensions; nothing on concentration of measure in high dimension.
