---
status: Proposed
promote_when: >-
  A reading of the work confirms that Sachidananda, Kessler and Lai
  state augmenting a pretrained tokenizer with domain subword sequences,
  chosen by their frequency divergence from the base corpus and
  initialized from their constituents, recovers most of the gain of
  domain-adaptive pretraining far more cheaply. Whether the account is
  right is not asserted.
title: 'Adding domain-specific subword sequences to a pretrained tokenizer recovers most of the gain of domain-adaptive pretraining at a fraction of its cost'
statement: >-
  Sachidananda, Kessler and Lai find that adapting a pretrained language
  model's tokenizer to a domain, by adding the subword sequences whose
  conditional frequencies differ most between the domain and base
  corpora and initializing their embeddings from those of their
  constituent subwords, recovers most of the downstream gain of further
  domain-adaptive pretraining at a small fraction of its computation
version: 1
tags:
- representation-learning
- anthology-candidate
date: '2026-12-05'
source:
- LIT-tmp59aj0
summary: >-
  Sachidananda, Kessler and Lai, Efficient Domain Adaptation via
  Adaptive Tokenization (2021). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmp59aj0 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmp3vpet: Adding domain-specific subword sequences to a pretrained tokenizer recovers most of the gain of domain-adaptive pretraining at a fraction of its cost

Sachidananda, Kessler and Lai (2021), SustaiNLP 2021, 155-165; arXiv 2109.07460 ([LIT-tmp59aj0](../literature.d/LIT-tmp59aj0.md)).

## The account, as expected

Sachidananda, Kessler and Lai find that adapting a pretrained language
model's tokenizer to a domain, by adding the subword sequences whose
conditional frequencies differ most between the domain and base corpora
and initializing their embeddings from those of their constituent
subwords, recovers most of the downstream gain of further domain-adaptive
pretraining at a small fraction of its computation.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is the account behind [CASE-tmp1meve](../cases.d/CASE-tmp1meve.md), which the filing reports from
this work. [CLAIM-tmp6qdxw](../claims.d/CLAIM-tmp6qdxw.md) and [CLAIM-tmp0znl1](../claims.d/CLAIM-tmp0znl1.md) rest on that case in their
`grounds`, so they rest on what this account holds; the lead may add this
THEORY to their `grounds`, or to the case's `reported_in`. It is the
paradigm of the substitution [CLAIM-tmp6qdxw](../claims.d/CLAIM-tmp6qdxw.md) states: a change of primitives
standing in for most of a round of parametric adaptation.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The comparison is with domain-adaptive pretraining of one model family
(RoBERTa) on a few domains and their classification tasks; "most of the
gain" is relative to that baseline and those tasks. It does not show that
tokenizer adaptation substitutes for pretraining where the domain gap is
not lexical.
