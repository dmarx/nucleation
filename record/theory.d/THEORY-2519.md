---
number: 2519
status: Proposed
formerly:
- THEORY-tmpfbod0
promote_when: >-
  A reading of the work confirms that Zouhar et al. state that the Rényi
  efficiency of a tokenizer's unigram distribution predicts translation
  BLEU better than compressed length. Whether the account is right is
  not asserted.
title: 'The Rényi efficiency of a tokenization''s token distribution predicts translation quality better than its compressed length does'
statement: >-
  Zouhar, Meister, Gastaldi, Du, Sachan and Cotterell propose treating
  tokenization as a noiseless channel from text to model and scoring a
  tokenizer by the Rényi efficiency of its token unigram distribution, a
  measure that penalizes both very frequent and very rare tokens, and
  find over many tokenizers that it correlates with machine translation
  quality (BLEU) much better than the compressed length of the text does
version: 1
tags:
- representation-learning
- information-theory
date: '2026-12-05'
source:
- LIT-3614
summary: >-
  Zouhar, Meister, Gastaldi, Du, Sachan and Cotterell, tokenization and
  the noiseless channel (2023). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3614 — Deferred; the unread source of the expected account -->

# THEORY-2519: The Rényi efficiency of a tokenization's token distribution predicts translation quality better than its compressed length does

Zouhar, Meister, Gastaldi, Du, Sachan and Cotterell (2023), Proceedings of the 61st Annual Meeting of the ACL (Volume 1: Long Papers).

## The account, as expected

Zouhar, Meister, Gastaldi, Du, Sachan and Cotterell propose treating
tokenization as a noiseless channel from text to model and scoring a
tokenizer by the Rényi efficiency of its token unigram distribution, a
measure that penalizes both very frequent and very rare tokens, and find
over many tokenizers that it correlates with machine translation quality
(BLEU) much better than the compressed length of the text does.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-1848](../claims.d/CLAIM-1848.md) rests on what this account holds, that how far a
tokenizer compresses does not track how well the model reading its output
performs. The claim names the work in `grounds`; this reading is the
account it would rest on, and the lead may add it there. It also states
in the work's own terms the point of [CLAIM-1840](../claims.d/CLAIM-1840.md) that the right units
are fixed neither by frequency nor by granularity alone.

## What it does not show

That the work states this, until it is read. The evidence is
correlational and for machine translation. A known reply, Cognetta,
Zouhar, Moon and Okazaki's "Two Counterexamples to Tokenization and the
Noiseless Channel" (2024, not registered), constructs tokenizers with
high Rényi efficiency and worse translation, so the measure is not a
sufficient criterion; that limit leaves the claim's negative point about
compression standing.
