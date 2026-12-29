---
number: 524
status: Open
formerly:
- LEAD-tmppd6yi
title: 'Work out the linear-readout capacity for typical sparse inputs: a lower bound, and nonnegative features with a bias'
short_label: "Bound typical readout"
stage: specified
delegation: agent
method:
- formal
- empirical
- reading
urgency: medium
tags:
- learning-theory
- representation-learning
- mathematics
date: '2026-12-18'
line:
- formal-apparatus
- learned-structure
advances:
- CLAIM-2044
- CLAIM-2043
- QUESTION-120
summary: >-
  Filed at the owner's "File offers 1 and 2" with [CLAIM-2044](../claims.d/CLAIM-2044.md), which
  shows that a linear readout of k-sparse inputs with random signs costs
  about k log m dimensions, not Garg, Kleinberg and Peng's worst-case k²
  ([THEORY-2694](../theory.d/THEORY-2694.md)). Two things are left. First, a lower bound for a
  linear readout in the typical case. Second, the nonnegative case that
  the toy model of superposition and the atomic-features paper use,
  where signs are not random and a bias can remove a mean interference.
  The plan is the assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-2044, CLAIM-2043, THEORY-2694 — Proposed and new; the claims this lead advances and the reading they rest on -->

# LEAD-524: Work out the linear-readout capacity for typical sparse inputs: a lower bound, and nonnegative features with a bias

## The plan

1. **A lower bound for random-sign inputs.** Under a linear readout,
   show that d = Ω(k log(m/k)) or similar is needed for every feature to
   be within ε with probability 1 − η, or find a construction that does
   better. Start from the paper's rank argument restricted to the
   typical case. Since BᵀA must still be near 1 on the diagonal, Alon's
   lemma gives Ω(log m/(μ² log(1/μ))) for any off-diagonal bound μ, and
   the question is how large μ may be when signs are random.
   Read the randomized point-query literature first: CountMin
   ([LIT-4351](../literature.d/LIT-4351.md)) and CountSketch ([LIT-4350](../literature.d/LIT-4350.md)), registered Deferred
   for this step, which Nelson, Nguyễn and Woodruff ([NOTE-2598](../notes.d/NOTE-2598.md)) cite
   with O(ε⁻¹ log n) rows for each fixed input. The typical-case bound
   may be known there in the sketch's randomness rather than the
   input's.
2. **Nonnegative features with a bias.** Take values in [0, 1] and a
   random support of size k drawn from given feature probabilities.
   Read with B and a bias t, as in the toy model, and ask what d is
   needed for every feature to be within ε with probability 1 − η.
   - Formally: the bias absorbs the mean of Σ zⱼ⟨bᵢ, aⱼ⟩, and the
     fluctuation is the √k term of [CLAIM-2044](../claims.d/CLAIM-2044.md), if A can be chosen
     with mixed-sign interference.
   - By simulation: extend the filer's script (random ±1 matrices,
     m = 4000) to nonnegative inputs, with and without the bias.
3. **Trained toy models.** For toy models trained on expected loss,
   measure the largest error on held-out sparse inputs against d. Ask
   whether it scales as √(k/d), as k/√d, or otherwise.

## What it would settle

- Whether [CLAIM-2044](../claims.d/CLAIM-2044.md)'s linear-in-k upper bound is the order, and so
  whether the linear/nonlinear gap is only log factors in the typical
  case.
- Whether [CLAIM-2043](../claims.d/CLAIM-2043.md)'s k² regime is the one trained toy models are
  in.
- For [QUESTION-120](../questions.d/QUESTION-120.md)'s superposition thread, which capacity counts:
  incoherence at ε/k or at ε/√k.
