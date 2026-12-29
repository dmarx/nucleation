---
number: 1793
status: Proposed
formerly:
- THEORY-tmpsuvav
title: 'Self-referential agents improve, sometimes regress'
short_label: "Gödel Agent mostly gains"
statement: >-
  Yin and colleagues report that an LLM agent able to inspect and rewrite
  its own running code, including its self-improvement routine, raised its
  benchmark accuracy from a chain-of-thought start to levels matching or
  beating a meta-learned agent designer on four reasoning benchmarks, and
  that in 100 MGSM trials it ended below its starting policy 14% of the
  time, with its rare crashes typically caused by editing its own
  improvement module.
version: 1
tags:
- agency
- anthology-candidate
date: '2026-11-12'
source:
- LIT-2290
promote_when: >-
  the Table 1 comparison with Meta Agent Search and the §6.2 robustness
  figures (4%, 92%, 14%; the cause of terminations) are checked against
  arXiv:2410.04444v4.
bears_on:
- QUESTION-457
- QUESTION-388
summary: >-
  The central account of [LIT-2290](../literature.d/LIT-2290.md), read in [NOTE-1880](../notes.d/NOTE-1880.md). Proposed until its
  promote_when is met.
---

# THEORY-1793: Self-referential agents improve, sometimes regress

## The account

Yin and colleagues report that an LLM agent able to inspect and rewrite its own running code,
including its self-improvement routine, raised its benchmark accuracy from a chain-of-thought
start to levels matching or beating a meta-learned agent designer on four reasoning benchmarks,
and that in 100 MGSM trials it ended below its starting policy 14% of the time, with its rare
crashes typically caused by editing its own improvement module.

## Note of 2026-12-05: Krier (2026), read

Background, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), contrasts his ecosystem account with Yampolskiy's "Recursive Source-Code Improvement" in a single self-modifying agent (p.19). This reading reports an agent rewriting its own code, improvement routine included, with gains and occasional regression, a small instance of the agent-internal loop. It does not bear on whether such loops close at scale, which Krier doubts.
