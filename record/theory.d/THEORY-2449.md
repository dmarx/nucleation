---
number: 2449
status: Proposed
formerly:
- THEORY-tmpjsac3
promote_when: >-
  A reading of the work confirms that Roelofs and colleagues find little
  evidence of substantial adaptive overfitting across Kaggle competitions,
  with departures concentrated in a minority. Whether the account is right
  is not asserted.
title: 'Across more than a hundred Kaggle competitions, public and private leaderboard scores agree within sampling noise in most, so substantial adaptive overfitting is uncommon'
short_label: "Kaggle rarely overfits"
statement: >-
  Roelofs, Shankar, Recht, Fridovich-Keil, Hardt, Miller and Schmidt
  compare the repeatedly consulted public leaderboards of more than a
  hundred Kaggle competitions with their final private test sets and find,
  in most competitions, differences between public and private scores
  consistent with sampling noise, so little evidence of substantial
  overfitting despite heavy adaptive reuse; departures are concentrated in
  a minority of competitions, often with small or not identically
  distributed test sets
version: 1
tags:
- learning-theory
- mathematical-statistics
date: '2026-12-04'
source:
- LIT-3494
summary: >-
  Roelofs and colleagues, a meta-analysis of overfitting in machine
  learning (2019). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is stated
  from the assistant's prior knowledge of the work. The work is unread, so
  the statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is a
  reason to read the work sooner (the owner, 2026-12-02). The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations THEORY-2619 — Proposed, Rejected or new; entries the readings run of 2026-12-08 cites -->
<!-- pattern-ok-file: retired-citations CLAIM-1749 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2449: Across more than a hundred Kaggle competitions, public and private leaderboard scores agree within sampling noise in most, so substantial adaptive overfitting is uncommon

Roelofs and colleagues, a meta-analysis of overfitting in machine learning (2019).

## The account, as expected

Roelofs, Shankar, Recht, Fridovich-Keil, Hardt, Miller and Schmidt compare the repeatedly consulted public leaderboards of more than a hundred Kaggle competitions with their final private test sets and find, in most competitions, differences between public and private scores consistent with sampling noise, so little evidence of substantial overfitting despite heavy adaptive reuse; departures are concentrated in a minority of competitions, often with small or not identically distributed test sets.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

With [THEORY-2420](THEORY-2420.md), it is the counterevidence [CLAIM-1749](../claims.d/CLAIM-1749.md) keeps: a theory of depreciation must explain the resilience of reused evaluations as well as their decay.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. Kaggle competitions are short and their access regimes particular; the finding need not hold for benchmarks reused by a field for years.

## Note of 2026-12-08: Roelofs et al. (2019), read

Confirmed in substance, overstated in one clause. Read in [NOTE-2482](../notes.d/NOTE-2482.md),
the work finds "little evidence of substantial overfitting" across 120
competitions, with the large departures in a minority that have small or
non-i.i.d. test splits: the promote_when is met. But the title's "agree
within sampling noise in most" is not what it finds. At the finest level,
under an idealized random-split null, the p-values are near uniform "only
... for Competition 5275 and the first submissions in Competitions 7634 &
7115", and "most other curves show a substantially larger number of small
p-values ... than expected under the null model" (p. 6); the authors call
the effects small (about one point among top submissions), not absent. A
one-point gap in competition 3788 is about four null standard deviations
([CASE-475](../cases.d/CASE-475.md)). [THEORY-2619](THEORY-2619.md) states the account as read. Because the
promote_when asks less than the title asserts, promoting this entry would
put the overstated clause in force; the reading recommends that the owner
supersede it by [THEORY-2619](THEORY-2619.md) rather than promote it, and move
[CLAIM-1749](../claims.d/CLAIM-1749.md)'s ground accordingly. Both are the owner's calls.
