---
number: 1836
status: Proposed
formerly:
- CLAIM-tmpihvi3
title: 'The record''s topics grow by splitting, and their hierarchy is held only in how they co-occur'
short_label: "Topics grow by splitting"
statement: >-
  The record's topic vocabulary develops by differentiation: when a
  cluster of holdings becomes coherent enough, a new topic is split off
  from the topics that held it, and the relation between the new topic
  and its parents is not kept as data, so the vocabulary's hierarchy
  survives only implicitly, in the co-occurrence of topics on entries,
  and in blurbs and decisions
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A relation between topics recorded as data in the configuration or the
  record (a parent, a broader term, a group that orders them), beyond
  the LIT scheme's philosophy group; or topics added other than by
  splitting holdings from existing topics, as the usual case.
tags:
- design-rationale
- information-retrieval
date: '2026-12-05'
line:
- record-as-apparatus
bears_on:
- QUESTION-579
summary: >-
  The owner's, at U2 of the exchange "Consolidate Luria Config"
  (ChatGPT, shared 2026-12-05), replying to A1's advice to keep `topics`
  a vocabulary: "one reason I was thinking we might benefit from
  promoting it is it would give us a more direct way to encode the
  topical hierarchy. right now, we just split when we need new
  vocabulary, and the hierarchy is implicit in the topic co-occurrence
  structure." The claim is the owner's; A2's examples are [ADR-055](../decisions.d/ADR-055.md) and
  [ADR-062](../decisions.d/ADR-062.md).
---

# CLAIM-1836: The record's topics grow by splitting, and their hierarchy is held only in how they co-occur

## The claim

The owner's, at U2: "right now, we just split when we need new vocabulary,
and the hierarchy is implicit in the topic co-occurrence structure."

## What shows it

- **Splits.** [ADR-055](../decisions.d/ADR-055.md) adds `endosymbiosis`, from holdings spread across
  `ecology` and `natural-sciences`; [ADR-062](../decisions.d/ADR-062.md) adds `social-identity` and
  `altruism`. Each decision says where the new topic came from, in prose;
  the vocabulary keeps only the new term.
- **The one declared structure** is the LIT scheme's `philosophy` tag group
  ([ADR-003](../decisions.d/ADR-003.md)), a label over 25 topics, which "is not a rule about how they
  combine".

## What it leaves open

Whether the co-occurrence structure would recover the hierarchy the
decisions describe is [LEAD-375](../leads.d/LEAD-375.md)'s to test. Whether to hold the hierarchy as
data is [LEAD-381](../leads.d/LEAD-381.md)'s.
