---
number: 402
status: Open
formerly:
- LEAD-tmppubu8
title: 'Compare a model''s original and domain-adapted tokenizers layer by layer, with interventions, to see whether adaptation moves compositional work out of the early layers'
short_label: "Trace tokenizer work"
version: 1
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- representation-learning
- learning-theory
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
advances:
- QUESTION-582
- THEORY-2144
summary: >-
  A7 §16's Experiment B of the exchange "Universal Memory Schema Argument"
  (ChatGPT, 2026-12-05), "Mechanistic redistribution of computational work",
  the test of the question A6 §10 asks about [THEORY-2144](../theory.d/THEORY-2144.md)'s detokenization
  stage. The wording is A's (ChatGPT, at A7 of the exchange "Universal Memory
  Schema Argument"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2144 — Proposed or Open; the entries this lead would advance or cites -->

# LEAD-402: Compare a model's original and domain-adapted tokenizers layer by layer, with interventions, to see whether adaptation moves compositional work out of the early layers

## Design

A7 §16 (lines 3118-3126 of the exchange): "Compare original and adapted
tokenizers to determine whether domain-specific concepts become
computationally accessible earlier in the network, whether compositional work
is reduced, and whether the distribution of causal contributions across
layers changes." A6 §10 (line 1904) puts it as "comparing matched models
using original and adapted vocabularies and examining where relevant domain
concepts become decodable, how many layers are required for their
composition, and whether early-layer interventions have different
consequences."

The design constraint: "Decodability alone would not establish that a
concept is being causally employed. Appropriate interventions would be needed
to distinguish the two." [THEORY-2144](../theory.d/THEORY-2144.md)'s own methods (single-layer deletion and
swapping, logit lens, probes) are the instruments to hand.

## What it needs

Matched models: one base model, two vocabularies, the same continued
training. Otherwise the layer-wise differences confound the vocabulary with
the training that adapted it. The objective, in A's words, "is to determine
whether work has genuinely been transferred into the acquired representation,
rather than merely obtaining a higher benchmark score."
