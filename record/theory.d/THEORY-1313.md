---
number: 1313
status: Active
formerly:
- THEORY-tmp6nup8
title: 'Persona-vector shifts predict finetuned traits'
short_label: "Finetuned persona shifts"
statement: >-
  In two 7–8B chat models, the shift that finetuning induces along a
  difference-of-means persona vector correlates with how strongly the
  finetuned model then expresses that trait, r = 0.76–0.97 across synthetic
  datasets for evil, sycophancy and hallucination, above cross-trait
  baselines of 0.34–0.86; the last-prompt-token projection predicts a
  response's trait at r = 0.75–0.83 overall but mainly by telling prompt
  types apart
version: 2
history:
- version: 2
  date: '2026-11-14'
  note: >-
    Corroborates CLAIM-543, from the reading review of 2026-11-14 (by
    topic, part B). The claim's note of 2026-11-03 cites this work's
    cross-trait finding as an instance: "Persona Vectors' cross-trait
    entanglement is undirected statistical dependence, H2a, not
    organization". This reading holds that finding (cross-trait
    r = 0.34–0.86; negative traits and humor shift together). No other
    change.
tags:
- representation-learning
- self
date: '2026-11-03'
source:
- LIT-1998
summary: >-
  Chen et al. (2025), [LIT-1998](../literature.d/LIT-1998.md), read in [NOTE-1524](../notes.d/NOTE-1524.md) (main text in
  full, appendices C.2, G.2 and M). Active as the reported measurements,
  with their sizes and scope: two models, three main traits, synthetic
  datasets and an LLM judge. It does not say that persona vectors are the
  mechanism of persona change, which the authors leave open, or that the
  method finds personas it was not told to look for.
corroborates:
- CLAIM-543
---

# THEORY-1313: Persona-vector shifts predict finetuned traits

## Source

Chen, Arditi, Sleight, Evans and Lindsey (2025), [LIT-1998](../literature.d/LIT-1998.md),
arXiv:2507.21509v3; read in [NOTE-1524](../notes.d/NOTE-1524.md).

## What was actually shown

**Finetuning shift** (§4.2, Figure 6). For each finetuned model, the mean
last-prompt-token activation change from the base model, projected on the
unit persona vector, against the judge's post-finetuning trait score:
r = 0.76–0.97 over the datasets of Figure 5, for Qwen2.5-7B-Instruct and
Llama-3.1-8B-Instruct. Cross-trait correlations are r = 0.34–0.86 (footnote
6, Appendix G.2), so the vectors are specific but not cleanly so; negative
traits and humor shift together.

**Prompt-time projection** (§3.3, Appendix C.2). Overall r = 0.747
(evil), 0.798 (sycophancy), 0.830 (hallucination) under system-prompt
interpolation; within a condition 0.511, 0.669, 0.245. The authors: the
correlation arises "primarily from distinguishing between different prompt
types", and persona vectors "may be less reliable for more subtle behavioral
changes" (p. 5).

The finetuning correlation could have failed: emergent-misalignment
datasets that contain no trait expression could have moved behaviour
without moving the vector. In the reported data they did not.

## What this does not say

- That the vector is the trait's mechanism: penalizing movement along it
  during training fails, suspected because the trait is re-encoded in other
  directions (p. 9).
- That it holds at other scales or in models that refuse the eliciting
  prompts (§8).
- That a persona vector is a component of a persona distribution: the paper
  fits no distribution over personas.

## Note of 2026-11-27: a limit on reach


In Gupta, Liu and Zou's steering comparison ([NOTE-2425](../notes.d/NOTE-2425.md)), contrastive activation addition, the difference-of-means method behind persona vectors, gives +0.05 F1 against extraneous load. Directions that predict a trait need not be directions that relieve a load.

## Note of 2026-12-08: Vennemeyer et al. (2025), read

<!-- pattern-ok: retired-citations THEORY-2588 — not in force; cited as weighed by the lead's run of 2026-12-08 -->
A qualification ([THEORY-2588](THEORY-2588.md), [NOTE-2510](../notes.d/NOTE-2510.md)). The persona work treats sycophancy as one trait direction. Vennemeyer and colleagues find at least two, agreement against knowledge and praise, nearly orthogonal and separately steerable. They explain why one coarse vector still steers both: a difference-in-means direction overlaps every admissible encoding of the concepts in its labels (citing Belrose 2023). So "the sycophancy direction" is better read as a mixture, and a finetune that moves it may move one kind more than another. The wording is the assistant's (Claude, in this session).
