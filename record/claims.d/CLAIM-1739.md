---
number: 1739
status: Proposed
formerly:
- CLAIM-tmpb3bx1
title: 'Gradient descent after a linear change of representation x = Az is gradient descent in the original coordinates preconditioned by AAᵀ'
short_label: "x = Az preconditions GD"
statement: >-
  If x = Az for an invertible linear A, gradient descent on L in the
  coordinates z, z_(t+1) = z_t − ηAᵀ∇_x L, carried back to x, is x_(t+1) =
  x_t − ηAAᵀ∇_x L, gradient descent in the original coordinates
  preconditioned by P = AAᵀ; so a linear change of representation is a
  preconditioning operation, which improves the efficacy of later updates
  without supplying any information about the problem
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: an invertible A for which the two
  trajectories differ.
version: 1
tags:
- learning-theory
- mathematics
date: '2026-12-04'
line:
- formal-apparatus
- learned-structure
summary: >-
  A's construction, from §4 of the turn on preconditioning and thinking,
  with A's condition-number illustration from §3, both checked numerically
  by the assistant. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1011, CLAIM-1089, THEORY-2440 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1739: Gradient descent after a linear change of representation x = Az is gradient descent in the original coordinates preconditioned by AAᵀ

## The result

Since ∇_z L = Aᵀ∇_x L, the update z_(t+1) = z_t − ηAᵀ∇_x L carried back
by x = Az gives x_(t+1) = x_t − ηAAᵀ∇_x L. The assistant checked this
numerically: the trajectories agree to machine precision on a random
quadratic with random invertible A.

A's illustration is a positive-definite quadratic with condition number
9. Gradient descent at its best fixed step contracts the error by
(κ − 1)/(κ + 1) = 0.8 per iteration, so it needs 21 iterations to cut the
error norm by 99%. Newton's step (P = H⁻¹, η = 1) needs one. This leaves
out the cost of building and applying the preconditioner, which A says
"is precisely what makes the analogy valuable".

## Notes

- The record's case is [CLAIM-1011](CLAIM-1011.md): a function-preserving rescaling of a
  ReLU network is a change of per-coordinate step sizes. [CLAIM-1089](CLAIM-1089.md) holds
  that such a change belongs to the procedure, not the learner. A applies
  that qualification to thinking tokens. Acquiring a better representation
  is not, by itself, acquiring a capacity to learn.
- A positive-definite preconditioner keeps a smooth objective's
  stationary points ([CLAIM-366](CLAIM-366.md)). A sets preconditioning, which improves the
  realization of a problem, against reorganization, which can change the
  problem. The boundary is the one on developmental preconditioning filed
  in the pull request filing the synthesis on the governance of becoming.
- A's hypothesis is that a model's generated reformulation can be a
  representational preconditioner. It is distinct from information
  acquisition, memoization and algorithm acquisition, and two equivalent
  formulations can differ in ease for a given model with no information
  added. Trained linear transformers implement preconditioned descent in
  context ([THEORY-2440](../theory.d/THEORY-2440.md)), and von Oswald et al.'s GD++ transforms its own
  inputs to improve conditioning ([LIT-792](../literature.d/LIT-792.md)).
