---
number: 2525
status: Proposed
formerly:
- THEORY-tmp6tit7
promote_when: >-
  A reading of the work confirms that Rajaraman, Jiao and Ramchandran
  state transformers on character-level Markov data can stall near
  unigram loss, while with a suitable dictionary tokenizer even a
  unigram model over tokens comes near optimal cross-entropy. Whether
  the account is right is not asserted.
title: 'With a suitable tokenizer even a unigram model over tokens comes near the optimal loss on Markov data that transformers fail to learn from characters'
statement: >-
  Rajaraman, Jiao and Ramchandran find that transformers trained on
  characters from higher-order Markov sources can fail to learn them,
  stalling near the loss of a character-unigram model, and prove that
  with a suitable tokenizer, such as a dictionary built by an LZW- or
  BPE-like procedure with a large enough vocabulary, even a unigram
  model over tokens comes near the source's optimal cross-entropy
version: 1
tags:
- learning-theory
- representation-learning
date: '2026-12-05'
source:
- LIT-3609
corroborates:
- CLAIM-761
- CLAIM-1839
summary: >-
  Rajaraman, Jiao and Ramchandran, An Analysis of Tokenization:
  Transformers under Markov Data (2024). The account the record expects
  to draw from the work, attributed at the owner's direction of
  2026-12-04 ("file anticipated readings from here forward. register the
  LITs deferred."). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until
  read, and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3609 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2525: With a suitable tokenizer even a unigram model over tokens comes near the optimal loss on Markov data that transformers fail to learn from characters

Rajaraman, Jiao and Ramchandran (2024), Advances in Neural Information Processing Systems 37 ([LIT-3609](../literature.d/LIT-3609.md)).

## The account, as expected

Rajaraman, Jiao and Ramchandran find that transformers trained on
characters from higher-order Markov sources can fail to learn them,
stalling near the loss of a character-unigram model, and prove that with a
suitable tokenizer, such as a dictionary built by an LZW- or BPE-like
procedure with a large enough vocabulary, even a unigram model over tokens
comes near the source's optimal cross-entropy.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-761](../claims.d/CLAIM-761.md): the dependencies a tokenizer resolves in
advance are work the model no longer has to do, so a model too weak to
learn the source from characters can model it well over tokens. It
corroborates [CLAIM-1839](../claims.d/CLAIM-1839.md): primitives and parametric learning partly
substitute. It bears on [THEORY-846](THEORY-846.md)'s point that computation on the data
can make information usable by a restricted family of predictors: the
tokenizer is that computation and the unigram model the restricted family.
No new claim of this filing rests on it.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The sources are stylized Markov processes, the failure of
character-level training is empirical under the paper's training setups,
and the near-optimality is a bound for an idealized model over tokens. It
does not show that tokenization is what makes natural-language modelling
tractable.
