---
number: 483
status: Open
formerly:
- LEAD-tmpi30r9
title: 'Read Chen, Papadimitriou and Peng on memory for continual learning, with Van Waerebeke et al., Friedman and Meir, and Palmarini et al., for the scope of stored work and when revising a learned structure beats rebuilding it'
short_label: "Read on continual memory"
stage: specified
delegation: agent
method:
- reading
urgency: low
priority: 38
tags:
- learning-theory
- representation-learning
date: '2026-12-09'
line:
- learned-structure
- realizability
advances:
- CLAIM-761
- CLAIM-758
- CLAIM-1639
- QUESTION-495
summary: >-
  The continual-learning and unlearning works A10 of the exchange "Paper
  Neighborhood Overview" (ChatGPT, 2026-12-09) ties to stored work: Chen,
  Papadimitriou and Peng (2022, [LIT-4054](../literature.d/LIT-4054.md)), Van Waerebeke et al. (2025,
  [LIT-3998](../literature.d/LIT-3998.md)), Friedman and Meir (2026, [LIT-3905](../literature.d/LIT-3905.md)) and Palmarini, Lucas and
  Siddharth (2024, [LIT-3888](../literature.d/LIT-3888.md), which A10 ranks ninth for reading). All are
  registered Deferred and unread. A10 calls the first "a particularly
  important qualification" of [CLAIM-761](../claims.d/CLAIM-761.md); the dated note of 2026-12-09 on
  [CLAIM-761](../claims.d/CLAIM-761.md) already reads it as a limit of scope, not a qualification, so
  the reading would confirm a scope rather than move a claim. Ranked low
  for that reason. The plan is the assistant's (Claude, in this session).
---

# LEAD-483: Read Chen, Papadimitriou and Peng on memory for continual learning, with Van Waerebeke et al., Friedman and Meir, and Palmarini et al., for the scope of stored work and when revising a learned structure beats rebuilding it

## The plan

Read in this order.

1. Chen, Papadimitriou and Peng (FOCS 2022), [LIT-4054](../literature.d/LIT-4054.md). Copy: arXiv
   2204.10830. A10: "worst-case memory requirements grow at least linearly
   with the number of tasks, even when improper learning is permitted".
   Look for the task class, the lower-bound argument (A10: communication
   complexity), and any structured case the authors show escapes it.
2. Van Waerebeke, Lorenzi, Neglia and Scaman (ICML 2025), [LIT-3998](../literature.d/LIT-3998.md). Copy:
   PMLR v267, arXiv 2502.17323 and HAL. A10: minimax bounds on the cost of
   unlearning, "on when modifying a trained system beats rebuilding it".
   Look for the regime boundary and what it depends on.
3. Palmarini, Lucas and Siddharth (ICML 2024), [LIT-3888](../literature.d/LIT-3888.md). Copy: PMLR v235
   and arXiv 2306.07856. A10: reusable symbolic components extracted from
   a neural search policy, separating breadth reduction by amortized
   knowledge from depth reduction by abstraction. Say whether the paper
   measures the least cost of solving held-out tasks with and without the
   extracted library, which is what [CLAIM-761](../claims.d/CLAIM-761.md)'s witnesses need.
4. Friedman and Meir (ICLR 2026), [LIT-3905](../literature.d/LIT-3905.md). Copy: ICLR proceedings. A10:
   upper bounds "concerning learning plasticity". Read for whether a bound
   on cumulative loss grows with the time spent on earlier tasks.

File a NOTE and a THEORY for each work read.

## Outcomes

- [CLAIM-761](../claims.d/CLAIM-761.md): a lower bound that holds for unstructured task sequences and
  is escaped by structured ones confirms the scope the dated note gives;
  one that holds for every task class the record treats would be a limit
  to state in the claim's body, not a defeater, since the claim says only
  that stored work can lower least cost. Palmarini et al., if they measure
  held-out cost with and without the library, give an operational witness;
  if the gain is only in reliability under a fixed search, it is the
  [CLAIM-582](../claims.d/CLAIM-582.md) case the `defeated_if` sets aside.
- [CLAIM-1639](../claims.d/CLAIM-1639.md): a regime boundary between revising and rebuilding that
  depends on how much compiled structure the system holds would be an
  empirical counterpart to its construction (more compiled operations
  raise the cost of migration); file it as a CASE that illustrates the
  claim if it does.
- [CLAIM-758](../claims.d/CLAIM-758.md): a bound that worsens with time spent on earlier tasks, for
  later tasks outside their distribution, is evidence for
  overconsolidation as against plain forgetting; one that worsens only
  for tasks from the training distribution is the task-level overfitting
  its `defeated_if` keeps apart.
- [QUESTION-495](../questions.d/QUESTION-495.md): the revise-or-rebuild boundary is a priced case of
  learning that changes what can later be learned; the dated note says so
  if it is.
