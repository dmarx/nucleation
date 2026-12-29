---
number: 1849
status: Proposed
formerly:
- CLAIM-tmp0znl1
title: 'A mismatch between the resolutions of two processes makes one the bottleneck of the other'
short_label: "Coarsest process binds"
statement: >-
  Where one of an organization's processes resolves more finely than
  another it feeds or is judged by (observation finer than
  representation, representation than evaluation, evaluation than
  transformation, or the reverse), the coarser process binds, and
  improving the finer one changes little; so adapting a component such as
  a tokenizer improves a system where that component is the binding
  constraint and not where the limitation lies elsewhere or is already
  compensated, which would explain why domain tokenizer adaptation helps
  in some studies and not in others
version: 1
role: thesis
warrant: empirical
defeated_if: >-
  Interventions that manipulate the tokenizer and the other candidate
  limits (model capacity, training budget, evaluation) separately, on
  one task family, showing that the gain from adapting the tokenizer
  does not depend on which component binds; or a domain-adaptation
  study in which the tokenizer is shown to be the binding constraint and
  adapting it does not help.
tags:
- representation-learning
- learning-theory
- novelty-unchecked
date: '2026-12-05'
line:
- learning-and-inquiry
- learned-structure
rests_on:
- CLAIM-1853
grounds:
- CASE-458
- CASE-457
- CASE-460
- CASE-459
- CASE-456
- CASE-461
summary: >-
  A9 §16 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), its table of "resolution bottlenecks" and its reading of
  the medical tokenization results; A calls the explanation "a
  hypothesis until tested through interventions that separately
  manipulate the relevant components". The wording is A's (ChatGPT, at
  A9 of the exchange "Universal Memory Schema Argument"); adopting it is
  the owner's call.
---

# CLAIM-1849: A mismatch between the resolutions of two processes makes one the bottleneck of the other

## The claim

A9 §16: "Consider an organization with a fine-grained observational
apparatus but a coarse evaluator. It can detect differences between
outcomes that it cannot evaluate." A tabulates six mismatches:

- "Observation exceeds representation": "Detectable distinctions are
  not economically retained".
- "Representation exceeds evaluation": "Available distinctions do not
  influence judgment".
- "Evaluation exceeds transformation": "Recognized improvements cannot
  be realized".
- "Transformation exceeds evaluation": "Achievable improvements cannot
  be reliably distinguished".
- "Operational capability exceeds developmental capability": "Present
  competence becomes difficult to adapt".
- "Development exceeds governance": "Organizational changes become
  difficult to contest or correct".

Applied to the medical tokenizer studies of the earlier turns: "The
tokenizer can be a representational bottleneck relative to the model's
potential transformational and learning capabilities. Adapting the
tokenizer can remove some of that bottleneck. The negative biomedical
results suggest cases where tokenization is not the binding constraint:
improving it does not improve the overall organization because the
relevant limitation lies elsewhere, or because the model already
compensates for it." And: "That explanation remains a hypothesis until
tested through interventions that separately manipulate the relevant
components."

## Status of the evidence

The empirical part is the reading of the tokenizer studies, which the
record holds as cases from the earlier turns of this exchange. No study
yet manipulates the components separately. The lead filed with this
claim ([LEAD-407](../leads.d/LEAD-407.md)) asks for that design. The claim rests on the
multidimensional reading of resolution ([CLAIM-1853](CLAIM-1853.md)). The six-row
table is a taxonomy and is not tested as such. The two rows on
development and governance go beyond what any study here touches.
