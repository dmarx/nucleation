---
number: 258
status: Open
formerly:
- LEAD-tmphmakt
title: 'Test whether instructors assess understanding better from a submission with its governed collaboration record and follow-up questions than from the submission alone'
version: 3
stage: idea
delegation: human
method:
- empirical
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): carries scholarly-publishing as well, as proposed in the
    black-sheep sections of the line summaries, rechecked and checked
    against ADR-085. No other change.
- version: 3
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
tags:
- epistemology
- philosophy-of-technology
- novelty-unchecked
date: '2026-11-25'
line:
- records-of-inquiry
- scholarly-publishing
advances:
- CLAIM-1314
- CLAIM-1213
- CLAIM-1299
summary: >-
  A35 of the exchange "Hyper article interpretation" says of the educational use of a
  collaboration record, "I think the basic idea is worth testing", and gives
  no design. This lead is one, filling that gap: assess the same students'
  understanding from the submission alone and from the submission with its
  governed collaboration record and questions the record prompts, against an
  unassisted test. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1314 CLAIM-1299 — new; filed from the same exchange -->

# LEAD-258: Test whether instructors assess understanding better from a submission with its governed collaboration record and follow-up questions than from the submission alone

## The idea

Students do a problem set with an LLM allowed. Each keeps a collaboration
record whose attributions are checked against the tool's own transcript
([CLAIM-1299](../claims.d/CLAIM-1299.md)). Instructors grade in two arms, blind to each other: from
the submission alone, and from the submission with the record and up to a
fixed number of questions put to the student where the record shows a
rejected, modified or adopted step. The criterion is each student's score on
a related problem done without assistance afterwards.

## What it would settle

Whether the record improves the agreement between the grade and the
unassisted score ([CLAIM-1314](../claims.d/CLAIM-1314.md)'s defeat condition), and at what cost in
instructor time; a third arm with the transcript but no governed record would
separate the record's structure from the transcript's content.

## What it needs first

A course and consent; the cost and privacy conditions A35 names. Not
specified in the exchange.
