---
number: 2437
status: Proposed
formerly:
- THEORY-tmpcihpv
promote_when: >-
  A reading of the work confirms that Jiang and colleagues propose
  replaying training levels by a learning-potential score from temporal-
  difference errors, with a staleness term, and find gains in sample
  efficiency and generalization on Procgen. Whether the account is right
  is not asserted.
title: 'Replaying training levels in proportion to their estimated learning potential improves sample efficiency and generalization'
short_label: "Replay learnable levels"
statement: >-
  Jiang and colleagues propose that an agent trained on procedurally
  generated levels learn faster and generalize better if levels are
  replayed with probability rising with their learning potential, scored
  from the magnitude of recent temporal-difference errors or advantage
  estimates on them, mixed with a staleness term, and find gains on the
  Procgen benchmark
version: 1
tags:
- learning-theory
- learning-and-conditioning
date: '2026-12-04'
source:
- LIT-3459
summary: >-
  Jiang, Grefenstette and Rocktäschel, prioritized level replay (2021).
  The account the record expects to draw from the work, attributed at the
  owner's direction of 2026-12-04 ("file anticipated readings from here
  forward. register the LITs deferred. full readings takes too long with
  me copypasting like this."). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a claim
  resting on it carries its Proposed standing, and is a reason to read the
  work sooner (the owner, 2026-12-02). The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1751 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2437: Replaying training levels in proportion to their estimated learning potential improves sample efficiency and generalization

Jiang, Grefenstette and Rocktäschel, prioritized level replay (2021).

## The account, as expected

Jiang and colleagues propose that an agent trained on procedurally generated levels learn faster and generalize better if levels are replayed with probability rising with their learning potential, scored from the magnitude of recent temporal-difference errors or advantage estimates on them, mixed with a staleness term, and find gains on the Procgen benchmark.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is an adaptive curriculum in [CLAIM-1751](../claims.d/CLAIM-1751.md)'s ladder. It selects by the agent's present learning signal on each level, and it has no model of what training on a level makes learnable later. Like teacher–student curriculum learning and ALP-GMM, it is the valuation [CLAIM-756](../claims.d/CLAIM-756.md) argues against.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. Its score is a present-progress proxy. A level whose value lies in what it later enables, with little present error, scores low.
