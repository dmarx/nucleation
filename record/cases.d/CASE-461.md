---
number: 461
status: Proposed
formerly:
- CASE-tmpxg821
title: 'Biomedical language models robust to linguistically sub-optimal tokenization'
short_label: "Bad tokenizing harmless"
statement: >-
  A 2023 BioNLP study, as A reports it, finds that segmenting biomedical
  terms more accurately in linguistic terms does not improve masked
  language modelling, named entity recognition or entity linking in its
  experiments; A reads it as a model already able to compose what the
  better segmentation would supply
version: 1
standing: documented
kind: reported-study
reported_in:
- LIT-3600
tags:
- representation-learning
- linguistics
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
illustrates:
- CLAIM-1417
summary: >-
  Known from the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), unread: A4 §6 offers it as "A useful counterexample" to the
  medical tokenizer results, and A5 §6 as a constraint on the theory. It
  bears against reading those results as showing that tokens aligned with
  domain concepts help in general. A's explanation, that the models
  already compose the concepts cheaply, is A's hypothesis; A does not say
  the study measures it. The wording is A's (ChatGPT, at A4 and A5 of the
  exchange "Universal Memory Schema Argument"); adopting it is the owner's
  call.
---

# CASE-461: Biomedical language models robust to linguistically sub-optimal tokenization

## The case

Biomedical Language Models are Robust to Sub-optimal Tokenization (BioNLP
2023; A names no authors). A4 §6: "The researchers found that more
linguistically accurate segmentation of biomedical terminology did not
improve named entity recognition, entity linking or masked language
modeling performance in their experiments."

A4: "This does not contradict the nonuniversality thesis. It reinforces
the need to distinguish linguistic adequacy from operational adequacy. A
model may already possess the capacity to compensate for seemingly poor
segmentation." A5 §6: "Suppose a model already possesses an inexpensive
means of composing the representation of a biomedical concept from its
constituent subwords. Introducing a dedicated token might supply little
additional capability. It might even introduce a new learning burden."

## What it can show

The objection-bearing case of the batch. Against the medical results it
shows that segmenting a domain's terms as a linguist would is not, by
itself, what helps; against the claim, filed in this batch, that
reorganizing primitives can substitute for other adaptation resources, it
marks the claim's "under some conditions" as doing real work. It
illustrates [CLAIM-1417](../claims.d/CLAIM-1417.md) only on A's reading, in which the model is the
expert for whom the extra structure is redundant; that the models compose
the terms cheaply is A's hypothesis, not something A reports the study
measuring.
