---
number: 2530
status: Proposed
formerly:
- THEORY-tmpqwjej
promote_when: >-
  A reading of the work confirms that Su and colleagues state MedTok
  builds tokens for medical codes from their descriptions and ontology
  relations, and health-record models do better with it than with
  standard code tokenizers. Whether the account is right is not
  asserted.
title: 'Tokenizing medical codes by their text descriptions and ontology relations improves models of health records'
statement: >-
  Su and colleagues propose MedTok, which tokenizes each medical code by
  encoding its text description with a language model and its relations
  in biomedical ontologies with a graph encoder, quantizing both into a
  shared token vocabulary, and find that models of electronic health
  records perform better with it in place of their standard code
  tokenizers, across several datasets and tasks
version: 1
tags:
- representation-learning
- anthology-candidate
date: '2026-12-05'
source:
- LIT-3589
summary: >-
  Su, Messica, Huang, Johnson, Fesser, Gao, Sahneh and Zitnik,
  Multimodal Medical Code Tokenizer (2025). The account the record
  expects to draw from the work, attributed at the owner's direction of
  2026-12-04 ("file anticipated readings from here forward. register the
  LITs deferred."). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until
  read, and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3589 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2530: Tokenizing medical codes by their text descriptions and ontology relations improves models of health records

Su, Messica, Huang, Johnson, Fesser, Gao, Sahneh and Zitnik (2025), ICML 2025; arXiv 2502.04397 ([LIT-3589](../literature.d/LIT-3589.md)).

## The account, as expected

Su and colleagues propose MedTok, which tokenizes each medical code by
encoding its text description with a language model and its relations in
biomedical ontologies with a graph encoder, quantizing both into a shared
token vocabulary, and find that models of electronic health records
perform better with it in place of their standard code tokenizers, across
several datasets and tasks.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It belongs with [CASE-459](../cases.d/CASE-459.md): in both, organization done by experts
(clinical ontologies) is built into a model's primitives, the route
[CLAIM-1839](../claims.d/CLAIM-1839.md) calls representational adaptation and [CLAIM-761](../claims.d/CLAIM-761.md) calls
stored work. It is not set as corroborating either, since the comparison is
of downstream performance with the model's learning not held to a budget.
No new claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The gains are against the code tokenizers the baseline models used,
with the downstream models otherwise fixed; they do not separate the
contribution of the text from that of the ontology except by the paper's
own ablations, and say nothing of tokenization of free text.
