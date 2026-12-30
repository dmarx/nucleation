---
number: 2470
status: Proposed
formerly:
- THEORY-tmpzsjej
promote_when: >-
  A reading of the work confirms that Blum and Hardt propose the Ladder
  with its guarantee against adaptive submitters and show the boosting
  attack on naive leaderboards. Whether the account is right is not
  asserted.
title: 'A leaderboard that reports a new score only for a significant improvement keeps its error small under adaptive submissions'
short_label: "Robust leaderboard rule"
statement: >-
  Blum and Hardt define a leaderboard's error as the gap between the
  reported best score and the true performance of the best submission so
  far, and propose the Ladder, which releases a new score only when a
  submission beats the previous best by more than a threshold and reports
  it rounded, keeping that error growing only logarithmically in the
  number of submissions even against adaptive submitters; they show by a
  boosting attack that a naive leaderboard can be gamed by combining
  random submissions selected on their public scores
version: 1
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-04'
source:
- LIT-3474
summary: >-
  Blum and Hardt, the Ladder (2015). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read, and
  the record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1711, CLAIM-1736 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2470: A leaderboard that reports a new score only for a significant improvement keeps its error small under adaptive submissions

Blum and Hardt, the Ladder (2015).

## The account, as expected

Blum and Hardt define a leaderboard's error as the gap between the reported best score and the true performance of the best submission so far, and propose the Ladder, which releases a new score only when a submission beats the previous best by more than a threshold and reports it rounded, keeping that error growing only logarithmically in the number of submissions even against adaptive submitters; they show by a boosting attack that a naive leaderboard can be gamed by combining random submissions selected on their public scores.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is the leaderboard form of the reusable holdout, and the more direct bridge to benchmarks that A names. [CLAIM-1736](../claims.d/CLAIM-1736.md) and [CLAIM-1711](../claims.d/CLAIM-1711.md) draw on it; [LEAD-361](../leads.d/LEAD-361.md) would compare communities whose evaluation access differed.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. A guarantee about a mechanism says nothing about leaderboards that did not use it.
