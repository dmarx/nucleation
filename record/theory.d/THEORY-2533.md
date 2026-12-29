---
number: 2533
status: Proposed
formerly:
- THEORY-tmpvg4x4
promote_when: >-
  A reading of the work confirms that Wilson and colleagues state
  adaptive gradient methods can select solutions that generalize worse
  than gradient descent's, shown on a constructed overparameterized
  problem and on deep-learning benchmarks. Whether the account is right
  is not asserted.
title: 'Adaptive gradient methods can converge to solutions that generalize worse than those of gradient descent'
short_label: "Adam generalizes worse"
statement: >-
  Wilson and colleagues find that adaptive gradient methods such as
  AdaGrad, RMSProp and Adam can converge to different solutions from
  (stochastic) gradient descent, constructing an overparameterized
  linearly separable problem on which the adaptive methods reach a
  solution with test error near one half while gradient descent reaches
  the minimum-norm solution with zero test error, and reporting on
  several deep-learning benchmarks that the adaptive methods' solutions
  generalized worse even where their training loss was as low or lower
version: 1
tags:
- learning-theory
- anthology-candidate
date: '2026-12-05'
source:
- LIT-3585
corroborates:
- CLAIM-1721
- CLAIM-1855
summary: >-
  Wilson, Roelofs, Stern, Srebro and Recht, The Marginal Value of
  Adaptive Gradient Methods (2017). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1721 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2533: Adaptive gradient methods can converge to solutions that generalize worse than those of gradient descent

Wilson, Roelofs, Stern, Srebro and Recht (2017), arXiv 1705.08292 ([LIT-3585](../literature.d/LIT-3585.md)).

## The account, as expected

Wilson and colleagues find that adaptive gradient methods such as AdaGrad,
RMSProp and Adam can converge to different solutions from (stochastic)
gradient descent, constructing an overparameterized linearly separable
problem on which the adaptive methods reach a solution with test error
near one half while gradient descent reaches the minimum-norm solution
with zero test error, and reporting on several deep-learning benchmarks
that the adaptive methods' solutions generalized worse even where their
training loss was as low or lower.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1721](../claims.d/CLAIM-1721.md): the geometry an optimizer imposes selects
which of many interpolating solutions is learned, and so what generalizes;
the constructed problem is an underdetermined one of the kind that claim
derives exactly for a fixed preconditioner. It corroborates [CLAIM-1855](../claims.d/CLAIM-1855.md):
an adaptive procedure has an inductive bias of its own and can do worse
than a non-adaptive one, so adaptivity is not universally better. No new
claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The constructed problem is an existence result, not a finding that
adaptive methods generalize worse in general. The deep-learning comparisons
depend on hyperparameter tuning, and later comparisons with wider searches
reported the gap narrowing or closing on some tasks; this is the well-known
criticism of the paper's empirical half.
