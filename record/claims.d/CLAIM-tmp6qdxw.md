---
status: Proposed
title: 'Reorganizing representational primitives can substitute for other resources of adaptation'
statement: >-
  Under some conditions, acquiring or reorganizing the primitives a system
  reads, such as a language model's vocabulary, reduces the parametric
  learning, task-specific data or computation it needs to acquire a
  capability; the two routes of adaptation, through primitives and through
  parameters, are partly substitutable, at no general rate, so how much a
  system must learn does not fix where that learning should be embodied
version: 1
role: thesis
warrant: empirical
defeated_if: >-
  Studies of vocabulary or schema adaptation in which, once the parameters
  and initializations added with the new primitives are matched by an
  equal addition without reorganization, no reduction remains in the data,
  training or computation needed to reach a fixed capability; so that the
  reported gains are the added parameters or the knowledge in the
  initialization and not the reorganization. Not defeated by a domain
  where adaptation of primitives gives nothing (the claim says "under some
  conditions"), nor by the absence of a general exchange rate.
tags:
- representation-learning
- learning-theory
- linguistics
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
rests_on:
- CLAIM-761
grounds:
- CASE-tmp1meve
- CASE-tmplu66e
- CASE-tmpbhs6f
- CASE-tmp567bi
bears_on:
- QUESTION-tmpl5gu2
summary: >-
  A5 §§4-5 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), A's "Proposition 3 — Substitution of organizational work",
  drawn from the medical tokenizer studies A4 found when the owner, at U4,
  recalled a medical-domain paper showing "significant benefits for task
  adaptation when the tokenizer was adapted to the problem domain".
  [CLAIM-761](CLAIM-761.md) holds that stored work changes what is feasible within a
  budget; this claim adds the empirical form for a learner's primitives,
  with parameters as the other route. The figures under it are A's report
  of unread works. The wording is A's (ChatGPT, at A5 of the exchange
  "Universal Memory Schema Argument"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1637 CLAIM-1720 — Proposed; neighbours on adaptation with the model fixed -->

# CLAIM-tmp6qdxw: Reorganizing representational primitives can substitute for other resources of adaptation

## The claim

A5 §5: "An intelligent system can adapt through changes to its parameters.
It can also adapt through changes to the representational primitives over
which its parameters operate. These mechanisms are partially substitutable
and partially complementary." Then: "**Proposition 3 — Substitution of
organizational work.** Under some conditions, the acquisition or
reorganization of representational primitives can reduce the parametric
learning, task-specific data or computational resources required to
acquire a capability." And its limit: "The empirical studies establish
instances of this proposition. They do not establish a universal
substitution rate, nor that tokenizer revision can operate independently of
embedding initialization and subsequent model adaptation." Hence "where
the work of learning should be embodied within its organization".

## The evidence, as A reports it

- For computation: [CASE-tmp1meve](../cases.d/CASE-tmp1meve.md), over 85% of domain-adaptive
  pretraining's benefit recovered by adding domain tokens, on wall-clock
  time across unlike hardware.
- For data: [CASE-tmplu66e](../cases.d/CASE-tmplu66e.md) (a discrepancy in A's account between replacing
  and extending the vocabulary) and [CASE-tmpbhs6f](../cases.d/CASE-tmpbhs6f.md) (relocated, not removed,
  learning, on A's own caveat).
- For task-time adaptation: [CASE-tmp567bi](../cases.d/CASE-tmp567bi.md).
- The limit: [CASE-tmpxg821](../cases.d/CASE-tmpxg821.md), where better segmentation of biomedical terms
  bought nothing.

## Where the record stands

[CLAIM-761](CLAIM-761.md) (Active) says a stabilized constraint can be stored work that
makes activities feasible within a fixed budget; this claim needs it, and
is its learner-side, empirical instance with parameters as the competing
route. [CLAIM-1637](CLAIM-1637.md) (the apparatus moves the joint frontier with the model
fixed) and [CLAIM-1720](CLAIM-1720.md) (development without changing weights) are its
neighbours for an apparatus outside the model. Tokenizer adaptation is not
that: it adds embeddings, so the model changes too.

## Gaps

Filled in the assistant's voice. None of the reported studies measures the
resources on one scale: one compares wall-clock time on CPUs and TPUs,
others compare accuracy at fixed data. "Partially complementary" is
asserted, and no study A cites shows complementarity. And [CLAIM-602](CLAIM-602.md)
(Active) gives a reason to expect a cost the claim does not count: supply
that does work first can erode the capacity that doing it would build. That
is asked in [QUESTION-tmpl5gu2](../questions.d/QUESTION-tmpl5gu2.md). The wording of this section is the
assistant's (Claude, in this session); adopting it is the owner's call.
