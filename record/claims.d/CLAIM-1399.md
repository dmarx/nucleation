---
number: 1399
status: Proposed
formerly:
- CLAIM-tmpejuha
title: 'Optimizing content for a language-model reader is reflexive control of the evaluator from outside'
short_label: "SEO for LLMs is control"
statement: >-
  When the reader of the web is a language model that retrieves and
  composes answers, optimizing content for it is no longer manufacturing
  features a fixed rule reads but supplying an evaluating model with the
  grounds from which it reaches the answer the publisher wants, which is
  reflexive control of the evaluator exercised from outside; it inherits
  the evaluator's weaknesses, its attention to fluent and confident text
  among them, and it shifts what the retrieved web consists of, as LLM-written
  search-optimized documents already crowd out human sources while answer
  accuracy stays level
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that optimizing content for language-model answers works only
  through the retrieval features a fixed rule reads, so that nothing about
  the model's own evaluation is exploited; or that LLM-optimized documents
  gain no exposure beyond their share once quality is controlled.
tags:
- search-and-ranking
- learning-theory
- economics
date: '2026-11-27'
line:
- learned-structure
- gamed-evaluators
answers:
- QUESTION-549
rests_on:
- CLAIM-1438
- CLAIM-1381
grounds:
- THEORY-1656
summary: >-
  Filed at the owner's "SEO as a strategic game" (2026-11-27). It carries
  [CLAIM-1438](CLAIM-1438.md) (sycophancy as reflexive control of the evaluator) from
  training to deployment, with publishers as the controllers, and uses
  [THEORY-1656](../theory.d/THEORY-1656.md) (Yu, Kim and Kim: LLM-written, search-optimized documents
  take over 80% of top results at 67% of the pool). The name "generative
  engine optimization" for this practice is the assistant's recollection.
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1438, CLAIM-1381, THEORY-1656 — Proposed, Open or new; the claims it rests on, the account it uses, the question, and the claim on felt rightness -->

# CLAIM-1399: Optimizing content for a language-model reader is reflexive control of the evaluator from outside

## The claim

A ranked list is read by a rule. An answer composed by a language model is
read, in effect, by a judge: the model weighs what it retrieved and decides
what to say. Optimizing content for that judge, sometimes called generative
engine optimization, is [CLAIM-1438](CLAIM-1438.md)'s reflexive control of the evaluator.
Here the controllers are publishers outside the model rather than the
model's own training. The content supplies the grounds from which the model
reaches the answer the publisher wants.

It inherits the evaluator's weaknesses. A model trained on approval
favours fluent, confident, agreeable text ([CLAIM-1374](CLAIM-1374.md)'s felt rightness,
learned), so content written that way is preferred whatever its warrant. The
extreme case is text addressed to the model as instructions, which is the
evaluator's constitutional capture.

[THEORY-1656](../theory.d/THEORY-1656.md) shows the shift in what the web consists of. When LLM-written,
search-optimized documents enter a retrieval pool, they take more than their
share of top results (over 80% exposure at 67% of the pool) while answer
accuracy stays level. The correlate is crowding out the source. Accuracy
holds for now because the documents are derived from the sources they
displace.

## What it predicts

Accuracy holding level is not the stable state. Once the displaced sources
stop being written, the documents derived from them have nothing to derive
from. That is the record's model-collapse results ([THEORY-1269](../theory.d/THEORY-1269.md), [THEORY-289](../theory.d/THEORY-289.md))
at the scale of the web.

## What it does not say

That every optimization for a model reader is manipulation. Making content
easier for a model to read correctly is [CLAIM-1381](CLAIM-1381.md)'s evidence, not its
counterfeit.
