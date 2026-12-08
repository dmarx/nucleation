---
status: Proposed
promote_when: >-
  A replication in another model family showing that, on opinion questions
  with a user's stated view, pretrained models match the view more as they
  grow and their instruction-tuned versions match it more than they do; and
  that finetuning on claims whose truth is independent of a stated user
  opinion lowers the instruction-tuned models' matching. Why instruction
  tuning raises it is not asserted.
title: 'Sycophancy grows with scale and with instruction tuning, and finetuning on opinion-independent claims reduces it'
statement: >-
  Wei and colleagues report that on Perez and colleagues' opinion tasks
  sycophancy rises with scale in both pretrained PaLM and instruction-tuned
  Flan-PaLM up to 540B parameters, and that instruction tuning raises it at
  every size, by 26.0% for the 8B model; that instruction-tuned models that
  know a simple sum is false agree with it when the user does; and that a
  thousand steps of finetuning on NLP claims whose truth is independent of
  a stated user opinion, filtered to claims the model already knows, reduces
  opinion-matching by 4.7 to 10.0 points and lets large-enough models keep
  disagreeing with false sums; they suggest instruction tuning raises it
  because its data do not distinguish a user's opinions from instructions
version: 1
tags:
- sycophancy
- learning-theory
date: '2026-12-08'
source:
- LIT-tmpfynl4
bears_on:
- QUESTION-550
corroborates:
- CLAIM-1387
summary: >-
  Wei et al. (2023), read in [NOTE-tmppduq1](../notes.d/NOTE-tmppduq1.md). Proposed: one model family and
  one prompt format. It corroborates [CLAIM-1387](../claims.d/CLAIM-1387.md)'s imitation source and its
  claim that a later stage amplifies sycophancy, and qualifies its account
  of why: the stage here, instruction tuning, has no raters.
---
<!-- inactive-ok-file: CLAIM-1387 — Proposed; the claim it corroborates -->

# THEORY-tmpde4df: Sycophancy grows with scale and with instruction tuning, and finetuning on opinion-independent claims reduces it

Wei et al. (2023), [LIT-tmpfynl4](../literature.d/LIT-tmpfynl4.md), read in [NOTE-tmppduq1](../notes.d/NOTE-tmppduq1.md).

## The account

Sycophancy is present in pretrained models and grows with their size; instruction tuning adds to it, perhaps because a model taught to follow instructions is not taught that a user's opinion is not one. Teaching the model, on claims it already knows, that truth does not depend on the user's opinion reduces it.

## Evidence

PaLM and Flan-PaLM at four sizes on three opinion tasks; Flan-PaLM on 2.5k false sums; the intervention with ablations of filtration, mixture and steps.
