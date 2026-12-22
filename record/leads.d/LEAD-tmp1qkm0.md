---
status: Open
title: 'Restate the T2I-CompBench interaction-scoring claim for both versions of the benchmark'
stage: specified
delegation: human
method:
- conceptual
tags:
- compositionality
date: '2026-12-22'
line:
- pragmatic-transport
advances:
- CLAIM-097
summary: >-
  [CLAIM-097](../claims.d/CLAIM-097.md)'s statement says T2I-CompBench's non-spatial relation category
  "scores them with CLIPScore and near human ceiling". The reading of
  T2I-CompBench++ ([NOTE-610](../notes.d/NOTE-610.md)) shows the CLIPScore half true of the
  conference version only: the journal version judges interactions by
  GPT-4V. The claim's body now says so; the statement does not, and
  changing it is the owner's.
---

# LEAD-tmp1qkm0: Restate the T2I-CompBench interaction-scoring claim for both versions of the benchmark

## Why

[CLAIM-097](../claims.d/CLAIM-097.md)'s statement reads: "T2I-CompBench is not purely object-centered: its non-spatial relation category already probes interactions, but scores them with CLIPScore and near human ceiling". Its own section "Since the journal version" says: "The 'scored by CLIPScore' half of this claim is true of the conference version only." In T2I-CompBench++ ([LIT-798](../literature.d/LIT-798.md)) the category is judged by GPT-4V, which matches human rankings better than CLIPScore (Kendall τ 0.48 against 0.25), with CLIPScore kept only as the best non-MLLM metric ([NOTE-610](../notes.d/NOTE-610.md)). Human scores on the category are still 0.95–0.99 for five of six models, so the near-ceiling half stands. Version 3 of the claim brings its body to this; the statement still says CLIPScore without qualification.

## What it would do

The owner restates the statement, for example: "T2I-CompBench is not purely object-centered: its non-spatial relation category already probes interactions, scored them with CLIPScore in the conference version and by GPT-4V in T2I-CompBench++, and sits near human ceiling under either". The ruling is written on the claim as a revision, with a history item, and the lead is then Done.

## Where it came from

The bearing sweep's owed list (scratch/studies/bearing-routes/owed.md), line B157 ([NOTE-610](../notes.d/NOTE-610.md)), worked under [ADR-tmpdjgbj](../decisions.d/ADR-tmpdjgbj.md) on 2026-12-22.
