---
status: Open
title: 'Settle whether an executive summary is an entry or a presentation of a synthesis, and fit the status vocabularies the argument schemes borrow'
version: 1
stage: idea
method:
- conceptual
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-tmp649gi
summary: >-
  From A1 §§4 and 6 of the exchange "Consolidate Luria Config" (ChatGPT,
  shared 2026-12-05): EXEC "is the interesting borderline case", with a
  mismatch between its prose and its `summarizes` relation; and "signs
  of semantic drift through reuse" in the status vocabularies. The
  wording is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: QUESTION-tmp649gi — Proposed or new; entries this entry cites as open -->

# LEAD-tmplzfu4: Settle whether an executive summary is an entry or a presentation of a synthesis, and fit the status vocabularies the argument schemes borrow

## What it would do

Two things. First, EXEC: "Is an executive summary another knowledge object,
or is it a representation of one?" (A1). If its fidelity and revision are
reviewed on their own, it stays a scheme. Either way, fix the cardinality:
`summarizes` is `many: true`, while a summary is the reading of one
synthesis or, written from a line view, of none. Second, the borrowed status
vocabularies: ARG and DISTINCTION use `theory-statuses`, whose blurbs speak
of explanatory accounts, and EXEC uses `synthesis-statuses`, about a
synthesis's mapping. A1: "a useful separation between generic lifecycle
semantics and scheme-specific descriptions of what acceptance means".

## What is not yet settled

Whether luria can express "at most one" for a reference; if not, that is a
luria request. Rewording a status blurb is a decision on each scheme.
