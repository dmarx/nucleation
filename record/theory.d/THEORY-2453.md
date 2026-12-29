---
number: 2453
status: Proposed
formerly:
- THEORY-tmpo073b
promote_when: >-
  A reading of the work confirms that Todd and colleagues find that a few
  attention heads carry a compact task representation from in-context
  demonstrations which, added to other contexts, makes the model perform
  the task. Whether the account is right is not asserted.
title: 'A small set of attention heads carries a compact vector of an in-context task that, added to other contexts, triggers the task'
short_label: "Vectors trigger LM tasks"
statement: >-
  Todd and colleagues find that when a language model performs a task from
  few-shot demonstrations, a small number of attention heads transport a
  compact representation of the task, a function vector, which, summed
  from those heads' mean outputs and added to the residual stream of a
  different context, including zero-shot and natural-text contexts, causes
  the model to perform the task
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-04'
source:
- LIT-3504
summary: >-
  Todd et al., function vectors (2024). The account the record expects to
  draw from the work, attributed at the owner's direction of 2026-12-04
  ("file anticipated readings from here forward. register the LITs
  deferred."). It is stated from the assistant's prior knowledge of the
  work. The work is unread, so the statement is unverified until read, and
  the record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1748 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2453: A small set of attention heads carries a compact vector of an in-context task that, added to other contexts, triggers the task

Todd et al., function vectors (2024).

## The account, as expected

Todd and colleagues find that when a language model performs a task from few-shot demonstrations, a small number of attention heads transport a compact representation of the task, a function vector, which, summed from those heads' mean outputs and added to the residual stream of a different context, including zero-shot and natural-text contexts, causes the model to perform the task.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is the record's handle on what a context has taught a model, apart from what the model can report of it. That makes three questions separable: what task information is acquired, which processes can use it ([QUESTION-370](../questions.d/QUESTION-370.md), [LEAD-290](../leads.d/LEAD-290.md), [THEORY-865](THEORY-865.md)), and how having it changes later learning ([CLAIM-1748](../claims.d/CLAIM-1748.md)). A says function vectors and the J-space may overlap, which is not established. [LIT-942](../literature.d/LIT-942.md) is held on whether prompting methods share a task representation.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. A function vector shows task information can be moved and triggered, not that its presence changes how later demonstrations are learned.
