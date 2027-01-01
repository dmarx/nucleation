---
number: 1786
status: Proposed
formerly:
- THEORY-tmpqb5z0
title: '620 LLM ontology updates from 10-Q filings'
short_label: "10-Q ontology updates"
statement: >-
  The TRACE-OU-Bench card (2026) describes 620 LLM-generated ontology-update
  proposals from SEC 10-Q filings of 2016–2026
version: 1
tags:
- learning-theory
- anthology-candidate
date: '2026-11-12'
source:
- LIT-2304
promote_when: >-
  the dataset card describes the four labels, the single annotator with
  blinded repeats, and the O0→O1→O2 construction in which later splits are
  generated against snapshots built from earlier reviewed updates.
bears_on:
- QUESTION-458
summary: >-
  The central account of [LIT-2304](../literature.d/LIT-2304.md), read in [NOTE-1829](../notes.d/NOTE-1829.md). Proposed until its
  promote_when is met.
---

# THEORY-1786: 620 LLM ontology updates from 10-Q filings

## The account

The TRACE-OU-Bench card (2026) describes 620 LLM-generated ontology-update proposals from [SEC 10](../passages.d/SEC-010.md)-Q filings of 2016–2026. One annotator, following a written governance protocol, judged each as accept, modify, reject or insufficient evidence against the ontology snapshot then in force. Snapshots are rebuilt from the accepted updates of each earlier period, so later proposals are judged against an ontology the earlier decisions produced.
