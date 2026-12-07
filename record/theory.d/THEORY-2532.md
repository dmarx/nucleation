---
number: 2532
status: Proposed
formerly:
- THEORY-tmpv7pv4
promote_when: >-
  A reading of the work confirms that Chaudhuri and Marron state
  significant features of a curve are assessed over the whole family of
  kernel smooths, by location and bandwidth, rather than at one selected
  bandwidth. Whether the account is right is not asserted.
title: 'The features of a curve can be judged across all smoothing scales at once instead of at one chosen bandwidth'
statement: >-
  Chaudhuri and Marron propose SiZer, which replaces the choice of a
  single smoothing bandwidth by a family of kernel smooths over a range
  of bandwidths and marks, at each location and scale, whether the
  smooth's derivative is significantly positive, significantly negative
  or neither, so that a bump or dip counts as a real feature of the
  curve when it is significant at some scale
version: 1
tags:
- mathematical-statistics
date: '2026-12-05'
source:
- LIT-3584
corroborates:
- CLAIM-1856
summary: >-
  Chaudhuri and Marron, SiZer (1999). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3584 CLAIM-178 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2532: The features of a curve can be judged across all smoothing scales at once instead of at one chosen bandwidth

Chaudhuri and Marron (1999), Journal of the American Statistical Association 94(447), 807-823 ([LIT-3584](../literature.d/LIT-3584.md)).

## The account, as expected

Chaudhuri and Marron propose SiZer, which replaces the choice of a single
smoothing bandwidth by a family of kernel smooths over a range of
bandwidths and marks, at each location and scale, whether the smooth's
derivative is significantly positive, significantly negative or neither,
so that a bump or dip counts as a real feature of the curve when it is
significant at some scale.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1856](../claims.d/CLAIM-1856.md): which smoothing is right depends on
which structure one asks about, so no single bandwidth serves every
question; [CLAIM-1854](../claims.d/CLAIM-1854.md) states the same for estimands of different order,
by derivation. Its architectural reading, keeping several resolutions over
one maintained substrate and choosing among them by activity, is the A8 §4
passage in [CLAIM-178](../claims.d/CLAIM-178.md)'s note of 2026-12-05. No new claim of this filing rests
on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

SiZer's inference is about the smooth at each scale (the curve as seen
at that resolution), not about the underlying curve, so it sidesteps the
choice of a bandwidth rather than showing that none is best. Its handling
of simultaneous inference across locations and scales was approximate, and
later work refined it.
