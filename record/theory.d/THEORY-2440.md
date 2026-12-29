---
number: 2440
status: Proposed
formerly:
- THEORY-tmpdh9yv
promote_when: >-
  A reading of the work confirms that Ahn and colleagues prove that
  trained linear transformers on random linear regression implement
  preconditioned gradient descent in context, the preconditioner adapted
  to the input distribution and sample size. Whether the account is right
  is not asserted.
title: 'Linear transformers trained on random linear regression implement preconditioned gradient descent in context, with the preconditioner adapted to the input distribution and sample size'
short_label: "ICL as preconditioned GD"
statement: >-
  Ahn and colleagues prove that for linear transformers trained on random
  instances of linear regression, the global minimizer of the training
  loss for one attention layer implements a single step of preconditioned
  gradient descent whose preconditioner adapts to the input covariance and
  to finite-sample variance, and that critical points of deeper models
  implement multiple steps of preconditioned descent, with a variant in
  which the preconditioner is learned layer by layer
version: 1
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
source:
- LIT-3492
summary: >-
  Ahn et al., transformers learn to implement preconditioned gradient
  descent (2023). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is stated
  from the assistant's prior knowledge of the work. The work is unread, so
  the statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is a
  reason to read the work sooner (the owner, 2026-12-02). The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1739, THEORY-2313 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2440: Linear transformers trained on random linear regression implement preconditioned gradient descent in context, with the preconditioner adapted to the input distribution and sample size

Ahn et al., transformers learn to implement preconditioned gradient descent (2023).

## The account, as expected

Ahn and colleagues prove that for linear transformers trained on random instances of linear regression, the global minimizer of the training loss for one attention layer implements a single step of preconditioned gradient descent whose preconditioner adapts to the input covariance and to finite-sample variance, and that critical points of deeper models implement multiple steps of preconditioned descent, with a variant in which the preconditioner is learned layer by layer.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is a literal case of the preconditioning A carries into thinking: training installs a preconditioner the model applies to its context ([THEORY-481](THEORY-481.md), [THEORY-2313](THEORY-2313.md)). By [CLAIM-1739](../claims.d/CLAIM-1739.md), a learned linear change of representation is a preconditioner, so the per-layer variant is a representation being built for later layers.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. The setting is linear regression with linear attention. It says nothing about whether natural-language reasoning constructs preconditioners.
