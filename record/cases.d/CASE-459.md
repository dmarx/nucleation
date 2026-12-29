---
number: 459
status: Proposed
formerly:
- CASE-tmpbhs6f
title: 'K-Tokeniser: clinical ontologies built into a tokenizer'
short_label: "Ontologies in tokenizers"
statement: >-
  Hasan and colleagues (2024 preprint, published 2025 under a revised
  title), as A reports them, build knowledge from clinical ontologies into
  a tokenizer's vocabulary and into the initial embeddings of its new
  tokens, and report needing less training data to match a baseline
  tokenizer trained on the full dataset, and a 13% gain in micro-F1 on
  automated clinical coding
version: 1
standing: documented
kind: reported-study
reported_in:
- LIT-3583
tags:
- representation-learning
- linguistics
- learning-theory
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
illustrates:
- CLAIM-761
summary: >-
  Known from the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), unread: A4 §4 offers it among the candidates for the paper
  the owner half-remembered at U4, and A5 §4.2 uses it as substitution for
  training data. How much less data it needed is lost: the figure A gave
  did not survive the transcript's decoding. The figures are A's report.
  The wording is A's (ChatGPT, at A4 and A5 of the exchange "Universal
  Memory Schema Argument"); adopting it is the owner's call.
---

# CASE-459: K-Tokeniser: clinical ontologies built into a tokenizer

## The case

Infusing Clinical Knowledge into Tokenisers for Language Models (Hasan et
al., arXiv 2406.14312), published, A says, as Infusing Clinical Knowledge
into Language Models by Subword Optimisation and Embedding Initialisation.
A4 §4: "The authors introduce **K-Tokeniser**, which incorporates
knowledge from clinical ontologies into vocabulary construction and
initializes embeddings for newly introduced tokens." Reported: less data
needed "to match the baseline tokenizer trained on the full dataset" (the
amount did not survive decoding), and "a 13% increase in micro-F1 for
automated clinical coding."

A5 §4.2: "Organizational work performed by human experts is incorporated
into the representation, reducing the amount of task-specific learning
subsequently required." And its caveat, kept: "This is not learning from
nothing. The prior domain knowledge and embedding initialization are
themselves inputs to the adaptation process. The result nevertheless
establishes that learning can be distributed differently across the
components of an intelligent system."

## What it can show

An outside instance of [CLAIM-761](../claims.d/CLAIM-761.md)'s stored work: classifications that
others built (the clinical ontologies) are put where they replace part of
the learning a task would otherwise need. On A's own caveat it shows the
learning relocated, not removed: the ontology's construction and the
embedding initialization are costs paid elsewhere, which [CLAIM-761](../claims.d/CLAIM-761.md) counts
among the costs its expansion is conditional on. It cannot separate the
tokenizer's share of the gain from the initialization's.
