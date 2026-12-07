---
number: 2531
status: Proposed
formerly:
- THEORY-tmpv08b2
promote_when: >-
  A reading of the work confirms that Schmidt and colleagues state
  minimizing token count, as PathPiece does, does not reliably improve
  downstream performance, while pre-tokenization and vocabulary
  construction matter. Whether the account is right is not asserted.
title: 'Minimizing the number of tokens does not by itself make a better tokenizer for language models'
statement: >-
  Schmidt and colleagues test the view that a tokenizer is better the
  fewer tokens it produces: they introduce PathPiece, which segments
  text into the fewest tokens a given vocabulary allows, train language
  models across tokenizers varying in pre-tokenization, vocabulary
  construction and segmentation, and find that fewer tokens does not
  reliably give better downstream performance, while pre-tokenization
  and how the vocabulary is built matter
version: 1
tags:
- representation-learning
- information-theory
- anthology-candidate
date: '2026-12-05'
source:
- LIT-3607
summary: >-
  Schmidt, Reddy, Zhang, Alameddine, Uzan, Pinter and Tanner,
  Tokenization Is More Than Compression (2024). The account the record
  expects to draw from the work, attributed at the owner's direction of
  2026-12-04 ("file anticipated readings from here forward. register the
  LITs deferred."). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until
  read, and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3607 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2531: Minimizing the number of tokens does not by itself make a better tokenizer for language models

Schmidt, Reddy, Zhang, Alameddine, Uzan, Pinter and Tanner (2024), Proceedings of EMNLP 2024, 678-702 ([LIT-3607](../literature.d/LIT-3607.md)).

## The account, as expected

Schmidt and colleagues test the view that a tokenizer is better the fewer
tokens it produces: they introduce PathPiece, which segments text into the
fewest tokens a given vocabulary allows, train language models across
tokenizers varying in pre-tokenization, vocabulary construction and
segmentation, and find that fewer tokens does not reliably give better
downstream performance, while pre-tokenization and how the vocabulary is
built matter.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-1848](../claims.d/CLAIM-1848.md) rests on it: that claim names this work in its `grounds`
for compression not predicting downstream performance; the lead adds this
THEORY to its `grounds`. Through that claim it bears on [CLAIM-455](../claims.d/CLAIM-455.md), that
legibility is ordered only per task: token count is one objective and not
the measure of adequacy.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

Compression is measured as token count over a corpus, models are of
modest size, and downstream performance is one benchmark suite. It does not
show compression irrelevant, only that it is not sufficient.
