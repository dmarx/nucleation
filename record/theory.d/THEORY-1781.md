---
number: 1781
status: Proposed
formerly:
- THEORY-tmpol9my
title: 'GraphRAG preferred by judges, not by claims'
short_label: "GraphRAG's mixed results"
statement: >-
  Edge et al. (2024) propose GraphRAG, which answers whole-corpus questions
  by summarizing a hierarchy of communities in an LLM-extracted entity graph
  and combining the community answers, and report that LLM judges prefer its
  answers to vector RAG's on comprehensiveness and diversity, while
  claim-based measures find no significant difference from map-reduce
  summarization of the source text, over which its advantage is lower token
  cost.
version: 2
history:
- version: 2
  date: '2026-12-29'
  note: >-
    Stray markup removed from the statement and the account; the wording is
    unchanged.
tags:
- information-retrieval
- anthology-candidate
date: '2026-11-12'
source:
- LIT-2501
promote_when: >-
  the paper's §5 reports both an LLM-judged advantage over vector RAG on
  comprehensiveness and diversity and no significant claim-based difference
  between the graph conditions and source-text map-reduce summarization
  (TS), with the token savings of Table 2.
bears_on:
- QUESTION-108
summary: >-
  The central account of [LIT-2501](../literature.d/LIT-2501.md), read in [NOTE-1874](../notes.d/NOTE-1874.md). Proposed until
  its promote_when is met.
---

# THEORY-1781: GraphRAG preferred by judges, not by claims

## The account

Edge et al. (2024) propose GraphRAG, which answers whole-corpus questions by summarizing a hierarchy of communities in an LLM-extracted entity graph and combining the community answers, and report that LLM judges prefer its answers to vector RAG's on comprehensiveness and diversity, while claim-based measures find no significant difference from map-reduce summarization of the source text, over which its advantage is lower token cost.
