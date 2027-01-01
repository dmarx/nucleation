---
number: 2396
status: Proposed
formerly:
- THEORY-tmpdieea
promote_when: >-
  A reading of the work confirms that Christiano, Shlegeris and Amodei state
  that a human who decomposes a question and delegates its parts to copies
  of the current model forms a stronger overseer, and that training the
  model to imitate it and repeating the step (iterated amplification) builds
  a training signal for tasks no human could evaluate directly. Whether the
  account is right is not asserted.
title: 'Amplifying a human with copies of the model builds a training signal for tasks the human cannot evaluate'
short_label: "Amplified human overseer"
statement: >-
  Christiano, Shlegeris and Amodei propose iterated amplification: a human
  who answers a hard question by decomposing it and delegating the
  subquestions to copies of the current model forms an amplified overseer
  stronger than either alone, the model is trained to imitate that overseer,
  and repeating the step builds a training signal for tasks whose answers no
  human could evaluate directly, without any external reward for them; they
  demonstrate it on algorithmic tasks where a decomposition is known
version: 1
tags:
- learning-theory
- epistemology
date: '2026-12-02'
source:
- LIT-3373
bears_on:
- QUESTION-571
summary: >-
  Christiano, Shlegeris and Amodei, Supervising strong learners by
  amplifying weak experts (2018). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-02 ("and
  yes, go ahead and write expected readings where they're still needed"). It
  is stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner, 2026-12-02).
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1393 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2396: Amplifying a human with copies of the model builds a training signal for tasks the human cannot evaluate

Paul Christiano, Buck Shlegeris and Dario Amodei, "Supervising strong
learners by amplifying weak experts", arXiv 1810.08575, 2018, [LIT-3373](../literature.d/LIT-3373.md).

## The account, as expected

The authors address tasks for which neither a reward function nor a human
able to judge the answer is available. A human with access to several copies
of the current model can answer harder questions than either can, by
splitting a question into subquestions, passing them to the copies and
combining their answers; this is the amplified overseer. The model is then
trained to imitate the amplified overseer's answers, which makes it
stronger, and the step is iterated, so the overseer's competence grows with
the model's. They test the scheme on algorithmic problems, such as graph and
arithmetic tasks, where a decomposition is available, and find that it
learns them without a direct training signal for the full task.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

In the terms of [CLAIM-1393](../claims.d/CLAIM-1393.md) (a bounded evaluator reads cheap signals, and
what is optimized against them learns the signals), amplification is a
proposal for its first remedy, raising the evaluator's capacity to check,
built so that the evaluator's capacity grows with the optimizer's.
[CLAIM-1393](../claims.d/CLAIM-1393.md) says the gap widens as the optimizer's capacity grows against the
evaluator's; amplification is designed to keep the two in step. The record
has no entry on whether it does, so this filing opens [QUESTION-571](../questions.d/QUESTION-571.md),
which this account bears on.

It is part of the discourse the outline's Chapter 1 step 6 surveys ([LEAD-343](../leads.d/LEAD-343.md)) and of scalable oversight beside debate ([THEORY-2411](THEORY-2411.md)).

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The experiments are on tasks with a known
decomposition; whether hard questions decompose so, and whether errors
compound across the levels of delegation, are well-known open objections to
the scheme, and the paper does not settle them.
