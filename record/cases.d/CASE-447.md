---
number: 447
status: Active
formerly:
- CASE-tmprgul5
title: 'Instruction, reason, reconsideration condition'
statement: >-
  Three handovers of one restriction: "Do not enable retries" gives a
  practical instruction; "Retries can produce duplicate transactions"
  gives knowledge of the reason; adding that the endpoint is
  non-idempotent and the restriction can be reconsidered once idempotency
  is implemented gives the successor the means to recognize when the
  inherited judgment should be revised, which neither of the first two
  fully gives
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: thought-experiment
tags:
- epistemology
- design-rationale
- software-engineering
date: '2026-12-02'
line:
- records-of-inquiry
illustrates:
- CLAIM-1672
draws_on:
- THEORY-2336
summary: >-
  A7 §VI of the exchange "Philosophical Discourse on Care Transfer"
  (ChatGPT, 2026-12-02), applying Hills's distinction between knowing that
  a judgment is correct and understanding its grounds to professional
  handover, with a qualification A draws from Hardwig. The wording is A's
  (ChatGPT, at A7 of the exchange "Philosophical Discourse on Care
  Transfer"); adopting it is the owner's call.
---

# CASE-447: Instruction, reason, reconsideration condition

## The case

A7 §VI: "Imagine three increasingly adequate handovers". "Do not enable
retries." gives "A practical instruction"; "Retries can produce duplicate
transactions." gives "Knowledge of the reason"; "Retries duplicate
transactions because this endpoint is non-idempotent; this restriction can
be reconsidered once idempotency is implemented." gives "Resources for
independent practical judgment". "The third furnishes something that the
first two do not fully provide: a capacity to recognize when the inherited
judgment remains appropriate and when it should be revised."

A draws the object of the duty from it: "neither information nor
knowledge alone. It is the preservation of the recipient's capacity for
reason-responsive action." A4 and A5 had said as much ("the capacity for
subsequent reason-responsive judgment", "the capacity for informed
revision"); the gradient is what A7 adds.

## The qualification

"We cannot require every engineer to acquire first-hand understanding of
every decision upon which they depend." "The appropriate norm is therefore
not complete independent understanding, but understanding proportionate
to the recipient's responsibilities." "Justificatory stewardship must
enable responsible dependence, not attempt to eliminate dependence
altogether." No measure of proportion is given.

## What it cannot show

What separates the third handover is its defeater, the condition under
which the reason lapses. The case shows a reason without its defeater
leaves a successor unable to see when to revise; it does not show that
every reason has a statable defeater.
