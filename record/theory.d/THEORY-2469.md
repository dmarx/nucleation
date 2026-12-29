---
number: 2469
status: Proposed
formerly:
- THEORY-tmpzibgp
promote_when: >-
  A check of the proofs of Theorems 1 and 2 (Appendices C–D of arXiv
  2402.10877v7), or an independent proof, confirming that under
  Assumptions 1–2 and the full family of mixed local interventions the
  shift-conditioned policy determines the DAG and the joint over the
  utility's ancestors exactly for generic parameters, and a no-false-edge
  subgraph with parameter error linear in small δ otherwise.
title: 'Robustness to every local intervention fixes a causal model of the utility''s ancestors, at the level of the policy'
short_label: "Robustness needs causes"
statement: >-
  Richens and Everitt prove that in a finite, unmediated, single-decision
  causal influence diagram with domain dependence, a policy that keeps
  regret within δ under every mixture of local interventions on a
  causally sufficient set of variables, conditioned on the shift,
  determines for almost all diagrams the causal graph and joint
  distribution over the utility's ancestors, as a subgraph with no false
  edges and parameters within an error linear in small δ, and that an
  approximate causal model conversely yields regret-bounded policies; so
  at the level of the policy, not its implementation, such robustness is
  equivalent to an approximate causal model
version: 1
warrant: demonstrated
defeated_if: >-
  An error in Theorem 1 or 2: a generic diagram meeting the assumptions
  whose shift-conditioned optimal policies are consistent with two
  different graphs or joints over the utility's ancestors.
tags:
- causality
- agency
- learning-theory
date: '2026-12-03'
source:
- LIT-3467
bears_on:
- QUESTION-362
- QUESTION-575
summary: >-
  Richens & Everitt (2024), [LIT-3467](../literature.d/LIT-3467.md), read in [NOTE-2448](../notes.d/NOTE-2448.md). Proposed
  until the proofs are checked: the reading followed Theorem 2's proof and
  skimmed Theorem 1's. It is the causal precedent of [THEORY-1249](THEORY-1249.md), and like
  it holds of every implementation of the policy ([THEORY-1260](THEORY-1260.md)). It does
  not cover mediated decisions, which include a learner's acquiring a
  capability ([ARG-284](../arguments.d/ARG-284.md)).
---
<!-- pattern-ok-file: retired-citations ARG-284 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# THEORY-2469: Robustness to every local intervention fixes a causal model of the utility's ancestors, at the level of the policy

## Source

Richens and Everitt (2024), [LIT-3467](../literature.d/LIT-3467.md), Theorems 1–3 and Corollary 1
(pp. 5–7); read in [NOTE-2448](../notes.d/NOTE-2448.md).

## What was actually shown

That a reconstructor who knows the variables, the utility and the shifts
can recover the causal graph and the joint over the utility's ancestors
from the agent's shift-conditioned policy, exactly at zero regret for
almost all diagrams, approximately at regret δ; and that an approximate
model suffices for bounded regret. In the authors' words, "learning an
approximate causal model of the data generating process is necessary and
sufficient for learning regret-bounded policies under local
interventions" (p. 6).

## What it does not show

- That the agent holds the model internally: the policy "does not specify
  how this policy is generated" (p. 18). [THEORY-1260](THEORY-1260.md)'s point carries over.
- Anything for mediated decisions, where the decision affects the
  utility's ancestors, or for a shift family short of every local
  intervention.
- Anything about predictions of interventions, as against decisions under
  them.
