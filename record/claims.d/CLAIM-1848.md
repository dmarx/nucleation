---
number: 1848
status: Proposed
formerly:
- CLAIM-tmpprsug
title: 'Minimizing token count does not maximize downstream performance'
statement: >-
  The tokenization of a corpus with the fewest tokens is not in general the
  one under which a language model trained on it performs best downstream:
  over models trained with tokenizers that differ in how far they compress,
  compression does not reliably predict downstream performance, so token
  count is one objective for a tokenizer and not a measure of its adequacy
  to the model's tasks
version: 1
role: thesis
warrant: empirical
defeated_if: >-
  Controlled comparisons, models of matched size and training budget that
  differ only in their tokenizer, in which downstream performance is
  monotone in compression (fewer tokens for the corpus, better scores) across
  the tasks measured, so that minimizing token count is the downstream
  optimum after all; or a reading of the cited studies finding that they do
  not hold the model and training budget fixed, so that their divergence is
  a confound and not a finding.
tags:
- representation-learning
- learning-theory
- information-theory
date: '2026-12-05'
line:
- learned-structure
complements:
- CLAIM-1845
grounds:
- LIT-3607
- LIT-3614
- THEORY-2519
- THEORY-2531
summary: >-
  A3 §1 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), reporting Schmidt et al. (EMNLP 2024) and Zouhar et al.
  (ACL 2023), with A2 §5's "Compression is one possible objective for
  tokenization. It is not an objective-free measure of representational
  adequacy." A's reports and figures are unverified; neither work is yet
  held, and the grounds wait on their registration. The wording is A's
  (ChatGPT, at A3 of the exchange "Universal Memory Schema Argument");
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-439 — Proposed; the memory construction cited by contrast -->

# CLAIM-1848: Minimizing token count does not maximize downstream performance

## The claim

A3 §1 reports Schmidt et al., "Tokenization Is More Than Compression"
(EMNLP 2024): "The authors introduce PathPiece, which finds a
minimum-token segmentation for a given vocabulary, and train 64 language
models ranging from 350 million to 2.4 billion parameters. Minimizing token
count does not reliably maximize downstream performance."

It reports Zouhar et al., "Tokenization and the Noiseless Channel" (ACL
2023): "They argue that excessively frequent and excessively infrequent
tokens can both be problematic", with reported correlations with machine
translation BLEU of +0.82 for Rényi efficiency and −0.30 for compressed
length.

A2 §5 states the general point: "the frequency with which a sequence
occurs is not necessarily equivalent to the value of making that sequence
a computational primitive", and "Compression is one possible objective
for tokenization. It is not an objective-free measure of representational
adequacy."

## What it rests on, and what is unverified

- **The studies are A's reports.** Neither paper is held; the 64 models,
  the size range and the two correlations are A's figures, to be checked
  at reading. Until then the claim's evidence is a citation, the weakest
  footing.
- **Zouhar's correlations are against one metric (BLEU) on one task
  family (translation)**, and a negative correlation of −0.30 says that
  compressing more went with somewhat worse BLEU in their set, not that
  compression never helps.
- **What it does not claim.** Not that frequency is irrelevant, and not
  A2 §5's domain table (morphemes, syntactic constructs, sequence motifs,
  user terminology as "potentially valuable" primitives), which A gives
  without evidence and which is not filed.
- **Neighbour.** [CLAIM-348](CLAIM-348.md) (Active) holds in general that no
  coarse-graining is adequate because it preserves a performance measure;
  this is a counterpart for one measure of one representation. No
  relation is written: [CLAIM-348](CLAIM-348.md) is about what a coarse-graining merges
  that members' claims must distinguish, and a lossless tokenization
  merges nothing. The constructions [CASE-439](../cases.d/CASE-439.md) and [CASE-463](../cases.d/CASE-463.md)
  optimize token count or retention error directly, and so do not bear on
  this claim.
