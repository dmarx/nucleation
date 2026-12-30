---
number: 1771
status: Active
formerly:
- THEORY-tmpkjz86
title: 'Evolving note-linked memory beats fixed memory'
short_label: "Evolving LLM memory wins"
statement: >-
  Xu et al. (2025) propose A-MEM, an agent memory in which an LLM writes
  each new memory as a Zettelkasten-style note, links it to similar earlier
  notes and rewrites those notes' descriptions in place, and report that it
  outperforms fixed-structure memory baselines on long-conversation question
  answering, most on multi-hop questions, at lower token cost, with link
  generation and memory evolution each contributing in ablation.
version: 3
history:
- version: 2
  date: '2026-12-07'
  note: status
- version: 3
  date: '2026-12-29'
  note: >-
    The summary no longer says the entry is Proposed (ADR-188); it is
    Active. What it holds is unchanged. Stray markup removed from the
    statement and the account.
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
  The central account of [LIT-2502](../literature.d/LIT-2502.md), read in
  [NOTE-1857](../notes.d/NOTE-1857.md).
---

# THEORY-1771: Evolving note-linked memory beats fixed memory

## The account

Xu et al. (2025) propose A-MEM, an agent memory in which an LLM writes each new memory as a Zettelkasten-style note, links it to similar earlier notes and rewrites those notes' descriptions in place, and report that it outperforms fixed-structure memory baselines on long-conversation question answering, most on multi-hop questions, at lower token cost, with link generation and memory evolution each contributing in ablation.
