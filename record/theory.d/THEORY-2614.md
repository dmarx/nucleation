---
number: 2614
status: Proposed
formerly:
- THEORY-tmpnm7xw
promote_when: >-
  A second reading of the paper, or a rerun of its released empirical
  models, confirms that the signalling fraction between successive
  prefixes' parse distributions, computed from BERT completions parsed by
  spaCy, rises at the disambiguating region of garden-path sentences,
  correlates positively with the published reading times of Sturt et al.
  and Grodner et al., and predicts a larger garden-path effect for NP/Z
  than for NP/S sentences.
title: 'Signalling fraction of language-model parses tracks garden-path difficulty'
short_label: "Garden-path difficulty"
statement: >-
  Modelling each word read as a step between two measurement contexts, a
  prefix and its extension, with probabilities over dependency parses from
  a language model, the signalling fraction of each step peaks where a
  garden-path sentence disambiguates, correlates with human reading times,
  and separates hard from easy garden paths where surprisal does not
version: 1
warrant: empirical
defeated_if: >-
  A rerun on the released models, or on trial-level reading times, in
  which the signalling fraction's correlation with reading times vanishes
  or its NP/Z against NP/S difference does not hold across the BERT and
  spaCy variants. A failure of the models to be contextual does not meet
  this condition: they are acyclic and were never meant to be.
tags:
- linguistics
- contextuality
- causality
date: '2026-12-08'
source:
- LIT-3101
summary: >-
  Wang and Sadrzadeh (2024), [LIT-3101](../literature.d/LIT-3101.md), read in [NOTE-2522](../notes.d/NOTE-2522.md). The account
  is theirs; that its signalling is a language model's, between contexts
  that differ by the word added, and so not the direct influence a CbD
  test on judgements discounts, is the reading's.
---

# THEORY-2614: Signalling fraction of language-model parses tracks garden-path difficulty

Wang and Sadrzadeh (2024), [LIT-3101](../literature.d/LIT-3101.md), read in [NOTE-2522](../notes.d/NOTE-2522.md).

## The account

Parallel-ranking readers keep a distribution over the parses of what they
have read. Each pair of successive prefixes is a two-context presheaf
model; its signalling fraction, one minus the overlap of the two
distributions over the shorter prefix's parses, measures how much the
next word forces a revision. With distributions from BERT completions
parsed by spaCy, the fraction is small at most words and large at the
disambiguating one ("would" in "The employees understood the contract
would change": 0.79 against 0.05 at "the"). Against two published sets of
averaged reading times, it correlates positively for every model pair,
predicts a garden-path effect closer to the human one than surprisal on
one set, and predicts a larger effect for NP/Z than NP/S sentences.

## What could have come out otherwise

The correlations and the NP/Z against NP/S difference; smaller model
variants predicted the wrong sign.

## What it does not show

Contextuality: the models are acyclic and "cannot, by design, be
contextual". Anything about human judgements: no judgement is elicited,
and the probabilities are a language model's. Anything about pragmatics,
which the authors say they do not yet know how to model.
