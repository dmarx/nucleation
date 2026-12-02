---
status: Open
title: 'Measure justificatory significance and reconstruction burden in a change history'
version: 1
stage: idea
method:
- empirical
tags:
- design-rationale
- software-engineering
date: '2026-12-02'
line:
- organizational-normativity
- records-of-inquiry
advances:
- CLAIM-tmp39xfz
- TERM-tmpsff7q
summary: >-
  Two tests from A5 of the exchange "Philosophical Discourse on Care
  Transfer" (ChatGPT, 2026-12-02), A's assertions with no design: whether
  a change's justificatory need tracks its technical size ([CLAIM-tmp39xfz](../claims.d/CLAIM-tmp39xfz.md),
  A5 §8), and whether the burden of reconstructing a decision grows with
  its age when its rationale was not kept ([TERM-tmpsff7q](../terms.d/TERM-tmpsff7q.md), A5 §5's curve,
  "not empirical data"). The record's own git, ADR and pull-request
  history is a ready corpus. Filed by the assistant (Claude, in this
  session); taking it up is the owner's call.
---

# LEAD-tmphp5nw: Measure justificatory significance and reconstruction burden in a change history

## What it would do

Two measurements on one corpus, a repository with its commits, decision
records and review threads. This record's history qualifies: its ADRs and
DPs carry stated rationales and origins, its pull requests are linked, and
its revisions name what they change.

1. **Size against need** ([CLAIM-tmp39xfz](../claims.d/CLAIM-tmp39xfz.md)). For each change, technical size
   (lines, files, schemes touched) against proxies of justificatory need:
   later references asking why it was made, reverts and re-reverts, and
   time to the first later edit that cites its reason. The claim predicts a
   weak correlation, with small changes over-represented among wrongful
   reverts (the [CASE-tmp85mfw](../cases.d/CASE-tmp85mfw.md) pattern).
2. **The debt curve** ([TERM-tmpsff7q](../terms.d/TERM-tmpsff7q.md)). For decisions later revisited, the
   effort to recover their grounds (review comments, time to resolution,
   whether the grounds were found) against the decision's age, split by
   whether a rationale was recorded at the time. A5 §5 predicts that the
   burden grows with age only where none was.

## What it needs first

Operational proxies for "justificatory need" and "reconstruction effort"
that do not presuppose the answer; a rule for what counts as a wrongful
revert; and a second corpus outside this record, since a record built to
keep its rationale is a biased sample of the "rationale preserved" arm.
