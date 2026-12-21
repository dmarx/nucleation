---
number: 2062
status: Proposed
formerly:
- THEORY-tmp8cm7r
title: 'In-context few-shot gains grow with model size'
statement: >-
  Brown and colleagues show that in autoregressive language models from 125M
  to 175B parameters, each pretrained on 300B tokens, performance with task
  demonstrations given in the context and no weight update rises with the
  number of demonstrations and with model size, the gain over zero-shot
  growing with size, so that larger models reach a given accuracy with fewer
  in-context examples; they leave open whether this learns new tasks or
  recognizes tasks acquired in pretraining
version: 1
source:
- LIT-2859
tags:
- learning-theory
- representation-learning
date: '2026-11-19'
promote_when: >-
  A replication on another model family with fixed pretraining data finds
  that the number of in-context demonstrations needed to reach a fixed
  accuracy on held-out tasks falls with model size, and that the gap
  between zero- and few-shot widens with size.
corroborates:
- CLAIM-756
summary: >-
  From the reading of [LIT-2859](../literature.d/LIT-2859.md) in [NOTE-2160](../notes.d/NOTE-2160.md). The owner's
  suggestion for showing that pretraining makes later task acquisition
  cheap; it shows that across model sizes, not against no pretraining.
  In-context learning is learning of the model running in an episode
  (TERM-131, version 2). Proposed until its promote_when is met.
---
<!-- pattern-ok-file: retired-citations THEORY-2050, THEORY-2052, THEORY-614 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2062: In-context few-shot gains grow with model size

## The account

Pretrain transformers of increasing size on the same 300B tokens; give
each K demonstrations of a task in its context and no weight update.
Accuracy rises with K and with size, and faster with size than zero-shot
accuracy does, so larger models make more use of each demonstration: on
the plotted synthetic task, the examples needed to reach a level fall
with size. The inner loop is computation in activations over one
sequence; the authors call it in-context learning and leave open whether
it learns new tasks or recognizes tasks learned in pretraining, a
spectrum on which tasks differ.

## Evidence

Benchmarks and synthetic tasks across eight sizes, one run each. No model
without pretraining, no variation in pretraining length, no cost to a
threshold reported as a number.

## Parallels

- [THEORY-2050](THEORY-2050.md): that account is a from-scratch case at the de novo end of this paper's spectrum: in-context learning of functions not seen in training. A parallel (no page in the note).
- [THEORY-2052](THEORY-2052.md): a from-scratch case at the de novo end of the spectrum this paper leaves open, where an outer loop provably yields in-context learning of unseen functions. A parallel (no page in the note).
- [QUESTION-493](../questions.d/QUESTION-493.md): closed-book answers are read as knowledge absorbed in the parameters and few-shot gains on those tasks as adapting to format, so zero-shot performance understates what the system has: possession apart from accessibility, an analogy for the question's distinction, not evidence (no page in the note; [NOTE-2160](../notes.d/NOTE-2160.md)).
- [CLAIM-074](../claims.d/CLAIM-074.md): In the few-shot setting the context carries signal and the weights carry the interpreter, which changes only in pretraining.
- [CLAIM-697](../claims.d/CLAIM-697.md): Few-shot elicitation of a frozen model fits this resource-conditional disposition, with the number of demonstrations and the context window as operating budget.
- [THEORY-614](THEORY-614.md): a parallel. This account is a theory of the recognition end of the few-shot spectrum, with GPT-3's few-shot behaviour the phenomenon explained.
- [THEORY-169](THEORY-169.md): background for [TERM-131](../terms.d/TERM-131.md): in-context learning keeps no state beyond the sequence; on [THEORY-169](THEORY-169.md) conditioning and per-sequence weight updates differ in what is kept, not in kind, so retention is the test of whether it is learning.
