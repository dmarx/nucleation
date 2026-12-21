---
number: 2193
status: Proposed
formerly:
- THEORY-tmpu0f9k
promote_when: >-
  An independent reproduction, on the released code or on fresh runs, of
  three things the title asserts: the probe's Hessian threshold at
  β = 1/λmax(Cov z) on real encoder features; in modular-addition
  grokking, a crossing near the start of training with generalisation
  thousands of steps later, sooner with more weight decay and absent
  within the paper's horizon without it; and a positive early-to-late
  per-atom part-of-speech purity correlation in a sparse autoencoder.
  Not met by a restatement that cites this paper. Not defeated by a
  showing that the probe's crossing does not cause the network's
  plateau, which the title does not assert.
title: 'Features split by pitchfork long before seen'
statement: >-
  Yang finds that a detached Gaussian-mixture probe fitted to an encoder's
  output loses its collapsed state through a supercritical pitchfork at a
  precision equal to the reciprocal of the largest eigenvalue of the
  features' covariance, that the visible split can lag that crossing by
  orders of magnitude, so that in modular-addition grokking the crossing
  comes near step 40 and generalisation thousands of steps later, sooner
  with more weight decay, and that in sparse autoencoders an atom's
  part-of-speech purity early in training predicts its purity at convergence
version: 1
tags:
- learning-theory
- representation-learning
date: '2026-11-22'
source:
- LIT-2961
bears_on:
- QUESTION-217
summary: >-
  Yang (2026), [LIT-2961](../literature.d/LIT-2961.md), read in [NOTE-2280](../notes.d/NOTE-2280.md). Rose, Gurewitz and Fox's
  annealing threshold made dynamic, with the crossing separated from the
  visible split. The sharp edges: the pitchfork is the probe's, and the
  probe is detached ("the encoder's gradients never see the probe"); the
  bridge from the probe's split to the network's grokking plateau is a
  tilt the paper adds by hand and calls empirical; the per-atom choice is
  made by noise and cubic terms on a shared unstable subspace, not by
  small initial advantages compounding. Proposed until reproduced.
---
<!-- pattern-ok-file: retired-citations CLAIM-802, THEORY-1370, THEORY-2086, THEORY-782 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2193: Features split by pitchfork long before seen

## Source

Yang (2026), "Feature Lottery? A Bifurcation Theory of Concept
Emergence", arXiv 2605.24057, [LIT-2961](../literature.d/LIT-2961.md), read in [NOTE-2280](../notes.d/NOTE-2280.md).

## What was actually shown

- **Proved:** the Hessian of the probe's negative log-likelihood at the
  collapsed state has anti-symmetric eigenvalues (β/K)(1 − βσᵢ²), the
  lowest crossing zero at βc = 1/λmax(Σ) (Theorem 1), Rose's critical
  temperature in another convention. Checked numerically by the reader.
- **Proved, from its hypotheses:** if β rises and βc falls, they cross
  (Prop. 1, an intermediate-value step).
- **Observed:** crossing at steps 34–60 in all 15 grokking runs; escape
  times from 8,900 to 147,167 steps as weight decay falls from 1.0 to 0.1;
  no escape in 50,000 steps without weight decay (three seeds).
- **Observed:** Spearman +0.41 between per-atom POS purity at 5% of
  training and at convergence in SAEs on Pythia-160M, across dictionary
  sizes, rising to +0.88 at half of training.

## What this does not say

- That the network's weights pass through a bifurcation. The probe is
  detached, and the crossing time depends in part on the probe's own
  learning rate for β and its starting value, which are not swept.
- That the probe's crossing causes the grokking plateau or its end. The
  link is the tilt γU(ε) of App. C, added by hand.
- Anything about local learning coefficients or singular learning theory.
- That a "sharp dynamical phase transition" in Kuehn's sense occurs
  ([THEORY-1429](THEORY-1429.md)): a supercritical pitchfork has no fast jump.
- That early advantages compound. The direction each atom takes is chosen
  by "initialization noise and the cubic terms" and persists for a finite
  window (Prop. 2).

## Parallels

- [LIT-858](../literature.d/LIT-858.md): background. Another dynamical account of grokking, by a probe's bifurcation on the encoder's features rather than an effective theory of the representation.
- [THEORY-2086](THEORY-2086.md): background. Another account of grokking in modular arithmetic, timed by a probe's crossing and a weight-decay-driven escape, with no transfer or pre-training.
- [CASE-302](../cases.d/CASE-302.md): merged prototypes are where the anti-symmetric directions go soft at βc, a merge of mechanisms of a kind. The paper computes no local coefficient, so the case's 3/4 at its merge stratum has no counterpart. Background (no page in the note).
- [LIT-2037](../literature.d/LIT-2037.md): the paper cites the review for the Kramers form of escape time and fits that form against a power law in weight decay. The Kramers fit loses (ΔAIC = +19.3), and the escape is read as drift-dominated rather than activated (App. C). Background.
- [THEORY-1370](THEORY-1370.md): the paper rejects an Eyring–Kramers form for grokking's escape on six points (App. C) and reads the escape as drift-dominated, a tilt added by hand, so it never enters the small-noise regime that reading is about. Background.
- [QUESTION-511](../questions.d/QUESTION-511.md): a contrast: the direction that becomes unstable is the largest covariance direction, at β = 1/λmax(Cov z), not a weak one becoming informative (no page in the note).
- [LIT-618](../literature.d/LIT-618.md): background: this work's NC1 is the order parameter in which the bifurcation arcs and grokking plateaus are read, against the probe's coordinate log(β/βc) (no page in the note).
- [CASE-112](../cases.d/CASE-112.md): To make its pitchfork escape at all, Yang adds to the normal form a tilt −γU′(ε) "from the encoder's upstream loss component that favors the memorization basin" (App. C), the case's h, and finds escape times that grow without bound as the tilt's weight decay goes to zero.
- [CLAIM-828](../claims.d/CLAIM-828.md): Yang's probe has a secondary threshold βc⁽²⁾ = 1/λmax(Σwithin) inside each supercluster, so a child split comes only after its parent's: a gating of the same kind, on a detached probe, ordered by covariance. "Verification at the secondary scale" is left to future work.
- [LIT-345](../literature.d/LIT-345.md): Background: Yang (§4) uses this work's modular-addition grokking setup and its mechanistic reading of the solution, and adds only a probe coordinate: a crossing near step 40 in all runs, then an escape whose time falls with weight decay.
- [CLAIM-408](../claims.d/CLAIM-408.md): a parallel in another domain. The probe obeys the same pitchfork normal form, ε̇ = (β − βc)ε − αε³ plus noise, the symmetric state losing stability as β crosses βc.
- [LIT-864](../literature.d/LIT-864.md): background. Yang cites the work's saddle-to-saddle plateaus as "reminiscent" of the lag between the probe's crossing and the visible split; no link is derived.
- [CLAIM-802](../claims.d/CLAIM-802.md): a contrast: the transition is a dynamical instability of a detached probe's loss at a saddle, nothing like training carrying out a blow-up.
- [THEORY-782](THEORY-782.md): background: modular-addition grokking read as a probe's crossing near step 40, a plateau, and an escape driven by weight decay (τ ∝ WD^−1.23, six points); nothing of a critical training fraction.
