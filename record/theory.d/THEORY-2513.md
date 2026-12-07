---
number: 2513
status: Proposed
formerly:
- THEORY-tmp3f1i6
promote_when: >-
  A reading of the work confirms that Tao et al. state that the
  compute-optimal vocabulary size grows with the compute budget, more
  slowly than the other parameters, and most large models are
  under-vocabularied. Whether the account is right is not asserted.
title: 'The compute-optimal vocabulary size of a language model grows with its compute budget, and most large models'' vocabularies are smaller than optimal'
statement: >-
  Tao, Liu, Dou, Muennighoff, Wan, Luo, Lin and Wong find, by fitting
  scaling laws in which vocabulary size is a variable beside the model's
  other parameters and its training data, that the compute-optimal
  vocabulary grows with the compute budget, more slowly than the
  non-vocabulary parameters, and that most current large language models
  use vocabularies smaller than their budgets warrant
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-05'
source:
- LIT-3616
corroborates:
- CLAIM-1858
- CLAIM-1847
summary: >-
  Tao, Liu, Dou, Muennighoff, Wan, Luo, Lin and Wong, scaling laws with
  vocabulary (2024). The account the record expects to draw from the
  work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred.").
  It is stated from the assistant's prior knowledge of the work. The
  work is unread, so the statement is unverified until read, and the
  record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3616 — Deferred; the unread source of the expected account -->

# THEORY-2513: The compute-optimal vocabulary size of a language model grows with its compute budget, and most large models' vocabularies are smaller than optimal

Tao, Liu, Dou, Muennighoff, Wan, Luo, Lin and Wong (2024), Advances in Neural Information Processing Systems 37.

## The account, as expected

Tao, Liu, Dou, Muennighoff, Wan, Luo, Lin and Wong find, by fitting
scaling laws in which vocabulary size is a variable beside the model's
other parameters and its training data, that the compute-optimal
vocabulary grows with the compute budget, more slowly than the
non-vocabulary parameters, and that most current large language models
use vocabularies smaller than their budgets warrant.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1858](../claims.d/CLAIM-1858.md): the right representational resolution of
a language model's input, its vocabulary size, moves with the resources of
the system that uses it. It corroborates [CLAIM-1847](../claims.d/CLAIM-1847.md) on the side of the
consumer's capabilities: a larger model is fit by a larger vocabulary. It
is one of the manipulations [LEAD-407](../leads.d/LEAD-407.md) would separate, and it leaves
[QUESTION-583](../questions.d/QUESTION-583.md) open: it concerns how many tokens, not whether raising
the budget moves the boundaries of those already held.

## What it does not show

That the work states this, until it is read. The laws are fitted on
models far smaller than those they extrapolate to, with one family of
tokenizers and a loss normalized for vocabulary; the optimum is over
vocabulary size under a given tokenizer algorithm and corpus, not over
which tokens a vocabulary holds.
