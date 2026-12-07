---
number: 403
status: Open
formerly:
- LEAD-tmpwivsx
title: 'Specialize a tokenizer step by step and measure at each step the cost of acquiring a held-out task family with held capabilities kept above a floor'
version: 1
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- representation-learning
- untried
date: '2026-12-05'
line:
- learning-and-inquiry
- learned-structure
advances:
- CLAIM-758
summary: >-
  A7 §16's Experiment D of the exchange "Universal Memory Schema Argument"
  (ChatGPT, 2026-12-05), "Developmental overconsolidation", with A6 §7's
  transfer frontier. It is the representational sibling of [LEAD-012](LEAD-012.md), which
  tests [CLAIM-758](../claims.d/CLAIM-758.md) across pretraining checkpoints with the vocabulary fixed;
  here the vocabulary is what is specialized. The wording is A's (ChatGPT, at
  A7 of the exchange "Universal Memory Schema Argument"); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-758 — Proposed or Open; the entries this lead would advance or cites -->

# LEAD-403: Specialize a tokenizer step by step and measure at each step the cost of acquiring a held-out task family with held capabilities kept above a floor

## Design

A7 §16 (lines 3138-3146 of the exchange): "Produce increasingly specialized
representations while tracking present performance. Then measure the cost of
acquiring a new family of activities outside the original training-task
distribution, while maintaining previously acquired capabilities above a
declared reliability threshold." "The important quantity is not merely
cross-domain accuracy immediately following specialization. It is the
acquisition cost of the new capabilities, conditional on preserving the old
ones." That is [CLAIM-758](../claims.d/CLAIM-758.md)'s signature: present performance improving while
a*(z; Q), the least cost of acquiring the family Q with the held
capabilities kept, rises (A7 §10.2).

A6 §7 (line 1782): "The appropriate experiment would measure a transfer
frontier across increasingly consolidated vocabularies while controlling the
retention of previously acquired capabilities."

## What either outcome would show

A7 §10.2: specialization "might also do the opposite: specialization could
establish transferable abstractions that facilitate subsequent learning.
Which occurs is an empirical question." A rise in a* with present performance
rising would be a representational witness for [CLAIM-758](../claims.d/CLAIM-758.md). A fall would show
that specialization of this kind is not overconsolidation. [LEAD-012](LEAD-012.md)'s
calibration, [LEAD-010](LEAD-010.md), is the model for checking first that the held-out
family is learnable and its cost measurable.

Marked untried: the record has read nothing that runs it.
