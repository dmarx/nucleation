---
number: 1740
status: Proposed
formerly:
- CLAIM-tmpb7126
title: 'A governed record should compile the recurring regulatory operation, not the assumption that executing it settles the question that motivated it'
short_label: "Automated isn't settled"
statement: >-
  A maintained constraint is stored work (CLAIM-761): a mechanism that
  repeats a recurring regulatory operation replaces part of the work the
  original discrepancy demanded, but not the judgment it called for, so a
  mechanism can ensure that a promotion condition is present without
  determining whether it is adequate or met, and a governed record should
  compile the operation without treating its execution as settling the
  question that motivated it
role: thesis
warrant: interpretive
defeated_if: >-
  Cases where compiling the operation reliably did settle the motivating
  question, so that a mechanism's passing is good evidence the judgment
  was made well; or evidence that separating the two costs more than it
  saves.
version: 1
tags:
- design-rationale
- epistemology
date: '2026-12-04'
line:
- record-as-apparatus
- self-correction
rests_on:
- CLAIM-761
summary: >-
  A's, from §5 of the turn on motivated changes to a Luria configuration,
  put as a principle for Luria's design. The wording is A's; adopting it
  is the owner's call.
---

# CLAIM-1740: A governed record should compile the recurring regulatory operation, not the assumption that executing it settles the question that motivated it

## A's sequence

Deliberation recognizes a demand. A convention retains a resolution. An
enacted mechanism repeats the regulatory work. Configuration declares the
constraint. Not every judgment admits mechanical implementation.

## Notes

- Luria's `required_when`, from Luria's own decisions, is A's example. A
  Proposed claim can be required to carry a promotion condition, but no
  mechanism can tell whether the condition is adequate or has been met.
- In the governing-rules language of [CLAIM-1451](CLAIM-1451.md), a lint finding is
  produced, but producing a finding is not producing a correction
  ([LEAD-353](../leads.d/LEAD-353.md)).
- This is a candidate design principle. Adopting it as a DP is the owner's
  call.

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md)) splits the work in
the same place. Its resolver pass "can" settle what "doesn’t rely on state
that’s only available at runtime" (a `return` outside a function, a
`super` without a superclass); what depends on runtime values is checked
when it runs. And its compiled shortcuts settle nothing by running: clox
compiles `a <= b` as `!(a > b)`, which runs correctly in ordinary use and
is wrong for NaN, a case the author names and sets aside. A parallel by
analogy, not evidence for a claim about records.
