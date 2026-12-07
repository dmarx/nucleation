---
number: 665
status: Active
formerly:
- CLAIM-tmpbszhs
title: 'On routine tasks governance only adds cost'
statement: >-
  On routine tasks, where no schema change is warranted, explicit change
  governance adds cost and no benefit: it raises neither justified
  correction nor the quality of source verification, provenance or review
version: 2
history:
- version: 1
  date: '2026-11-12'
  note: >-
    Split from CLAIM-667 at the owner's review of #484 on 2026-11-12:
    "I'd separate the two into independently testable predictions, or at
    least make the routine-task prediction a secondary expectation rather
    than a defining part of the principal claim." Version 1 of
    CLAIM-667 carried it as a clause and as a defeater. Filed as a
    secondary prediction; it does not rest on CLAIM-667, which the
    owner says it does not follow from, and CLAIM-667 does not rest on
    it. Its scope takes in the benefits the owner named, so that a result
    showing them defeats this claim and only this one.
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it. Its
    untested defeater is carried by LEAD-085, at the owner's ruling:
    "promote them and move the untested defeaters into LEADs".
role: thesis
warrant: empirical
defeated_if: >-
  In a study that holds evidence, models, tools and budget fixed and runs
  tasks on which no schema change is warranted, with informal or explicit
  change governance, the governed arm completes more justified corrections,
  or verifies sources better, keeps provenance more completely or
  accurately, or reviews contributions better (more errors caught, fewer
  false flags), by more than its added cost would buy elsewhere. Such a
  result defeats this claim and leaves CLAIM-667, which is about the
  interaction on tasks whose categories are inadequate, untouched. Not
  defeated by the governed arm scoring better on compliance with the
  governance procedure itself, which is what governance consists of, not a
  benefit of it.
tags:
- design-rationale
- databases
- epistemology
date: '2026-11-12'
line:
- record-as-apparatus
works:
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
bears_on:
- QUESTION-458
summary: >-
  A secondary prediction of A45 §3, from the exchange "luria experiment
  design" (2026-11-10), split from [CLAIM-667](CLAIM-667.md) at the owner's review of
  [#484](https://github.com/dmarx/nucleation/issues/484) on 2026-11-12. [CLAIM-667](CLAIM-667.md) is the central hypothesis, that
  governance raises the value of modifiability where inherited categories
  are inadequate; this claim is what A expected of governance where they
  are adequate. Neither follows from the other. The wording is A's,
  widened by the owner's review to the benefits governance might bring
  without a schema change; adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-667 CASE-253 — filed from the exchange "luria experiment design", Proposed or Open -->

# CLAIM-665: On routine tasks governance only adds cost

## The claim

A45 §3 of the exchange "luria experiment design"
(https://chatgpt.com/share/6af35bfc-35f8-83e9-a63d-d594703eabda), after its
central prediction: on routine tasks, where no schema change is warranted,
governance adds review cost without adding correction. [CLAIM-667](CLAIM-667.md) held
this as a second clause and as one of its defeaters until the owner's
review of [#484](https://github.com/dmarx/nucleation/issues/484) separated it. The two are tested apart: [CLAIM-667](CLAIM-667.md) by
the interaction on misfit tasks, this claim by the governed and ungoverned
arms on routine tasks, both within [CASE-253](../cases.d/CASE-253.md), whose task distribution
already includes "cases where the correct action is **no schema change**"
(A29).

The owner's reason for the split states this claim's rival: "Governance
could improve source verification, provenance, or review quality even when
no schema change is needed." The claim says it does not, or not by more
than it costs. Stated so, a result for the rival defeats this claim
without touching the interaction.

## What it does not say

- Not that governance is useless. Its value on misfit tasks is
  [CLAIM-667](CLAIM-667.md)'s question; this claim is about tasks that need no schema
  change.
- Not that the result here bears on [CLAIM-667](CLAIM-667.md). A benefit of governance
  that does not depend on modifiability adds to the fixed and the
  modifiable arms alike and cancels in that claim's interaction.
- Not that governance should be dropped where categories fit. A cost with
  no benefit on routine tasks could still be worth paying for its value on
  the rest, if a collective cannot tell in advance which tasks are which.

## Note of 2026-11-18: what holds it back

An empirical prediction with no evidence in the record. The study that would
test it is [CASE-253](../cases.d/CASE-253.md)'s secondary estimand on tasks where no schema change is
warranted, a proposed design that has not been run.
