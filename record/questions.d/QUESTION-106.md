---
number: 106
status: Open
formerly:
- QUESTION-tmpgjibj
title: Can a textual instruction, a retrieved structured record and an activation
  intervention preserve the same pragmatic obligations across context shifts, judged
  on the decisions that matter and not on outputs or embeddings?
short_label: "Prompt same as steering?"
version: 2
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): refines QUESTION-002, as proposed in the black-sheep sections
    of the line summaries, rechecked and checked against ADR-085. No
    other change.
tags:
- pragmatics
- representation-learning
date: '2026-10-15'
line: pragmatic-transport
refines:
- QUESTION-002
summary: >-
  A3's question C. It asks [CLAIM-050](../claims.d/CLAIM-050.md)'s question of three conditioning mechanisms
  instead of two renderings. Its example obligation is the record's own: describing
  a rejected claim without endorsing it.
---
<!-- pattern-ok-file: retired-citations CLAIM-029 — Proposed; open claims and accounts cited as open, nothing here rests on their being settled -->

# QUESTION-106: Can a textual instruction, a retrieved structured record and an activation intervention preserve the same pragmatic obligations across context shifts, judged on the decisions that matter and not on outputs or embeddings?

## Why it is a question

A3: "Can an activation intervention reproduce the task-relative
behavioral constraints induced by a textual instruction across context
shifts and conflicting instructions? For example, can either intervention
reliably preserve the distinction between describing a rejected claim and
endorsing it?" Evaluation is over task-relevant decisions, as [CLAIM-050](../claims.d/CLAIM-050.md)
requires, "not merely output embeddings or token distributions".

[CLAIM-029](../claims.d/CLAIM-029.md) treats a model's response to a context as a parameterized
pragmatic frame. A3 separated three observations its defeater runs
together: a prompt changes the output, a prompt changes an internal
representation, two interventions induce equivalent pragmatic behaviour
over a family of contexts (see the note of 2026-10-15 on [CLAIM-029](../claims.d/CLAIM-029.md)). This
question asks the third directly.

A3's counter goes with it: "Behavioral equivalence cannot establish
mechanistic equivalence." The steering papers A1 and A3 cite are machine
learning and belong to the anthology. None is registered here.
