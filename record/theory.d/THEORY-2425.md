---
number: 2425
status: Proposed
formerly:
- THEORY-tmp4jqgp
promote_when: >-
  A reading of the work confirms that Zelikman and colleagues train a
  model to generate rationales at each token, rewarded by the improvement
  they bring to predicting the following text. Whether the account is
  right is not asserted.
title: 'A language model can learn to generate rationales at every token, rewarded by how much they improve its prediction of the following text'
statement: >-
  Zelikman and colleagues propose that a language model can be trained to
  generate a short internal rationale after each token of ordinary text,
  mixing its predictions with and without the rationale, and reinforcing
  rationales by how much they raise the likelihood of the next several
  true tokens, so that it learns to think before speaking without task-
  specific reasoning data, with gains on reasoning benchmarks
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-04'
source:
- LIT-3483
summary: >-
  Zelikman et al., Quiet-STaR (2024). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read, and
  the record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-756 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2425: A language model can learn to generate rationales at every token, rewarded by how much they improve its prediction of the following text

Zelikman et al., Quiet-STaR (2024).

## The account, as expected

Zelikman and colleagues propose that a language model can be trained to generate a short internal rationale after each token of ordinary text, mixing its predictions with and without the rationale, and reinforcing rationales by how much they raise the likelihood of the next several true tokens, so that it learns to think before speaking without task-specific reasoning data, with gains on reasoning benchmarks.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It trains intermediate computation by its downstream usefulness, which is
the reasoning half of the contextual achievements in the synthesis "The governance of becoming". Its reward is
the improvement on the text that follows, within one stretch of text. It
is not a model of what the rationale makes learnable across problems,
which is what [CLAIM-1580](../claims.d/CLAIM-1580.md)'s intelligence asks of it and what the
reasoning-model lead in the pull request filing the turns on developmental active learning would test.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. A rationale's value is measured on the
next few tokens, so it is a one-step valuation in the sense of [CLAIM-756](../claims.d/CLAIM-756.md).
