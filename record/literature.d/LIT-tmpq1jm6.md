---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md)), the IEEE TSE 1984 text, pp. 352-357, from a course readings folder; the 1981 ICSE version was not read (its course copy redirected to a sign-in).'
title: 'Program Slicing'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1109/TSE.1984.5010248); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read in full for LEAD-tmp7hpp8 (NOTE-tmp6egnq, THEORY-tmps0cc6). Status
    Active. Copy: the IEEE TSE article in a course readings folder,
    https://se421-fall2018.github.io/resources/readings/WeiserStaticSlicing.pdf
    (ADR-074). Citation confirmed from the text: Mark Weiser, University of
    Maryland; IEEE Transactions on Software Engineering SE-10(4), July 1984,
    pp. 352-357; received August 1982, revised June 1983; an earlier version
    at the 5th ICSE, San Diego, March 1981. The registered summary is
    corrected: the algorithm computes a conservative superset, and the
    smallest slice is uncomputable and not unique.
tags:
- software-engineering
date: '2026-12-13'
published: '1984-07-01'
doi: '10.1109/TSE.1984.5010248'
first_author: 'Weiser'
keywords:
- 'program slicing'
- 'dependence'
implementations: []
summary: >-
  Weiser (IEEE TSE 10(4), 1984, pp. 352-357; first at ICSE 1981): a
  slice on a criterion (a statement and some variables) is any deletion of
  statements that preserves those variables' values at that point on every
  halting run. Statement-minimal slices are uncomputable and not unique, so
  dataflow computes conservative slices, with possibly too many statements,
  by propagating relevance back from the criterion and adding the branches
  that govern relevant statements. Slicing 19 student compilers on every
  output found statements in no slice and heavy overlap between slices.
  Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) ([NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md), [THEORY-tmps0cc6](../theory.d/THEORY-tmps0cc6.md)).
---
<!-- inactive-ok-file: THEORY-tmps0cc6 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# LIT-tmpq1jm6: Program Slicing

Mark Weiser, "Program Slicing", IEEE Transactions on Software
Engineering SE-10(4), July 1984, pp. 352-357. Read in full:
[NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md); the account: [THEORY-tmps0cc6](../theory.d/THEORY-tmps0cc6.md).

## Standing in the record

What may be dropped relative to a declared observation, with the proof
that the least such dropping cannot be computed: the bound on the rule
[QUESTION-552](../questions.d/QUESTION-552.md) asks for.
