---
number: 1748
status: Proposed
formerly:
- CLAIM-tmpe9nq3
title: 'A context can change not only what a model outputs but how later inputs affect it, and the change is a contextually acquired developmental organization only if it is retained, generalizes and alters the cost or reliability of further learning'
short_label: "Context sets sensitivity"
statement: >-
  With persistent parameters fixed, adding an experience e to a context c
  can change not only the model's response to a later input x, f_θ(c ⊕ e,
  x) − f_θ(c, x), but its local susceptibility to such inputs, J_x(c ⊕ e,
  x) − J_x(c, x); since almost any nonlinear model shows the second, it
  marks contextually acquired developmental organization only where the
  change is retained across the episode, generalizes across later
  encounters and changes the cost or reliability of further learning, as
  in recursive least squares, where each example updates the matrix
  governing later updates
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that in language models every in-context change in how later
  demonstrations are learned is explained by the information the earlier
  demonstrations add, with no retained change in the efficiency of later
  learning.
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-04'
line:
- learned-structure
- learning-and-inquiry
rests_on:
- CLAIM-118
- CLAIM-756
grounds:
- THEORY-2313
- THEORY-169
summary: >-
  A's, from §§1–5 of the turn on in-context learning: "We should
  investigate whether a model can learn in context how to be influenced by
  its context." The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2313 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1748: A context can change not only what a model outputs but how later inputs affect it, and the change is a contextually acquired developmental organization only if it is retained, generalizes and alters the cost or reliability of further learning

## A's quantities

With fixed weights θ, a model responds y = f_θ(c, x). An experience e gives
c′ = c ⊕ e. The ordinary in-context question is f_θ(c′, x) − f_θ(c, x).
The higher-order one is J_x(c′, x) − J_x(c, x), where J_x = D_x f_θ.
Infinitesimally, that is the mixed derivative D_cD_x f_θ. For discrete
tokens it is probed by embedding perturbations or finite counterfactuals.

A grants that a change of the Jacobian is very weak by itself, since
almost any nonlinear contextual model shows one.

## The exact case

Recursive least squares with inverse information matrix P_t has gain
k_t = P_tx_t/(1 + x_tᵀP_tx_t), update
w_(t+1) = w_t + k_t(y_t − x_tᵀw_t), and
P_(t+1) = P_t − P_tx_tx_tᵀP_t/(1 + x_tᵀP_tx_t). Every example changes the
matrix through which later examples update the learner. The record holds
in-context recursive least squares as a mesa-layer ([THEORY-2313](../theory.d/THEORY-2313.md), [LIT-3313](../literature.d/LIT-3313.md)).
It is not evidence that language models do this in general.

## Notes

- **A's example.** Teaching a model a notation lets it read expressions in
  the notation. The further achievement is that learning further concepts
  stated in the notation becomes easier ([CLAIM-756](CLAIM-756.md)).
- **Learning is not the substrate.** Learning in [TERM-131](../terms.d/TERM-131.md)'s sense is
  allowed within an episode. [CLAIM-118](CLAIM-118.md) and [CLAIM-074](CLAIM-074.md) tell context from
  interpreter by what each carries, not by substrate.
- **Pretraining.** It engineers a model's susceptibility to context, and
  meta-training such as MetaICL ([LIT-2803](../literature.d/LIT-2803.md)) engineers it further. Learning
  efficiently is still not intelligence in [CLAIM-1580](CLAIM-1580.md)'s sense (the claim
  filed in the pull request filing the turns on pretraining and self-play).
