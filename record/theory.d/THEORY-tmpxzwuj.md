---
status: Proposed
promote_when: >-
  A reading of the work confirms that Hiraoka et al. state that a
  tokenizer trained jointly with, and by the loss of, its downstream
  model improves classification and translation over one fixed
  beforehand from corpus statistics. Whether the account is right is not
  asserted.
title: 'Training a tokenizer by the loss of its downstream model improves on a tokenizer fixed in advance from corpus statistics'
statement: >-
  Hiraoka, Takase, Uchiumi, Keyaki and Okazaki propose training a
  probabilistic subword tokenizer jointly with the downstream model that
  reads its output, by weighting the model's loss over several candidate
  segmentations of each input by the tokenizer's probabilities so that
  the tokenizer too is updated by the downstream loss, and find that the
  jointly trained tokenizer improves text classification and machine
  translation over a tokenizer trained beforehand on corpus statistics
  alone
version: 1
tags:
- representation-learning
- linguistics
date: '2026-12-05'
source:
- LIT-tmpi39ve
corroborates:
- CLAIM-tmpgbsxq
summary: >-
  Hiraoka, Takase, Uchiumi, Keyaki and Okazaki, joint optimization of
  tokenization and downstream model (2021). The account the record
  expects to draw from the work, attributed at the owner's direction of
  2026-12-04 ("file anticipated readings from here forward. register the
  LITs deferred."). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until
  read, and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmpi39ve — Deferred; the unread source of the expected account -->

# THEORY-tmpxzwuj: Training a tokenizer by the loss of its downstream model improves on a tokenizer fixed in advance from corpus statistics

Hiraoka, Takase, Uchiumi, Keyaki and Okazaki (2021), Findings of the Association for Computational Linguistics: ACL-IJCNLP 2021.

## The account, as expected

Hiraoka, Takase, Uchiumi, Keyaki and Okazaki propose training a
probabilistic subword tokenizer jointly with the downstream model that
reads its output, by weighting the model's loss over several candidate
segmentations of each input by the tokenizer's probabilities so that the
tokenizer too is updated by the downstream loss, and find that the
jointly trained tokenizer improves text classification and machine
translation over a tokenizer trained beforehand on corpus statistics
alone.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-tmpgbsxq](../claims.d/CLAIM-tmpgbsxq.md): if a tokenizer tuned to the downstream
model's loss does better than one tuned to the corpus, the tokenizer fit for
a model is not fixed apart from the activity and the consumer it serves. It
is evidence of the same kind as [CLAIM-tmpprsug](../claims.d/CLAIM-tmpprsug.md), that the segmentation a
corpus statistic prefers is not the one the downstream task prefers, though
its baseline is a likelihood-trained tokenizer rather than a
minimum-token one, so it is named there in prose only. It is a working
instance of the developmental tokenization that [LEAD-tmpx11vu](../leads.d/LEAD-tmpx11vu.md) asks the
priority papers to tell apart (vocabulary revision in training).

## What it does not show

That the work states this, until it is read. As expected, the gains are
modest and measured on a few classification and translation sets, and the
vocabulary is held fixed while only the segmentation probabilities are
learned, so it bears on where boundaries fall rather than on which
primitives exist. Whether the work compares the tokenizations learned for
different tasks with one another, which would bear directly on whether
each task wants its own, is not known to the assistant.
