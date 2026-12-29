---
number: 35
status: Active
formerly:
- CASE-tmpzeh33
title: 'Solidarity, condemnation, humour: parity'
short_label: "Solidarity-humour parity"
statement: >-
  Solidarity, condemnation and humour: the parity obstruction
version: 2
history:
- version: 2
  date: '2026-11-11'
  note: >-
    illustrates gains CLAIM-038, a relation the synthesis review of
    2026-11-11 found missing, on its text: "It is the example for
    CLAIM-038", and CLAIM-038's "The example is CASE-035". The line is
    unchanged under ADR-085: the target's line is already this entry's.
    No other change.
standing: stipulated
kind: construction
tags:
- contextuality
- mathematics
date: '2026-10-08'
line: pragmatic-transport
illustrates:
- CLAIM-037
- CLAIM-038
variant_of:
- CASE-008
summary: >-
  The manuscript's §3 version: S = M, M = H and H ≠ S are each
  satisfiable in its own context but admit no global assignment. Stated
  to demonstrate an obstruction, not to describe actual judgements.
---
<!-- pattern-ok-file: retired-citations CASE-008 — Superseded; replaced, and cited as the history this entry answers or replaces -->
<!-- pattern-ok-file: retired-citations CLAIM-009, CLAIM-037 — Proposed; open, and cited as open: the claim, argument or reading is under test, not settled -->

# CASE-035: Solidarity, condemnation, humour: parity

## The case

Manuscript §3: "take three binary observables solidarity S, condemnation M, and
humor H, available in pairs {S,M}, {M,H}, and {H,S}. Constraints S=M, M=H, and
H≠S are individually pairwise satisfiable but admit no common global
assignment. This parity example demonstrates an obstruction, not a claim about
actual judgments."

## What it can show

That local consistency need not glue ([CLAIM-037](../claims.d/CLAIM-037.md)). It changes [CASE-008](CASE-008.md) from a
probabilistic question about data into a logical example. It cannot show that
pragmatic judgements behave so ([CLAIM-009](../claims.d/CLAIM-009.md)).

First stated at A78 (U29), with the constraints S=M, M=H, H≠S: "This example
illustrates a *logical* obstruction to global assignment. With suitable
measurement-consistency conditions and probability models, analogous
constructions yield formal contextuality tests." A78's diagram labels a
different but equivalent set (S=M, M≠H, S=H); its caption notes the
difference. It is the example for [CLAIM-038](../claims.d/CLAIM-038.md).

"Local consistency need not glue" holds in two readings, which should be
kept apart.

- **Over the supports.** Here no compatible family of support sections
  exists at all. That is strong contextuality, the grade this case has; the
  weaker possibilistic grade is a locally possible section that belongs to
  no compatible family ([TERM-042](../terms.d/TERM-042.md)).
- **Over the distributions.** Here a compatible family of distributions
  has no global joint.

The weighted version is [CASE-037](CASE-037.md) (A129 §2, A161, and A178's negative
control).
