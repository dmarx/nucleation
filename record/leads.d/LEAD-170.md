---
number: 170
status: Open
formerly:
- LEAD-tmpuoufv
title: 'Run repeated reconstruction chains, cross-modal (text, image, caption, image) against text-only of the same length, scored with an overlapping-context design at each stage'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: specified
delegation: human
urgency: medium
method:
- empirical
tags:
- compositionality
- philosophy-of-language
- probabilistic-modeling
- novelty-unchecked
date: '2026-11-19'
line:
- pragmatic-transport
advances:
- QUESTION-012
- QUESTION-004
- QUESTION-014
- QUESTION-016
- QUESTION-018
- CLAIM-076
- CLAIM-087
- CLAIM-123
operationalized_in:
- CASE-009
- CASE-004
summary: >-
  Named in [QUESTION-004](../questions.d/QUESTION-004.md), [QUESTION-014](../questions.d/QUESTION-014.md) and [CLAIM-087](../claims.d/CLAIM-087.md). Filed by the backlog
  audit of 2026-11-19.
---
<!-- inactive-ok-file: CLAIM-076 CLAIM-087 — Proposed; cited in the backlog audit of 2026-11-19 -->

# LEAD-170: Run repeated reconstruction chains, cross-modal (text, image, caption, image) against text-only of the same length, scored with an overlapping-context design at each stage

## What it would do

Fix [CLAIM-087](../claims.d/CLAIM-087.md)'s margin and rate, then run [CASE-009](../cases.d/CASE-009.md)'s chains under its four
conditions against text-only chains of equal length, scoring each stage
with overlapping contexts.

Where the record names it:

- [QUESTION-004](../questions.d/QUESTION-004.md): "Repeated reconstruction chains"
- [QUESTION-014](../questions.d/QUESTION-014.md): "Independently sampled chains under stable and shifting
  frames, scored for footing by raters blind to condition"
- [CLAIM-087](../claims.d/CLAIM-087.md): "The defeat condition's margin and rate are still not fixed"

## What would count

Faster drift in cross-modal chains than in text-only ones beyond the fixed
margin supports [CLAIM-076](../claims.d/CLAIM-076.md) and [CLAIM-087](../claims.d/CLAIM-087.md); equal drift defeats them.
