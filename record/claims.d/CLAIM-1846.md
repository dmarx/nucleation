---
number: 1846
status: Proposed
formerly:
- CLAIM-tmp3jbi6
title: "No tokenizer is right for every workload: the owner's reading, the memory-schema thesis restated"
short_label: "No universal tokenizer"
statement: >-
  No universally optimal tokenizer exists, and this is the memory-schema
  thesis restated rather than a further result: a tokenizer is the schema by
  which a model's input is kept in primitives, so that the vocabulary fit
  for a model follows from the demands it must serve under its budget, as
  the schema fit for a memory follows from its user's demands
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A tokenizer fixed without reference to any workload shown to do as well,
  on the measures a workload sets, as tokenizers fitted to each workload,
  across workloads that differ, under a binding vocabulary budget; or a
  showing that a tokenizer is not a memory schema in the sense CLAIM-1611
  uses, so that the two theses can come apart (one hold and the other
  fail), which would leave the tokenizer thesis standing, if at all, on its
  own evidence and not as a restatement.
tags:
- representation-learning
- design-rationale
- learning-theory
date: '2026-12-05'
line:
- learned-structure
- record-as-apparatus
rests_on:
- CLAIM-1611
summary: >-
  The owner, U2 of the exchange "Universal Memory Schema Argument"
  (ChatGPT, 2026-12-05): "extend this to argue that, equivalently, no
  universally optimal tokenizer exists". Filed in the owner's voice as
  the owner's reading, an alternative to [CLAIM-1847](CLAIM-1847.md), A's reading,
  under which the two theses are instances of one principle rather than
  one thesis. No turn argues the equivalence: A2 gives only the direction
  that a tokenizer is a kind of memory schema, and calls its own result
  "an extension of Nucleation's thesis". Which reading to keep is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-278 — Proposed; the owner's memory thesis this restates, its construction and its route -->

# CLAIM-1846: No tokenizer is right for every workload: the owner's reading, the memory-schema thesis restated

## The claim

The owner, U2: "extend this to argue that, equivalently, no universally
optimal tokenizer exists". "This" is A1's account of the argument the
owner holds as [CLAIM-1611](CLAIM-1611.md): no memory schema is right for every user.

The owner's word is "equivalently": the tokenizer thesis is to come out
as the same thesis, not a neighbour of it.

## Alternatives

This entry and [CLAIM-1847](CLAIM-1847.md) are **alternative readings** of U2, filed
both, the owner to choose ([ADR-127](../decisions.d/ADR-127.md)):

- **This one (the owner's):** the tokenizer thesis is the memory-schema
  thesis restated; it rests on [CLAIM-1611](CLAIM-1611.md).
- **[CLAIM-1847](CLAIM-1847.md) (A's):** both theses are instances of one more general
  principle, which A2 §7 names; neither restates the other.

## What the exchange supplies, and what it does not

A2 opens with one direction of the equivalence: "a tokenizer is itself a
memory schema operating at the level of symbolic representation", and
"Both embody previously performed organizational work." [CASE-463](../cases.d/CASE-463.md)
runs A2 §1's construction, the token-count analogue of [CASE-439](../cases.d/CASE-439.md).

What no turn supplies:

- **The converse direction.** That a memory schema is a tokenizer is not
  argued, so "equivalently" is asserted, not shown. A2 itself ends: "That
  is an extension of Nucleation's thesis, rather than a claim that the
  original manuscript already establishes these results about
  tokenization."
- **The mapping's conditions.** [ARG-278](../arguments.d/ARG-278.md)'s critical question 1 asks
  whether a memory schema is an observation map for a policy that also
  has its context and weights; the tokenizer analogue (a model also has
  its embeddings and layers, which recompose what the vocabulary splits)
  is not asked.
- **The developmental part.** [CLAIM-1611](CLAIM-1611.md)'s fourth part, that the schema
  should evolve with the user, maps to retokenizing as capabilities
  grow, which A2 §6 says "is not costless" and no turn shows pays.

The memory-side thesis is itself Proposed and its route, [ARG-278](../arguments.d/ARG-278.md), has
an admitted gap at step 2, so this reading inherits both.
