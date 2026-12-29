---
number: 2394
status: Proposed
formerly:
- THEORY-tmpcx1pz
promote_when: >-
  A reading of the work confirms that Packer and colleagues state that a
  fixed-context model, given a virtual-memory-style hierarchy of main
  context and external stores that it manages itself through function calls,
  does better than fixed-context baselines on long-document question
  answering and multi-session conversation. Whether the account is right is
  not asserted.
title: 'A language model can page its own context like virtual memory'
short_label: "LLM virtual memory"
statement: >-
  Packer and colleagues propose that a language model with a fixed context
  window can be given an effectively larger one by a memory hierarchy on the
  model of an operating system's virtual memory, a main context the model
  reads and external recall and archival stores, between which the model
  itself moves information by function calls, and report that this does
  better than fixed-context baselines on question answering over long
  documents and on conversation across sessions
version: 1
tags:
- information-retrieval
- databases
date: '2026-12-02'
source:
- LIT-3269
bears_on:
- QUESTION-108
corroborates:
- CLAIM-1595
summary: >-
  Packer et al., MemGPT (2023). The account the record expects to draw from
  the work, attributed at the owner's direction of 2026-12-02 ("and yes, go
  ahead and write expected readings where they're still needed"). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner, 2026-12-02).
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations TERM-186 — the unread source and the entries not in force that the expected account is read against -->

# THEORY-2394: A language model can page its own context like virtual memory

Charles Packer et al., MemGPT: Towards LLMs as Operating Systems (2023),
arXiv 2310.08560, [LIT-3269](../literature.d/LIT-3269.md).

## The account, as expected

Packer and colleagues treat the context window as a computer's main memory
and add tiers outside it: a store of the full conversation history the model
can search and an archival store it can write to and read from. The model is
prompted to manage these itself, calling functions to page information in
and out, summarizing what it evicts, and being interrupted by events such as
memory pressure. They evaluate it on long-document question answering and on
multi-session chat where the agent must remember earlier sessions, and
report that it does better than the same models limited to their native
context.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-1595](../claims.d/CLAIM-1595.md) holds that a model working through a record can have
capabilities that belong to the two together, with the model's parameters
fixed. MemGPT changes no weights and gains capability from the memory
arrangement alone; it carries `corroborates`. The outline (Chapter 14) cites
it beside [THEORY-1771](THEORY-1771.md) as outside corroboration.

[TERM-186](../terms.d/TERM-186.md) grades availability by tiers and names MemGPT as prior work on
tiers an agent manages; [QUESTION-108](../questions.d/QUESTION-108.md) asks when a structured record does
better than a summary or a transcript, and MemGPT's hierarchy combines both
with searchable stores; it carries `bears_on`.

## What it does not show

- That the paper states and finds it, until read.
- As expected, the gains depend on the underlying model's skill at function
  calling, and the benchmarks are few. The tiers are managed by the model's
  own calls, with no review of what is retained or dropped, which is the
  governance [TERM-186](../terms.d/TERM-186.md) adds.
