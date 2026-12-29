---
number: 2538
status: Proposed
formerly:
- THEORY-tmp2gamw
promote_when: >-
  A reading of the work confirms that Duchi, Hazan and Singer state that
  adaptive subgradient methods that set their proximal term from the
  accumulated past gradients achieve regret comparable to that of the
  best fixed proximal term chosen in hindsight. Whether the account is
  right is not asserted.
title: 'Adapting the geometry of gradient steps to the gradients seen so far achieves regret comparable to the best fixed geometry chosen in hindsight'
short_label: "AdaGrad's regret bound"
statement: >-
  Duchi, Hazan and Singer propose AdaGrad, adaptive subgradient methods
  that set a diagonal or full-matrix proximal term from the accumulated
  outer products of past gradients, and prove regret bounds for online
  convex optimization comparable to those of the best such proximal term
  chosen in hindsight, with the largest gains on sparse data.
version: 1
tags:
- learning-theory
- information-geometry
date: '2026-12-05'
source:
- LIT-3601
corroborates:
- CLAIM-1855
summary: >-
  Duchi, Hazan and Singer, Adaptive subgradient methods (2010 report;
  2011). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1721 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2538: Adapting the geometry of gradient steps to the gradients seen so far achieves regret comparable to the best fixed geometry chosen in hindsight

Duchi, Hazan and Singer (2011), Journal of Machine Learning Research 12(61), 2121-2159; first as UC Berkeley EECS technical report UCB/EECS-2010-24, 2010.

## The account, as expected

Duchi, Hazan and Singer propose AdaGrad, adaptive subgradient methods
that set a diagonal or full-matrix proximal term from the accumulated
outer products of past gradients, and prove regret bounds for online
convex optimization comparable to those of the best such proximal term
chosen in hindsight, with the largest gains on sparse data.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

[CLAIM-1856](../claims.d/CLAIM-1856.md) rests on it: the claim's adaptive-optimization instance,
an optimizer geometry fixed by the data rather than universal, is this
account, so the THEORY belongs in its grounds. It corroborates
[CLAIM-1855](../claims.d/CLAIM-1855.md): the adaptive geometry competes with the best fixed
geometry in hindsight, over the family the bounds cover, without knowing
it beforehand, the generality of an apparatus that [CLAIM-1844](../claims.d/CLAIM-1844.md)
describes. [THEORY-427](THEORY-427.md), that Shampoo preconditions at least as well as
full-matrix AdaGrad, takes this account's full-matrix statistic as its
reference; [CLAIM-1721](../claims.d/CLAIM-1721.md) bears on what a preconditioner selects.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The guarantees are for online convex
optimization, relative to a family of proximal terms and up to
constants; they say nothing of nonconvex training, where AdaGrad's
ever-shrinking step sizes are a known weakness that later methods
(RMSProp, Adam) address. Comparable to the best in hindsight is a bound,
not equality.
