---
number: 407
status: Open
formerly:
- LEAD-tmpb9tjb
title: 'Manipulate tokenizer, model capacity and training budget separately, to tell which is the binding resolution bottleneck where adapting the tokenizer does or does not help'
short_label: "Test tokenizer limits"
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- representation-learning
- linguistics
- novelty-unchecked
date: '2026-12-05'
line:
- learning-and-inquiry
- learned-structure
advances:
- CLAIM-1849
summary: >-
  A9 §16 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05): the resolution-bottleneck reading of the medical
  tokenization results "remains a hypothesis until tested through
  interventions that separately manipulate the relevant components". A
  names the test and gives no design; the design below is the
  assistant's (Claude, in this session). Adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1711 — Proposed; the bound used to size the evaluation -->

# LEAD-407: Manipulate tokenizer, model capacity and training budget separately, to tell which is the binding resolution bottleneck where adapting the tokenizer does or does not help

## The question

Does a domain-adapted tokenizer help where tokenization is the binding
constraint, and fail to help where the limit lies elsewhere or is
already compensated ([CLAIM-1849](../claims.d/CLAIM-1849.md))?

## A design (the assistant's)

A factorial over one domain task family, such as biomedical text:

- **Tokenizer:** general vs domain-adapted, with the vocabulary size
  matched and embeddings initialized the same way.
- **Model capacity:** two or three sizes.
- **Training budget:** continued pretraining tokens at two or three
  levels.
- **Evaluation resolution:** a held-out set large enough to certify the
  expected differences, sized by [CLAIM-1711](../claims.d/CLAIM-1711.md)'s bound if it is reused
  adaptively.

The bottleneck reading predicts an interaction: the tokenizer's effect
is large where capacity or budget is ample relative to the domain's
fragmentation, and vanishes where the model is small or the budget is
low, or where a large model has compensated. A main effect of the
tokenizer with no interaction would count against it.

## Reading first

The studies of the earlier turns, filed in this batch as cases, should
be read for whether any already crosses tokenizer with capacity or
budget. Whether this experiment has been done has not been checked.
