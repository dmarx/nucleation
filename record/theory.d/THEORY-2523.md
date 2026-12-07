---
number: 2523
status: Proposed
formerly:
- THEORY-tmp3uwdg
promote_when: >-
  A reading of the work confirms that Nawrot and colleagues state a
  learned boundary predictor that pools variable-length segments makes
  an hourglass transformer faster and better at character-level language
  modelling than fixed-length pooling. Whether the account is right is
  not asserted.
title: 'Learning where to segment a sequence makes a hierarchical transformer faster and better than pooling fixed-length segments'
statement: >-
  Nawrot and colleagues propose dynamic token pooling: a boundary
  predictor, trained with a hierarchical (hourglass) transformer end to
  end or supervised by a subword tokenizer's boundaries or by spikes in
  the model's conditional entropy, splits a character-level sequence
  into variable-length segments that are pooled for the middle layers,
  and they find it both faster and better at language modelling than
  pooling fixed-length segments
version: 1
tags:
- representation-learning
- anthology-candidate
date: '2026-12-05'
source:
- LIT-3604
corroborates:
- CLAIM-1858
summary: >-
  Nawrot, Chorowski, Łańcucki and Ponti, Efficient Transformers with
  Dynamic Token Pooling (2023). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3604 CLAIM-1639 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2523: Learning where to segment a sequence makes a hierarchical transformer faster and better than pooling fixed-length segments

Nawrot, Chorowski, Łańcucki and Ponti (2023), Proceedings of the 61st Annual Meeting of the ACL, 6403-6417 ([LIT-3604](../literature.d/LIT-3604.md)).

## The account, as expected

Nawrot and colleagues propose dynamic token pooling: a boundary predictor,
trained with a hierarchical (hourglass) transformer end to end or
supervised by a subword tokenizer's boundaries or by spikes in the model's
conditional entropy, splits a character-level sequence into
variable-length segments that are pooled for the middle layers, and they
find it both faster and better at language modelling than pooling
fixed-length segments.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1858](../claims.d/CLAIM-1858.md): a uniform allocation of resolution
over the sequence (fixed-length pooling) is beaten, at like compute, by one
that follows the content. Segmentation becomes part of what is learned
rather than a preprocessing step fixed in advance, which is the
developmental strand the exchange carries to tokenizers ([CLAIM-1639](../claims.d/CLAIM-1639.md)). No
new claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The experiments are character-level language modelling at modest scale.
The boundaries are learned to the pooling model's language-modelling
objective, or to a tokenizer's or an entropy signal, not to downstream
tasks, so it does not show segmentation adapting to an activity beyond
prediction.
