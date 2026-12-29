---
number: 457
status: Proposed
formerly:
- CASE-tmp1meve
title: 'Adaptive tokenization recovers most of the gain of domain-adaptive pretraining'
short_label: "RoBERTa plus new tokens"
statement: >-
  Sachidananda, Kessler and Lai (2021), as A reports them, adapt a
  pretrained RoBERTa to a domain by adding about 10,000 domain-specific
  tokens, a 6% increase in parameters, and recover over 85% of the benefit
  of further domain-specific pretraining, over 72 times faster; the speed
  compares 64 CPUs with 8 TPUs and is not normalized for computation
version: 1
standing: documented
kind: reported-study
reported_in:
- LIT-3587
tags:
- representation-learning
- learning-theory
- linguistics
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
summary: >-
  Known from the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), unread: A4 §2 offers it as a possible match for the paper
  the owner half-remembered at U4, and A5 §4.1 uses it as substitution for
  training computation. A4 gives the 72-times figure without qualification;
  A5 adds that it compares unlike hardware. The figures are A's report,
  from the published abstract as A says. The wording is A's (ChatGPT, at
  A4 and A5 of the exchange "Universal Memory Schema Argument"); adopting
  it is the owner's call.
---

# CASE-457: Adaptive tokenization recovers most of the gain of domain-adaptive pretraining

## The case

Efficient Domain Adaptation of Language Models via Adaptive Tokenization
(Sachidananda, Kessler and Lai, SustaiNLP 2021). A5 §4.1: they "investigate
adapting a pretrained RoBERTa model by extending its tokenizer with
domain-specific primitives." Reported: "Over 85%" of the benefits of
domain-specific pretraining recovered; "Over 72×" faster adaptation in the
reported hardware comparison; a 6% increase in model parameters; 10,000 new
domain-specific tokens (A4 §2); four domains evaluated (A5 §4.1).

A5's caveat, kept: "The speed comparison uses 64 CPUs for adaptive
tokenization and 8 TPUs for further pretraining. It is not a
hardware-normalized FLOP comparison."

## What it can show

That a large share of what further pretraining bought, on these domains and
this model, could be bought by a different route, changing the units the
model reads. It cannot show a rate of exchange between the two routes: the
cost comparison is wall-clock time on unlike hardware, and the new tokens
come with new embeddings, so the parameters change too. A does not name
the four domains, and A4 does not say they include a medical one.
