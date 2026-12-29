---
number: 2662
status: Proposed
formerly:
- THEORY-tmpyaq06
promote_when: >-
  A second reading of the proofs of Theorems 3.1, 4.1 and 5.1 (the ALT
  version) confirming that a learner with O(M) memory for facts can make
  O(OPT log N + M log N) mistakes against N experts with M memory, and
  that Ω(M log N) extra mistakes are unavoidable.
title: 'A learner choosing which facts to keep in a small memory can nearly match the best of several memory-bounded retention policies on an arbitrary stream, with an unavoidable extra cost proportional to memory times the log of the number of policies'
short_label: "Near-best memory policy"
statement: >-
  Bhattacharjee and Mahajan show that, when facts are the graph of a
  fixed answer map and arrive with questions in an arbitrary stream, a
  learner with memory for O(M) facts can make O(OPT log N + M log N)
  mistakes, where OPT is the best of N experts with memory M, given an
  oracle to the experts' memories or experts that keep their M
  highest-valued facts and questions only on taught facts; and that
  Ω(OPT + M log N) mistakes are unavoidable; facts are never wrong and
  none is inferred from another
version: 1
warrant: demonstrated
defeated_if: >-
  An error in the proof of Theorem 3.1, 4.1 or 5.1; or a reading of the
  model showing that a kept fact can be false or can be inferred from
  others.
tags:
- learning-theory
date: '2026-12-11'
source:
- LIT-4111
bears_on:
- QUESTION-611
summary: >-
  Bhattacharjee and Mahajan (ALT 2022), [LIT-4111](../literature.d/LIT-4111.md), read in part in
  [NOTE-2562](../notes.d/NOTE-2562.md): the model, Remark 3.1, Assumption 4.1 and the statements
  of Theorems 3.1, 4.1 and 5.1. It answers the lead's question of it: the
  memory keeps facts that are true by construction and independent;
  removal is eviction, never retraction; and the paper does not cite
  Hopkins et al. Proofs not read.
---


# THEORY-2662: A learner choosing which facts to keep in a small memory can nearly match the best of several memory-bounded retention policies on an arbitrary stream, with an unavoidable extra cost proportional to memory times the log of the number of policies

## Source

Bhattacharjee and Mahajan (ALT 2022), [LIT-4111](../literature.d/LIT-4111.md), read in part in
[NOTE-2562](../notes.d/NOTE-2562.md).

## What was actually shown

Weighted majority fails here twice: the learner cannot see which facts an
expert holds without storing MN facts, and when weights shift it cannot
recover facts it did not keep (Remark 3.1). Lazy Weights updates weights
rarely, with weights 0 and 1, and with an oracle to the experts' memories
gets O(OPT log N + M log N) mistakes in 2M memory (Theorem 3.1). For
value-based experts, under a sequential adversary that asks only taught
facts, the oracle is dropped at 4M memory (Theorem 4.1). A lower bound of
Ω(OPT + M log N) for O(M) memory shows the additive M log N is needed
(Theorem 5.1).

## What this does not say

- Nothing about inference: facts do not imply one another, so a kept
  fact never stands for a dropped one, as a compressed sample does in
  [LIT-4007](../literature.d/LIT-4007.md).
- Nothing about revision: facts are the graph of a fixed Φ, so nothing
  kept is ever withdrawn as false.
- Not a contrast with [LIT-4007](../literature.d/LIT-4007.md): the paper does not cite it.
