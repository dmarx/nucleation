---
number: 581
status: Open
formerly:
- QUESTION-tmpl5gu2
title: "Does supplying a composite as a primitive erode a system's capacity to compose it, as supplied work erodes learned capacity?"
short_label: "Primitives erode skill?"
version: 1
tags:
- representation-learning
- learning-theory
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
summary: >-
  Raised in the assistant's voice from the exchange "Universal Memory
  Schema Argument" (ChatGPT, 2026-12-05), where A5 §5 holds that adapting a
  system's primitives can substitute for parametric learning (filed in
  this batch) and counts no cost of that substitution to what the system
  can still learn. [CLAIM-602](../claims.d/CLAIM-602.md) (Active) says supply that does an
  organization's work first lowers the capacity that doing the work would
  keep. An answer says whether, and under what order of supply and
  learning, a primitive supplied for a composite lowers the system's
  ability to compose that composite or its relatives. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

# QUESTION-581: Does supplying a composite as a primitive erode a system's capacity to compose it, as supplied work erodes learned capacity?

## Why it is a question

A5 §5 of the exchange "Universal Memory Schema Argument": "An intelligent
system can adapt through changes to its parameters. It can also adapt
through changes to the representational primitives over which its
parameters operate. These mechanisms are partially substitutable and
partially complementary." The substitution claim filed from it counts what
a new primitive saves. It does not count what the system stops learning
because the primitive does the work.

[CLAIM-602](../claims.d/CLAIM-602.md) (Active) says that where capacity is learned by doing the work
and decays with disuse, supply that does the work first lowers the
capacity kept, while supply covering only what cannot yet be done leaves
learning untouched; the order decides. A dedicated token for a domain term
is supply of that kind: the model no longer composes the term from
subwords. If [CLAIM-602](../claims.d/CLAIM-602.md) carries over, a primitive supplied before the
composition is learned should leave the system worse at composing related
terms it was not given, and one supplied after should not. A5 §6's own
table ("Composition already generalizes across tasks | Consolidation may
reduce useful flexibility") points the same way without the order.

It is open because nothing A cites tests it. The robust-tokenization study
(filed in this batch as a reported case) shows a model that composes
biomedical terms well enough that better segmentation adds nothing; it
does not show what supplying the terms would have cost.

An answer: a comparison, for one architecture, of composition on held-out
terms of the same family after primitives were supplied before training
against after, with the supplied set's size controlled. [QUESTION-551](QUESTION-551.md) asks
whether [CLAIM-602](../claims.d/CLAIM-602.md)'s account overcounts such losses when what the system can
do rises; that bears on how an answer should be scored.
