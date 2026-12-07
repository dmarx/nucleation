---
number: 2528
status: Proposed
formerly:
- THEORY-tmpnxzw2
promote_when: >-
  A reading of the work confirms that Pagnoni and colleagues state
  entropy-sized byte patches let a tokenizer-free model match tokenized
  models at matched compute and scale better at fixed inference cost.
  Whether the account is right is not asserted.
title: 'Byte patches sized by next-byte entropy match tokenized language models at scale and scale better at fixed inference cost'
statement: >-
  Pagnoni and colleagues propose the Byte Latent Transformer, which
  groups bytes into variable-length patches, starting a new patch where
  a small byte-level model finds the next byte hard to predict, so that
  more computation goes where the data are less predictable, and find in
  compute-controlled scaling studies that it matches tokenizer-based
  models while letting patch size and model size grow together for
  better scaling at fixed inference cost, with gains in robustness to
  noisy input and on character-level tasks
version: 1
tags:
- representation-learning
- anthology-candidate
date: '2026-12-05'
source:
- LIT-3605
corroborates:
- CLAIM-1858
summary: >-
  Pagnoni and colleagues, Byte Latent Transformer (2024). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-04 ("file anticipated readings from here forward.
  register the LITs deferred."). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a
  claim resting on it carries its Proposed standing, and is a reason to
  read the work sooner (the owner, 2026-12-02). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: LIT-3605 CLAIM-1611 CLAIM-1639 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2528: Byte patches sized by next-byte entropy match tokenized language models at scale and scale better at fixed inference cost

Pagnoni, Pasunuru, Rodriguez, Nguyen, Muller, Li, Zhou, Yu, Weston, Zettlemoyer, Ghosh, Lewis, Holtzman and Iyer (2024), arXiv preprint ([LIT-3605](../literature.d/LIT-3605.md)).

## The account, as expected

Pagnoni and colleagues propose the Byte Latent Transformer, which groups
bytes into variable-length patches, starting a new patch where a small
byte-level model finds the next byte hard to predict, so that more
computation goes where the data are less predictable, and find in
compute-controlled scaling studies that it matches tokenizer-based models
while letting patch size and model size grow together for better scaling
at fixed inference cost, with gains in robustness to noisy input and on
character-level tasks.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1858](../claims.d/CLAIM-1858.md): granularity allocated by local
predictive difficulty, in place of a fixed vocabulary, does at least as
well at matched compute, and the right patch size moves with the compute
budget. The entropy is the weight of the allocation [CLAIM-1859](../claims.d/CLAIM-1859.md) derives.
The exchange carries it to [CLAIM-1611](../claims.d/CLAIM-1611.md) and [CLAIM-1639](../claims.d/CLAIM-1639.md). No new claim of this
filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

Patches are cut by a threshold on a separately trained small model's
entropy, not learned to the downstream objective. The parity and the better
scaling hold at the scales trained; beyond them they are a projection.
