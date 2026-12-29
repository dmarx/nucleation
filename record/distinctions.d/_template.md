---
# Don't copy this file by hand — run `luria new distinction`. A DISTINCTION
# binds two or more TERMs or CLAIMs through their explicit distinction, for a
# term's senses, a term's neighbours, or a split claim: what separates
# them in theory (`criterion`) and the observation that tells them apart
# (`tells_apart`). A TERM characterizes one concept; a distinction says how
# two differ and how you would see it, so it is where the record's
# operationalization meets its theory. It has a credence, like a claim: it is
# defeated when no observation separates its sides (the decision adding the
# DISTINCTION scheme).

# Proposed | Active | Deferred | Superseded | Rejected
status: Proposed

title: X is not Y

# The terms or claims bound, two or more. A side drawn from a reading gets a
# TERM that `draws_on` the reading first.
between:
- TERM-NNN
- TERM-NNN
# rests_on:      # claims the criterion or the observation depends on
# - CLAIM-NNN
# witnessed_by:  # cases in which one side holds and the other does not
# - CASE-NNN
# bears_on:
# - QUESTION-NNN

statement: >-
  X and Y are distinct: ...
criterion: >-
  What separates the sides in theory.
tells_apart: >-
  The observation, measure, case or computation on which one side holds and
  the other does not, or the one the record lacks and would need.
defeated_if: >-
  A showing that every observation the record can make gives the sides the
  same value.

# REQUIRED. What the graph on a document's page calls this one, 24 characters
# at most: the only text under its dot, so it must say the subject on its own
# and tell it from the documents linked to it. BRIEF-032 says how to write one.
short_label: ''

version: 1
tags:
- agency
date: '2026-01-01'
line:
- will-organization

summary: >-
  The distinction in one sentence, and who drew it.
---

# DISTINCTION-NNN: X is not Y

## The sides

Each side, as the record holds it.

## Telling them apart

Each side's operationalization, and the observation on which they come apart.

## What it does not say
