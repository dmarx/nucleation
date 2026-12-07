---
number: 1771
status: Active
formerly:
- THEORY-tmpkjz86
title: 'Evolving note-linked memory beats fixed memory'
statement: >-
  - **Sentence**: Xu et al. (2025) propose A-MEM, an agent memory in which
  an LLM writes each new memory as a Zettelkasten-style note, links it to
  similar earlier notes and rewrites those notes' descriptions in place, and
  report that it outperforms fixed-structure memory baselines on
  long-conversation question answering, most on multi-hop questions, at
  lower token cost, with link generation and memory evolution each
  contributing in ablation. -
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
tags:
- information-retrieval
- anthology-candidate
date: '2026-11-12'
source:
- LIT-2502
promote_when: >-
  the paper's §3 describes link generation and in-place memory evolution,
  and its §4 reports higher scores than the LoCoMo, ReadAgent, MemoryBank
  and MemGPT baselines on LoCoMo (largest on multi-hop), lower token use,
  and an ablation in which removing either module lowers performance.
bears_on:
- QUESTION-108
corroborates:
- CLAIM-184
summary: >-
  The central account of [LIT-2502](../literature.d/LIT-2502.md), read in [NOTE-1857](../notes.d/NOTE-1857.md). Proposed until
  its promote_when is met.
---

# THEORY-1771: Evolving note-linked memory beats fixed memory

## The account

- **Sentence**: Xu et al. (2025) propose A-MEM, an agent memory in which an LLM writes each new memory as a Zettelkasten-style note, links it to similar earlier notes and rewrites those notes' descriptions in place, and report that it outperforms fixed-structure memory baselines on long-conversation question answering, most on multi-hop questions, at lower token cost, with link generation and memory evolution each contributing in ablation.
-
