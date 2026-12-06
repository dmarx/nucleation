---
status: Proposed
promote_when: >-
  A reading of the work confirms that Minixhofer, Ponti and Vulić state
  a hypernetwork trained over many tokenizers predicts embeddings that
  let a pretrained model run with a new tokenizer near its original
  performance, the remaining gap closed by brief continued training.
  Whether the account is right is not asserted.
title: 'A hypernetwork can give a pretrained language model working embeddings for a tokenizer it was not trained with'
statement: >-
  Minixhofer, Ponti and Vulić propose zero-shot tokenizer transfer: a
  hypernetwork, trained over a distribution of tokenizers, predicts the
  embeddings a pretrained language model needs for any given tokenizer,
  so that the model can be detached from its original tokenizer and used
  with another at performance near the original, with the remaining gap
  closed by brief continued training
version: 1
tags:
- representation-learning
- anthology-candidate
date: '2026-12-05'
source:
- LIT-tmp7tf7w
corroborates:
- CLAIM-tmpky5oa
summary: >-
  Minixhofer, Ponti and Vulić, Zero-Shot Tokenizer Transfer (2024). The
  account the record expects to draw from the work, attributed at the
  owner's direction of 2026-12-04 ("file anticipated readings from here
  forward. register the LITs deferred."). It is stated from the
  assistant's prior knowledge of the work. The work is unread, so the
  statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is
  a reason to read the work sooner (the owner, 2026-12-02). The wording
  is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: LIT-tmp7tf7w CLAIM-1639 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmpoath9: A hypernetwork can give a pretrained language model working embeddings for a tokenizer it was not trained with

Minixhofer, Ponti and Vulić (2024), arXiv 2405.07883 ([LIT-tmp7tf7w](../literature.d/LIT-tmp7tf7w.md)).

## The account, as expected

Minixhofer, Ponti and Vulić propose zero-shot tokenizer transfer: a
hypernetwork, trained over a distribution of tokenizers, predicts the
embeddings a pretrained language model needs for any given tokenizer, so
that the model can be detached from its original tokenizer and used with
another at performance near the original, with the remaining gap closed by
brief continued training.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-tmpky5oa](../claims.d/CLAIM-tmpky5oa.md): giving a model new tokens is not
enough; their operational significance for the model must be supplied,
here by a learned predictor of embeddings, and the residual gap closed by
training is the part of that work the predictor does not do. It bears on
[CLAIM-1639](../claims.d/CLAIM-1639.md): it lowers the cost of amending a model's tokenizer, so a fixed
tokenizer's developmental inadequacy becomes a cost that tooling can
reduce, the kind of apparatus [CLAIM-tmpvx5yr](../claims.d/CLAIM-tmpvx5yr.md) places generality in. No new
claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

It replaces only the embeddings; the layers above remain as trained on
the original tokenization, and whether they still compensate for it is
[QUESTION-tmpn6qor](../questions.d/QUESTION-tmpn6qor.md)'s question, not this account's. How near the original
it comes varies with the target tokenizer and language.
