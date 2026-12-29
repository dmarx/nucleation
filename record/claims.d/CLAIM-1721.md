---
number: 1721
status: Proposed
formerly:
- CLAIM-tmp4ycwy
title: 'Preconditioned gradient descent on an underdetermined least-squares problem selects the solution a Gaussian prior with the preconditioner as covariance would'
short_label: "Preconditioner as prior"
statement: >-
  For an underdetermined linear system Aw = b with A of full row rank,
  gradient descent on the squared residual preconditioned by a fixed
  positive-definite P, started from w_0 with a step small enough to
  converge, converges to w_0 + PAᵀ(APAᵀ)⁻¹(b − Aw_0), the data-consistent
  solution nearest w_0 in the metric P⁻¹, which is the MAP estimate under
  the Gaussian prior N(w_0, P) conditioned on the constraint; so in this
  setting the implicit bias of the learning dynamics is an explicit
  Gaussian prior whose mean is the initialization and whose covariance is
  the preconditioner
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: an instance meeting the conditions where the
  iterates converge elsewhere.
version: 1
tags:
- learning-theory
- probabilistic-modeling
date: '2026-12-04'
line:
- formal-apparatus
- learned-structure
summary: >-
  A's construction, from §2 of the turn on preconditioning and inductive
  priors, from zero start, with the assistant's numerical check and its
  extension to a nonzero start, which identifies initialization with the
  prior's mean. The wording is A's; adopting it is the owner's call. The
  extension's wording is the assistant's (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CLAIM-1742 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1721: Preconditioned gradient descent on an underdetermined least-squares problem selects the solution a Gaussian prior with the preconditioner as covariance would

## The result

For full-row-rank A, a fixed positive-definite P and a step size below
2/λ_max(APAᵀ), the iterates w_(t+1) = w_t − ηPAᵀ(Aw_t − b) from w_0
converge to

w* = w_0 + PAᵀ(APAᵀ)⁻¹(b − Aw_0).

That is the solution of Aw = b nearest w_0 in the norm ‖·‖_(P⁻¹). The
iterates stay in w_0 + range(PAᵀ), and the residual contracts on it. It
is also the MAP estimate under w ∼ N(w_0, P) conditioned on Aw = b. From
w_0 = 0 this is A's statement.

A's example is P = diag(9, 1) and the one observation w₁ + w₂ = 1, which
gives w = (0.9, 0.1). Every solution fits the observation, and only the
learning geometry differs.

## Notes

- The assistant checked the result numerically on random instances (n = 7,
  m = 3). The iterates match the closed form and the KKT solution of the
  constrained problem to machine precision.
- **The assistant's addition.** With a nonzero start the initialization is
  the prior's mean and the preconditioner its covariance. That ties
  together the "initialization" and "preconditioning" rows of A's
  table of mechanisms ([CLAIM-1742](CLAIM-1742.md)).
- **A's limits, kept.** A general adaptive optimizer need not correspond
  to a fixed prior. A fixed positive-definite preconditioner does not move
  a smooth objective's stationary points. Implicit bias can also come from
  finite budgets, stochasticity or paths.
- **Prior art.** The result is known as the implicit bias of steepest
  descent under a norm, in the literature on optimization geometry. The
  record holds no reading of that literature.
