---
number: 375
status: Open
formerly:
- LEAD-tmp2dbci
title: 'Compute the record''s topic co-occurrence graph and reconstruct the history of its splits, and compare them'
short_label: "Map topic co-occurrence"
version: 1
stage: idea
method:
- empirical
- historical
tags:
- information-retrieval
- network-science
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- CLAIM-1836
- CLAIM-1835
- CLAIM-1833
summary: >-
  From A2 of the exchange "Consolidate Luria Config" (ChatGPT, shared
  2026-12-05), which says it has "not computed the actual topical
  co-occurrence matrix or reconstructed the full taxonomy's history in
  this review; those would be worthwhile inputs to the initial
  hierarchy". The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1836, CLAIM-1835, CLAIM-1833, CASE-344 — Proposed or new; entries this entry cites as open -->

# LEAD-375: Compute the record's topic co-occurrence graph and reconstruct the history of its splits, and compare them

## What it would do

From the entries' tags, compute the co-occurrence graph of the topics
(counts and a normalized association such as PMI), controlling for the
tagging rules: the primary topic first and the flags last. From the
decisions that added topics ([ADR-003](../decisions.d/ADR-003.md), [ADR-055](../decisions.d/ADR-055.md), [ADR-062](../decisions.d/ADR-062.md) and the rest) and the
history of `luria.yaml`, reconstruct each topic's split: when, from which
topics, and over which holdings. Then test the owner's account
([CLAIM-1836](../claims.d/CLAIM-1836.md)): does the co-occurrence graph recover the splits the
decisions describe? Test [CLAIM-1835](../claims.d/CLAIM-1835.md): are a split topic's sources its
broader topics? And apply [CLAIM-1833](../claims.d/CLAIM-1833.md)'s table to the result.

## What is not yet settled

Which association measure to use, and how to keep the tagging rules from
making structure. [CASE-344](../cases.d/CASE-344.md)'s comparison of PMI with WordNet may serve as a
method.
