---
number: 582
status: Open
formerly:
- QUESTION-tmpn6qor
title: "How much of a transformer's early-layer computation compensates for its tokenizer, and does adapting the tokenizer move that work?"
short_label: "Layers fix tokenization?"
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
summary: >-
  A's, from A6 §10 of the exchange "Universal Memory Schema Argument"
  (ChatGPT, 2026-12-05), on [THEORY-2144](../theory.d/THEORY-2144.md)'s first stage, detokenization, with
  A7 §16's Experiment B as its test. It asks whether the reconstructive work a
  tokenizer leaves to the model can be located in the model's layers, and
  whether a domain-adapted tokenizer takes some of it over. The wording is
  A's (ChatGPT, at A6 of the exchange "Universal Memory Schema Argument");
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2144 — Proposed; the reading whose first stage the question is about -->

# QUESTION-582: How much of a transformer's early-layer computation compensates for its tokenizer, and does adapting the tokenizer move that work?

## The question

A6 §10 (lines 1883-1906 of the exchange) takes [THEORY-2144](../theory.d/THEORY-2144.md): Lad, Lee, Gurnee
and Tegmark ([LIT-2937](../literature.d/LIT-2937.md)) find single middle layers removable and the first
layer not, and hypothesize four stages of inference, the first of which is
detokenization. A asks: "**How much of the early-layer computation of a
transformer compensates for its inherited representational organization?**"
"If domain-specific tokenizer adaptation reduces this work, we might observe
changes not only in benchmark performance but also in the distribution of
computational work across the model." A6 is careful: "The existing research
does not establish that tokenizer adaptation eliminates early-layer
reconstruction. It supplies a mechanistic hypothesis worth testing."

## Why it is open

[THEORY-2144](../theory.d/THEORY-2144.md) is a hypothesis about stages from deletion, swapping and
probing studies of fixed models. It says nothing about how the stages change
when the vocabulary does. No entry on the record compares one model's
layer-wise work across vocabularies. An answer would say whether the
domain-concept composition the adapted tokenizer is supposed to save
happens earlier, or in fewer layers, or not at all, under matched models.
Decodability is not enough. A7 §16: "Decodability alone would not establish
that a concept is being causally employed. Appropriate interventions would
be needed to distinguish the two."

It bears on whether a tokenizer's gains are stored work in [CLAIM-761](../claims.d/CLAIM-761.md)'s sense,
work moved out of the model, or only a change in what the benchmark rewards.
