---
status: Open
title: 'Work out the linear-readout capacity for typical sparse inputs: a lower bound, and nonnegative features with a bias'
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
- CLAIM-tmpn07if
- CLAIM-tmpkl67r
- QUESTION-120
summary: >-
  Filed at the owner's "File offers 1 and 2" with [CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md), which
  shows that a linear readout of k-sparse inputs with random signs costs
  about k log m dimensions, not Garg, Kleinberg and Peng's worst-case k²
  ([THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md)). Two things are left. First, a lower bound for a
  linear readout in the typical case. Second, the nonnegative case that
  the toy model of superposition and the atomic-features paper use,
  where signs are not random and a bias can remove a mean interference.
  The plan is the assistant's (Claude, in this session).
---

<!-- inactive-ok-file: CLAIM-tmpn07if CLAIM-tmpkl67r THEORY-tmpm2y48 — Proposed and new; the claims this lead advances and the reading they rest on -->

# LEAD-tmppd6yi: Work out the linear-readout capacity for typical sparse inputs: a lower bound, and nonnegative features with a bias

## The plan

1. **A lower bound for random-sign inputs.** Under a linear readout,
   show that d = Ω(k log(m/k)) or similar is needed for every feature to
   be within ε with probability 1 − η, or find a construction that does
   better. Start from the paper's rank argument restricted to the
   typical case. Since BᵀA must still be near 1 on the diagonal, Alon's
   lemma gives Ω(log m/(μ² log(1/μ))) for any off-diagonal bound μ, and
   the question is how large μ may be when signs are random.
   Read the randomized point-query literature first: CountMin
   ([LIT-tmpojmvx](../literature.d/LIT-tmpojmvx.md)) and CountSketch ([LIT-tmp9sjo3](../literature.d/LIT-tmp9sjo3.md)), registered Deferred
   for this step, which Nelson, Nguyễn and Woodruff ([NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md)) cite
   with O(ε⁻¹ log n) rows for each fixed input. The typical-case bound
   may be known there in the sketch's randomness rather than the
   input's.
2. **Nonnegative features with a bias.** Take values in [0, 1] and a
   random support of size k drawn from given feature probabilities.
   Read with B and a bias t, as in the toy model, and ask what d is
   needed for every feature to be within ε with probability 1 − η.
   - Formally: the bias absorbs the mean of Σ zⱼ⟨bᵢ, aⱼ⟩, and the
     fluctuation is the √k term of [CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md), if A can be chosen
     with mixed-sign interference.
   - By simulation: extend the filer's script (random ±1 matrices,
     m = 4000) to nonnegative inputs, with and without the bias.
3. **Trained toy models.** For toy models trained on expected loss,
   measure the largest error on held-out sparse inputs against d. Ask
   whether it scales as √(k/d), as k/√d, or otherwise.

## What it would settle

- Whether [CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md)'s linear-in-k upper bound is the order, and so
  whether the linear/nonlinear gap is only log factors in the typical
  case.
- Whether [CLAIM-tmpkl67r](../claims.d/CLAIM-tmpkl67r.md)'s k² regime is the one trained toy models are
  in.
- For [QUESTION-120](../questions.d/QUESTION-120.md)'s superposition thread, which capacity counts:
  incoherence at ε/k or at ε/√k.
