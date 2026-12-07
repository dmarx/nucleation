---
number: 2514
status: Proposed
formerly:
- THEORY-tmp3jnis
promote_when: >-
  A reading of the work confirms that Feher, Vulić and Minixhofer state
  that retrofitting a pretrained model with batch-wise merged tokens
  whose embeddings a hypernetwork generates shortens sequences across
  languages at a small cost in performance. Whether the account is right
  is not asserted.
title: 'A pretrained language model can be retrofitted with dynamic, input-dependent tokenization, shortening its sequences at little cost in performance'
statement: >-
  Feher, Vulić and Minixhofer propose retrofitting pretrained language
  models with dynamic tokenization, in which frequent subword sequences
  of each batch of input are merged into tokens in the manner of
  byte-pair encoding and the embeddings of the merged tokens are
  generated on the fly by a pretrained embedding-prediction
  hypernetwork, and find that this substantially shortens sequences
  across many languages at a small cost in task performance
version: 1
tags:
- representation-learning
- linguistics
date: '2026-12-05'
source:
- LIT-3613
summary: >-
  Feher, Vulić and Minixhofer, retrofitting large language models with
  dynamic tokenization (2024). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3613 — Deferred; the unread source of the expected account -->

# THEORY-2514: A pretrained language model can be retrofitted with dynamic, input-dependent tokenization, shortening its sequences at little cost in performance

Feher, Vulić and Minixhofer (2024), arXiv 2411.18553; Proceedings of ACL 2025.

## The account, as expected

Feher, Vulić and Minixhofer propose retrofitting pretrained language
models with dynamic tokenization, in which frequent subword sequences of
each batch of input are merged into tokens in the manner of byte-pair
encoding and the embeddings of the merged tokens are generated on the
fly by a pretrained embedding-prediction hypernetwork, and find that
this substantially shortens sequences across many languages at a small
cost in task performance.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is the input-dependent segmentation that [LEAD-404](../leads.d/LEAD-404.md) asks the
priority papers to tell apart from vocabulary revision in training and
restructuring after capability gains. It illustrates [CLAIM-1843](../claims.d/CLAIM-1843.md)'s
separation of allocating a primitive from integrating it: a merged token
is usable by the model only because a hypernetwork supplies its
embedding, the work of giving it operational significance. It is
material for [CLAIM-1847](../claims.d/CLAIM-1847.md), a tokenization that need not be fixed apart
from the input it serves. The assistant relates none of these by field:
the bearing is by illustration, not plainly evidence.

## What it does not show

That the work states this, until it is read. As expected, its
measure is sequence length against task performance; it does not show
that the dynamic tokenization serves the task better than the original
one, only that it costs little, and it depends on a hypernetwork trained
for the purpose.
