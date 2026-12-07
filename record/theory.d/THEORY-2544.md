---
number: 2544
status: Proposed
formerly:
- THEORY-tmpuxoag
promote_when: >-
  A reading of the work confirms that Strouse and Schwab state that the
  deterministic information bottleneck, which charges a representation
  its entropy rather than its mutual information with the input, has
  deterministic optimal encoders, found by an iterative algorithm.
  Whether the account is right is not asserted.
title: 'Replacing the information bottleneck''s compression term with the entropy of the representation makes its optimal encoders deterministic'
statement: >-
  Strouse and Schwab propose the deterministic information bottleneck,
  which charges a representation its entropy rather than its mutual
  information with the input, show that its optimal encoders are
  deterministic, hard clusterings of the input, give an iterative
  algorithm for them, and find that it does much better than the
  original bottleneck on its own objective, little worse on the original
  one, and faster.
version: 1
tags:
- information-theory
- representation-learning
date: '2026-12-05'
source:
- LIT-3625
summary: >-
  Strouse and Schwab, The deterministic information bottleneck (2016
  preprint; 2017). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3625 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2544: Replacing the information bottleneck's compression term with the entropy of the representation makes its optimal encoders deterministic

Strouse and Schwab (2016 preprint; Neural Computation, 2017).

## The account, as expected

Strouse and Schwab propose the deterministic information bottleneck,
which charges a representation its entropy rather than its mutual
information with the input, show that its optimal encoders are
deterministic, hard clusterings of the input, give an iterative
algorithm for them, and find that it does much better than the original
bottleneck on its own objective, little worse on the original one, and
faster.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

[CLAIM-387](../claims.d/CLAIM-387.md), that optimal deterministic bottleneck partitions at two
budgets need not nest, is stated in this work's objective; the account
is the provenance of that objective, not evidence for the claim, which
its own example demonstrates, so no relation is marked. The exchange
(A3) cites the work for compression relative to a target: which
distinctions a representation keeps is fixed by the relevance variable
and the trade-off parameter, not by the input alone, the bottleneck's
form of [CLAIM-1858](../claims.d/CLAIM-1858.md) and of the selective reallocation in
[CLAIM-1857](../claims.d/CLAIM-1857.md).

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. That the optimum depends on the relevance
variable is built into the objective rather than found, so the account
is no independent evidence for [CLAIM-1858](../claims.d/CLAIM-1858.md). The results are for
discrete variables with a known joint distribution; estimating the
bottleneck from samples is a separate problem.
