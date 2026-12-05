---
status: Proposed
promote_when: >-
  A reading of the work confirms that Yu states that a curriculum
  alternating entropy-guided vocabulary expansion with model
  optimization improves pretraining efficiency in small GPT models, with
  longer tokens on predictable content and shorter ones on content hard
  to predict. Whether the account is right is not asserted.
title: 'Alternating vocabulary expansion with model training makes language-model pretraining more efficient and puts long tokens on predictable text'
statement: >-
  Yu proposes a vocabulary curriculum for language-model pretraining,
  which alternates entropy-guided expansion of the vocabulary with
  training of the model, and finds in small GPT models that it improves
  pretraining efficiency, with gains scaling log-linearly in vocabulary
  size, and that it comes to cover predictable text with longer tokens
  while keeping shorter tokens for text that is hard to predict.
version: 1
tags:
- representation-learning
date: '2026-12-05'
source:
- LIT-tmptwho5
corroborates:
- CLAIM-tmp6qdxw
summary: >-
  Yu, Scaling LLM pre-training with vocabulary curriculum (2025). The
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
<!-- inactive-ok-file: LIT-tmptwho5 CLAIM-1639 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmptdx8n: Alternating vocabulary expansion with model training makes language-model pretraining more efficient and puts long tokens on predictable text

Fangyuan Yu (2025), arXiv preprint.

## The account, as expected

Yu proposes a vocabulary curriculum for language-model pretraining,
which alternates entropy-guided expansion of the vocabulary with
training of the model, and finds in small GPT models that it improves
pretraining efficiency, with gains scaling log-linearly in vocabulary
size, and that it comes to cover predictable text with longer tokens
while keeping shorter tokens for text that is hard to predict.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

It is the study the exchange (A3) names of a vocabulary developed during
training rather than fixed before it, the developmental case of
[CLAIM-1639](../claims.d/CLAIM-1639.md) and [CLAIM-tmpvx5yr](../claims.d/CLAIM-tmpvx5yr.md). It corroborates [CLAIM-tmp6qdxw](../claims.d/CLAIM-tmp6qdxw.md):
reorganizing the vocabulary in step with training buys efficiency that a
fixed vocabulary would pay for in computation. Its allocation pattern
bears on [CLAIM-tmpz2mwg](../claims.d/CLAIM-tmpz2mwg.md) and [CLAIM-tmpryshn](../claims.d/CLAIM-tmpryshn.md): resolution goes unevenly,
coarse where text is predictable and fine where it is not; it is only
partial support for [CLAIM-tmpryshn](../claims.d/CLAIM-tmpryshn.md), since a curriculum that only adds
tokens shows no coarsening by removal. It is among the works
[LEAD-tmpx11vu](../leads.d/LEAD-tmpx11vu.md) would read first.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The assistant knows the work from its abstract
rather than its details, so the size of the gain and the expansion rule
are the reading's to settle. The experiments are on small models;
whether the gain holds at scale, and against a well-tuned fixed
vocabulary of the final size, the account does not show.
