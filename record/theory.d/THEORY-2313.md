---
number: 2313
status: Proposed
formerly:
- THEORY-tmp8xq94
promote_when: >-
  An independent analysis of Transformers trained by next-token prediction
  on sequences whose generating parameters change per sequence finds, by an
  intervention and not only by probes or loss matching, that early layers
  bind tokens into an in-context training set and later layers optimize an
  in-context objective over it: for example, that editing the decoded
  training set or the preconditioned inputs changes predictions as the
  optimizer would. Whether such optimization occurs in language models is
  not asserted.
title: 'Trained transformers bind tokens, then optimize in context'
statement: >-
  von Oswald and colleagues propose that Transformers trained only by
  next-token prediction on synthetic sequences whose generating parameters
  change per sequence learn in context by mesa-optimization: early layers
  bind consecutive tokens into an in-context training set, and later layers
  optimize a least-squares objective over it, exactly one gradient step for
  one linear self-attention layer on constructed tokens and approximately
  preconditioned descent toward ridge regression for deeper linear and
  softmax models; a mesa-layer that solves that regression exactly by
  recursive least squares matches or beats the deep models
version: 2
history:
- version: 2
  date: '2026-11-26'
  note: >-
    At the owner's prompting, the reading's bearings on the record's own
    claims and questions were filed: it corroborates CLAIM-118, and it bears
    on QUESTION-020 and QUESTION-161. The account is unchanged.
tags:
- learning-theory
- representation-learning
date: '2026-11-26'
source:
- LIT-3313
extends:
- THEORY-169
bears_on:
- QUESTION-159
- QUESTION-020
- QUESTION-161
corroborates:
- CLAIM-118
summary: >-
  von Oswald et al. (2023), [LIT-3313](../literature.d/LIT-3313.md), read in [NOTE-2426](../notes.d/NOTE-2426.md). The exact
  part is Proposition 1, a one-layer gradient-step identity, together with
  the mesa-layer, which optimizes by construction. Everything about deep and
  softmax models rests on matched loss curves, weight structure, linear
  probes and distillation, so Proposed. It extends [THEORY-169](THEORY-169.md) with a further
  exact identity and a ridge-learner layer, and it bears on [QUESTION-159](../questions.d/QUESTION-159.md)
  without answering it. The wording is the reader's, revised by the filer;
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1748, THEORY-2440 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations THEORY-1871, THEORY-2050 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2313: Trained transformers bind tokens, then optimize in context

von Oswald et al., "Uncovering mesa-optimization algorithms in Transformers" (2023), [LIT-3313](../literature.d/LIT-3313.md).

## The account

"we refer to this hypothetical acquired process as mesa-optimization, to
distinguish it from the base-optimization of Eq. 1" (p. 2). The first
layer's mechanism "exactly coincides with the first layer of the induction
head circuit" (p. 6). One causally masked linear self-attention head's
transformation "is identical to the gradient-induced update" (Proposition
1, p. 3). Deeper models show that "Base-optimization has therefore
discovered a hybrid algorithm that descends over layers the mesa-objective"
(p. 7).

## What it does not show

- **That deep or softmax models execute Proposition 2.** The paper concedes
  that the compressed fit is hard "to connect it exactly to the theoretical
  construction of Proposition 2".
- **That probed quantities are used.** No intervention is reported.
- **Anything about language models.** "Strictly speaking, these results are
  not sufficient to make claims on whether mesa-optimization is occurring
  within standard Transformers" (Appendix G).

## Parallels

- [THEORY-2050](THEORY-2050.md): deeper trained models behave like ridge or least squares rather than one gradient step, on autoregressive tasks with linear probes, and the Sherman–Morrison construction is realized as an actual layer, the mesa-layer. Neither paper's evidence on trained models is an exact identity. A parallel, consistent (no page in the note).
- [THEORY-1871](THEORY-1871.md): the mesa-layer, "a locally optimal fast weight programmer", places the delta rule between Hebbian fast weights and exact optimization, and the paper uses that account's DPFP features in its language-model runs. It offers no new test of the capacity clause. A parallel and an extension (no page in the note).

## Note of 2026-12-04: the turns on susceptibility, in-context learning and thinking tokens

The mesa-layer's recursive least squares is A's exact case of learning
that changes later susceptibility to learning. Each example updates the
matrix through which later examples update the learner ([CLAIM-1748](../claims.d/CLAIM-1748.md)).
Ahn et al. on trained linear transformers implementing preconditioned
descent ([THEORY-2440](THEORY-2440.md)) is a further precedent.
