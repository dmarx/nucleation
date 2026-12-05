---
status: Proposed
promote_when: >-
  A reading of the work confirms that Wegmann, Nguyen and Jurgens state
  that the best tokenizer settings differ between tasks that must be
  robust to language variation and tasks that must be sensitive to it,
  the pre-tokenizer being the setting of largest effect. Whether the
  account is right is not asserted.
title: 'The best tokenizer differs between tasks that must be robust to language variation and tasks that must be sensitive to it'
statement: >-
  Wegmann, Nguyen and Jurgens find, training BERT-style models that
  differ only in tokenizer settings (pre-tokenizer, vocabulary size and
  fitting corpus), that the tokenizer that best serves tasks requiring
  robustness to language variation, such as natural language inference,
  differs from the one that best serves tasks requiring sensitivity to
  it, such as authorship verification, and that the pre-tokenizer has
  the largest effect of the settings varied.
version: 1
tags:
- representation-learning
- linguistics
date: '2026-12-05'
source:
- LIT-tmpvfipq
corroborates:
- CLAIM-455
- CLAIM-tmp3jbi6
summary: >-
  Wegmann, Nguyen and Jurgens, Tokenization is sensitive to language
  variation (2025). The account the record expects to draw from the
  work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred.").
  It is stated from the assistant's prior knowledge of the work. The
  work is unread, so the statement is unverified until read, and the
  record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmpvfipq — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmpwgj6l: The best tokenizer differs between tasks that must be robust to language variation and tasks that must be sensitive to it

Wegmann, Nguyen and Jurgens (2025), Findings of the Association for Computational Linguistics: ACL 2025, 10958-10983.

## The account, as expected

Wegmann, Nguyen and Jurgens find, training BERT-style models that differ
only in tokenizer settings (pre-tokenizer, vocabulary size and fitting
corpus), that the tokenizer that best serves tasks requiring robustness
to language variation, such as natural language inference, differs from
the one that best serves tasks requiring sensitivity to it, such as
authorship verification, and that the pre-tokenizer has the largest
effect of the settings varied.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

It corroborates [CLAIM-455](../claims.d/CLAIM-455.md) for tokenizers: a segmentation that merges
spelling variants serves a task for which variation is nuisance and
hides what a task for which it is signal needs, so which tokenizer is
more legible depends on the task. It corroborates [CLAIM-tmp3jbi6](../claims.d/CLAIM-tmp3jbi6.md), and
through it the tokenizer half of [CLAIM-tmpgbsxq](../claims.d/CLAIM-tmpgbsxq.md): on one model family the
best tokenizer moves with the workload, an empirical counterpart of the
constructed reversal in [CASE-tmpwnh9a](../cases.d/CASE-tmpwnh9a.md). It bears on [CLAIM-tmpi1ldk](../claims.d/CLAIM-tmpi1ldk.md), that
where a representation's boundaries belong depends on the operations
that must cross them.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The models are small BERT-style encoders and
the settings varied are few; the account shows a task-dependence in that
space, not its size at scale or for generative models.
