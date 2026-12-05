---
status: Proposed
promote_when: >-
  A reading of the work confirms that Jiménez Gutiérrez, Sun and Su
  state that biomedical language models pretrained with tokenizers that
  segment biomedical terms closer to their morphology do no better on
  named entity recognition and entity linking than with standard
  tokenizers. Whether the account is right is not asserted.
title: 'Biomedical language models do about as well with standard tokenization as with segmentation faithful to the morphology of biomedical terms'
statement: >-
  Jiménez Gutiérrez, Sun and Su find that pretraining biomedical
  language models with tokenizers that segment biomedical terms more
  faithfully to their morphology does not improve named entity
  recognition or entity linking over standard tokenizers, and read this
  as the models' ability to compose representations of biomedical
  entities from poorer segments.
version: 1
tags:
- representation-learning
date: '2026-12-05'
source:
- LIT-tmpyy7t6
summary: >-
  Jiménez Gutiérrez, Sun and Su, Biomedical language models are robust
  to sub-optimal tokenization (2023). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it
  carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmpyy7t6 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmp23qta: Biomedical language models do about as well with standard tokenization as with segmentation faithful to the morphology of biomedical terms

Jiménez Gutiérrez, Sun and Su (2023), Proceedings of the 22nd Workshop on Biomedical NLP and BioNLP Shared Tasks, 350-362; arXiv 2306.17649.

## The account, as expected

Jiménez Gutiérrez, Sun and Su find that pretraining biomedical language
models with tokenizers that segment biomedical terms more faithfully to
their morphology does not improve named entity recognition or entity
linking over standard tokenizers, and read this as the models' ability
to compose representations of biomedical entities from poorer segments.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

[CASE-tmpxg821](../cases.d/CASE-tmpxg821.md) reports the work as the exchange gave it, and
[CLAIM-tmp0znl1](../claims.d/CLAIM-tmp0znl1.md) grounds that case: its explanation of why tokenizer
adaptation helps in some studies and not others needs this null result,
so the claim rests on the account through the case, and the lead may add
this THEORY to the case's reported_in. It bears on [QUESTION-tmpn6qor](../questions.d/QUESTION-tmpn6qor.md): a
model that composes what a better segmentation would supply is doing in
its layers the work the tokenizer left undone, which is what that
question asks to measure. It qualifies [CLAIM-tmp3jbi6](../claims.d/CLAIM-tmp3jbi6.md): a segmentation's
linguistic adequacy is not its operational adequacy for the model.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The assistant's knowledge of the analysis
behind the explanation is thin; the reading should settle whether the
work shows that the models compose entity representations or only infers
it. The models are BERT-sized encoders and the tasks recognition and
linking; the null result does not extend to generation, to dense
out-of-vocabulary settings, or to vocabularies chosen for a downstream
objective, as in [CASE-tmp567bi](../cases.d/CASE-tmp567bi.md).
