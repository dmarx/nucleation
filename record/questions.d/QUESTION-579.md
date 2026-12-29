---
number: 579
status: Open
formerly:
- QUESTION-tmp649gi
title: 'Which of the record''s configuration is knowledge about the record that belongs in entries of its own, and how should the rest be factored so that each declaration is made once?'
short_label: "What belongs in config?"
version: 1
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
summary: >-
  The owner's, at U1 of the exchange "Consolidate Luria Config"
  (ChatGPT, shared 2026-12-05): "the luria config for nucleation has
  gotten rather large. I'm wondering if we should promote a vocabulary
  or maybe consolidate kinds somewhere or some other opportunity for
  improvement?" A1 and A2 answer with three kinds of change: promote
  vocabularies whose values have acquired identity ([CLAIM-1834](../claims.d/CLAIM-1834.md)),
  consolidate schemes that differ only by kind, and factor repeated
  declarations. The question is the owner's; the answers are A's, and
  adopting them is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1836, CLAIM-1834, CLAIM-1837 — Proposed or new; entries this entry cites as open -->

# QUESTION-579: Which of the record's configuration is knowledge about the record that belongs in entries of its own, and how should the rest be factored so that each declaration is made once?

## The question

The owner's, at U1: "the luria config for nucleation has gotten rather
large. I'm wondering if we should promote a vocabulary or maybe consolidate
kinds somewhere or some other opportunity for improvement?" On 2026-12-05
`luria.yaml` held 3,119 lines, 20 vocabularies and 16 schemes of the
record's own.

## What the exchange proposed

A1 sorts the answer into three kinds, in its order of priority:

- **Promote a vocabulary** whose values have identity of their own ([CLAIM-1834](../claims.d/CLAIM-1834.md)):
  `works` and `lines` in A1, and in A2, at the owner's prompting,
  `topics` first ([LEAD-381](../leads.d/LEAD-381.md), [LEAD-397](../leads.d/LEAD-397.md)).
- **Consolidate schemes** that differ only by kind: POSTMORTEM and RETRO
  ([LEAD-374](../leads.d/LEAD-374.md)); EXEC to be investigated ([LEAD-390](../leads.d/LEAD-390.md)).
- **Factor repeated declarations** in luria itself: a relation registry
  and reusable field definitions ([LEAD-373](../leads.d/LEAD-373.md)), and a vocabulary a scheme supplies
  ([LEAD-383](../leads.d/LEAD-383.md)).

Behind all three is A's reading that some of the configuration is
knowledge about the record ([CLAIM-1837](../claims.d/CLAIM-1837.md)).

## Bearing

- [CLAIM-469](../claims.d/CLAIM-469.md) holds that luria's distinctions are revised through the
  record's own use, a split scheme making one object two and a promoted
  vocabulary making a value an entity. This question asks which revisions
  are now due.
- The owner's account of how the topics grew ([CLAIM-1836](../claims.d/CLAIM-1836.md)) is the case A2 turns
  on.
