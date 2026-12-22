---
status: Open
title: Restate the contrast between ambiguity and contextuality over mixtures
  of global assignments
stage: specified
delegation: human
method:
- conceptual
tags:
- contextuality
- philosophy-of-language
date: '2026-12-22'
line:
- pragmatic-transport
- formal-apparatus
advances:
- CLAIM-044
blocked_on:
- the owner's restatement
summary: CLAIM-044's statement, that an ambiguous utterance admits several
  compatible global assignments and a contextual one admits none, holds only
  for strong contextuality when "admits" is read over supports, and fails for
  ambiguity when it is read over distributions. Wang et al.'s tap/box model
  (THEORY-623) is contextual of Hardy type and still has two global
  assignments. The claim's status_note of 2026-10-30 gives the restatement and
  says it "waits on a restatement, which is the owner's". The proposal is that
  the owner adopt it, or another, and that the defeated_if, which by Fine's
  theorem cannot be met, be restated with it.
---
<!-- pattern-ok-file: retired-citations CLAIM-044 — Proposed; the claim the restatement is about -->

# LEAD-tmptp6ky: Restate the contrast between ambiguity and contextuality over mixtures of global assignments

## Why

[CLAIM-044](../claims.d/CLAIM-044.md)'s statement reads: "an ambiguous utterance admits several
compatible global assignments, a contextual one admits none". Its body
reads "admits none" two ways, and a case fails the statement under each
(the status_note of 2026-10-30; "A qualification from the language data";
the note of 2026-10-10):

- **Over supports**, Wang, Sadrzadeh, Abramsky and Cervantes's tap/box
  model ([LIT-842](../literature.d/LIT-842.md), [NOTE-645](../notes.d/NOTE-645.md), [THEORY-623](../theory.d/THEORY-623.md)) is contextual of Hardy type and
  still has two global assignments, so a contextual utterance can admit
  some. "A contextual one admits none" then holds only for strong
  contextuality.
- **Over distributions**, that ambiguous phrase admits no compatible global
  distribution, so an ambiguous utterance need not admit several.

The status_note gives the restatement it waits on: "a merely ambiguous
model is a mixture of several global assignments, a contextual one a
mixture of none, and one utterance can be both". It also notes that by
Fine's theorem a model with no global extension is never a mixture of
global assignments over the same observables, so the defeated_if, which
asks for such a redescription, cannot be met ([CLAIM-238](../claims.d/CLAIM-238.md) lists "Every
pattern" as an unmeetable universal negative). The owner has not been
asked.

## What it would do

The owner restates [CLAIM-044](../claims.d/CLAIM-044.md), adopting the status_note's wording or
another, and the defeated_if is restated to match, so that some case
could meet it. The change is
written on the claim as a revision with a history item and the old
statement, and the status_note is updated. The lead is then Done.

## Where it came from

The bearing sweep's owed list of 2026-12-22 (O486, from [NOTE-645](../notes.d/NOTE-645.md)), which
judged nothing further owed by an agent. Under [ADR-tmpdjgbj](../decisions.d/ADR-tmpdjgbj.md) a statement
change the owner has not been asked for goes into a LEAD that advances the
claim, so this lead files it.
