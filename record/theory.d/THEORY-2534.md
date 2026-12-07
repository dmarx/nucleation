---
number: 2534
status: Proposed
formerly:
- THEORY-tmpvxkud
promote_when: >-
  A reading of the work confirms that Gu and colleagues state
  from-scratch in-domain pretraining with an in-domain vocabulary beats
  continued pretraining of a general model for biomedicine, part of the
  gain coming from the vocabulary. Whether the account is right is not
  asserted.
title: 'For biomedicine, pretraining from scratch on in-domain text with an in-domain vocabulary beats adapting a general-domain model'
statement: >-
  Gu and colleagues argue that for a domain with abundant unlabelled
  text, such as biomedicine, pretraining a language model from scratch
  on in-domain text with a vocabulary built from it outperforms
  continuing to pretrain a general-domain model, introduce the BLURB
  benchmark on which their PubMedBERT leads, and attribute part of the
  gain to the in-domain vocabulary, under which biomedical terms are
  split into fewer pieces
version: 1
tags:
- representation-learning
- anthology-candidate
date: '2026-12-05'
source:
- LIT-3588
corroborates:
- CLAIM-1841
summary: >-
  Gu, Tinn, Cheng, Lucas, Usuyama, Liu, Naumann, Gao and Poon,
  Domain-Specific Language Model Pretraining for Biomedical NLP (2020).
  The account the record expects to draw from the work, attributed at
  the owner's direction of 2026-12-04 ("file anticipated readings from
  here forward. register the LITs deferred."). It is stated from the
  assistant's prior knowledge of the work. The work is unread, so the
  statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is
  a reason to read the work sooner (the owner, 2026-12-02). The wording
  is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: LIT-3588 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2534: For biomedicine, pretraining from scratch on in-domain text with an in-domain vocabulary beats adapting a general-domain model

Gu, Tinn, Cheng, Lucas, Usuyama, Liu, Naumann, Gao and Poon (2020), arXiv 2007.15779; ACM Transactions on Computing for Healthcare 3(1) ([LIT-3588](../literature.d/LIT-3588.md)).

## The account, as expected

Gu and colleagues argue that for a domain with abundant unlabelled text,
such as biomedicine, pretraining a language model from scratch on
in-domain text with a vocabulary built from it outperforms continuing to
pretrain a general-domain model, introduce the BLURB benchmark on which
their PubMedBERT leads, and attribute part of the gain to the in-domain
vocabulary, under which biomedical terms are split into fewer pieces.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1841](../claims.d/CLAIM-1841.md): a large general-purpose vocabulary
spends its capacity poorly for a specialized domain, and a vocabulary of
like size allocated to the domain does better. It is one of the tokenizer
results the exchange (A4) offers for the thesis, [CLAIM-1846](../claims.d/CLAIM-1846.md). No new
claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

It confounds the vocabulary with from-scratch pretraining; the
vocabulary's share of the gain rests on an ablation within one model
family. Its condition is abundant in-domain text, so it says nothing of
domains where that is lacking.
