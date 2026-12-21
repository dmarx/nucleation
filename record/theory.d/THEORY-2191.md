---
number: 2191
status: Proposed
formerly:
- THEORY-tmpm3ux2
promote_when: >-
  An independent run, with the authors' code or a reimplementation,
  reproduces in the hierarchical deep-linear setting the sign flip of the
  Bayesian influence and its peaks aligned with each level of the
  hierarchy, across several training seeds and over SGLD settings not
  chosen by agreement with leave-one-out; and reproduces in a small
  transformer the timing effect of upweighting induction tokens, speeding
  in the window where the influence falls and delaying earlier, across
  seeds. Not met by a restatement that cites this paper. Not defeated by
  a showing that SGD's stages and the Bayesian posterior's differ, which
  the title does not assert.
title: 'Bayesian influence flips sign during training'
statement: >-
  Lee, Smith, Adam and Hoogland find that the Bayesian influence of one
  training sample on another, estimated as a negative posterior covariance
  from sampling localized at each checkpoint, changes in sign and magnitude
  over training: in a two-layer linear network on a hierarchical dataset it
  flips sign and peaks as each level of the hierarchy is learned, in small
  language models token-class influences shift around induction-circuit
  formation, and upweighting induction tokens speeds induction heads in the
  window where that influence falls and delays them earlier
version: 1
tags:
- learning-theory
- loss-landscapes
date: '2026-11-22'
source:
- LIT-3001
bears_on:
- QUESTION-363
- QUESTION-518
- QUESTION-217
summary: >-
  Lee, Smith, Adam & Hoogland (2025), [LIT-3001](../literature.d/LIT-3001.md), read in [NOTE-2279](../notes.d/NOTE-2279.md).
  Influence as a susceptibility that changes at stage transitions. The
  sharp edges: the theory is for a Bayesian posterior split between two
  phases, and the link to SGD is the paper's "primary theoretical gap";
  peaks are predicted only "under some conditions"; in the toy, the order
  of the peaks is the order of the modes' strengths. A.2 names the
  "Type-B" transition, equal loss with a falling LLC, without testing it.
  Proposed until reproduced.
---
<!-- pattern-ok-file: retired-citations CLAIM-774, CLAIM-802 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2191: Bayesian influence flips sign during training

## Source

Lee, Smith, Adam & Hoogland (2025), "Influence Dynamics and Stagewise
Data Attribution", ICLR 2026, arXiv 2510.12071, [LIT-3001](../literature.d/LIT-3001.md), read in
[NOTE-2279](../notes.d/NOTE-2279.md).

## What was actually shown

- **Derived:** for a posterior that is a two-phase mixture, the
  covariance of two losses has a between-phase term
  πUπV(µi,U − µi,V)(µj,U − µj,V), which can carry either sign and is
  largest at an even split (§2.3).
- **Observed, toy:** in a two-layer linear network on Saxe's eight-item
  hierarchy, the BIF, an analytic influence through Saxe's closed-form
  mode strength and leave-one-out retraining agree that influence varies
  non-monotonically, flips sign, and peaks at each branching (§3); an
  ablation's effect is largest at the influence peak (C.5).
- **Observed, language models:** token-class influences in Pythia-14M
  shift with induction-circuit formation and delimiter learning (§4,
  D.3); timed upweighting of induction tokens in a 3M-parameter
  transformer accelerates induction heads at 4k–5.5k steps and delays or
  disrupts them earlier (D.4), on one initialization and data order.

## What this does not say

- That SGD follows the Bayesian posterior's transitions (§5's gap).
- That influence peaks in any given model; "under some conditions".
- That the peaks order by dependency. In the toy they follow the modes'
  strengths, the order of [THEORY-740](THEORY-740.md).
- Anything measured about the LLC over training; Type-B transitions are
  named in A.2, not shown.

## Parallels

- [NOTE-1188](../notes.d/NOTE-1188.md): background. Lee et al. cite Wang et al. among the works on stagewise development and use the same SGLD machinery for a per-sample, second-moment observable, the Bayesian influence, in place of a (refined) learning coefficient.
- [CLAIM-774](../claims.d/CLAIM-774.md): analytic influence is computed in the same two-layer linear network under gradient flow, through each mode's time-dependent strength. Under the claim's spectral-norm descent the modes' timing would change, and so would the timing of their influence peaks, but the paper considers no other optimizer. Background (no page in the note).
- [LIT-862](../literature.d/LIT-862.md): background, extended: the toy model (§3, C.1, C.6) is this work's hierarchical dataset and dynamics, and adds the influence of one item on another, which flips sign and peaks as each level is learned ("the time point of the branching node matches the peaks in influence").
- [QUESTION-511](../questions.d/QUESTION-511.md): the between-phase part of the influence, πUπV(µi,U − µi,V)(µj,U − µj,V), picks out the samples on which two phases disagree, which may be samples a weak direction carries; the paper does not connect it to small eigenvalues (no page in the note).
- [THEORY-2160](THEORY-2160.md): The same group extends the method: the same localized SGLD at checkpoints, with a per-sample covariance for the LLC, matching language-model stages to the same structures. They cite this work, with Carroll et al. 2025 ([LIT-3049](../literature.d/LIT-3049.md)), for Type-B transitions, equal-loss transitions with a falling LLC, a name for the decreases the reading reports ([QUESTION-518](../questions.d/QUESTION-518.md)). Neither supports nor contradicts the reading.
- [THEORY-1275](THEORY-1275.md): background: the authors place themselves in the line reading training's stages as the Bayesian posterior's transitions and name the link to SGD as their main gap, as [THEORY-1275](THEORY-1275.md)'s comparison of SGD's chain with critical sample sizes does.
- [CLAIM-802](../claims.d/CLAIM-802.md): background: its transitions are posterior mass moving between two regions U and V; no resolution appears.
