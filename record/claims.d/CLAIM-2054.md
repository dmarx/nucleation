---
number: 2054
status: Proposed
formerly:
- CLAIM-tmpr6xm2
title: 'Locality facilitates consolidation'
short_label: "Locality helps merging"
statement: >-
  Where everything that bears on one thing is found in one place, and little
  elsewhere depends on how it is arranged there, replacing several versions
  of it by one costs less than where its parts are scattered or entangled
  with other things
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Comparable consolidations, matched for how much is merged, in which those
  of scattered or entangled material cost no more to make and to check than
  those of local material. Not defeated by a case where a part kept
  self-contained had to duplicate something, which is a cost of one kind of
  locality and is stated below; nor by local material that nobody has reason
  to consolidate.
tags:
- design-rationale
- software-engineering
date: '2026-12-29'
line:
- learning-and-inquiry
- record-as-apparatus
bears_on:
- QUESTION-579
summary: >-
  The owner's, 2026-12-29, on the work in [CASE-511](../cases.d/CASE-511.md): "locality
  facilitates consolidation". The owner's words are the title. The statement
  is the assistant's reading of them (Claude, in this session), and adopting
  it is the owner's call. Proposed because one case, chosen after the fact,
  illustrates it and nothing measures it.
---
<!-- pattern-ok-file: retired-citations CLAIM-1857, TERM-182 — Proposed; the neighbouring claim, and the record's narrower sense of consolidation -->

# CLAIM-2054: Locality facilitates consolidation

## The claim

To replace several versions of a thing by one, someone has to find them all, see
what they share, and check that nothing else relied on the differences. All three
are cheaper when what bears on the thing is in one place.

In [CASE-511](../cases.d/CASE-511.md), the wording of this record's relations could be merged
once there was a single place in the configuration for it, and the result could
be checked by comparing the configuration before and after. The key under the
graph could serve a second use once it no longer sat inside the code for the
first.

## Two senses of local

"Local" can mean two things, and they can pull apart:

- **All of one thing in one place.** This is the sense the claim uses.
- **Self-contained, needing nothing from outside.** This can work against
  consolidation. The graph viewer in [CASE-511](../cases.d/CASE-511.md) is a single file that
  imports nothing, and has to hold a second copy of code the application also
  has.

## What it does not say

- That consolidation is always worth making. [CLAIM-1857](CLAIM-1857.md) holds that development
  refines in some places and coarsens in others.
- That locality is enough. Things in one place may still differ in a way that
  matters, and then merging them loses something.
- Anything about consolidation only in the sense of [TERM-182](../terms.d/TERM-182.md), which is about
  entries of the record. Here it is any replacement of several versions by one.
