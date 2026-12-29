---
number: 2041
status: Active
formerly:
- CLAIM-tmpx1kxu
title: 'Where identity is carried by an opaque token, a stale label is an error of presentation, not of identity'
short_label: "Stale labels, same entry"
statement: >-
  In a record whose entries are identified by a token that no revision
  changes and nothing resolves by label, a label left stale in prose, after
  a rename or borrowed from another record, misleads a reader but cannot
  make a reference pick out a different entry; where a record resolves
  references by label, as one that identifies by code does, the same slip
  is an error of identity
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A record that identifies by an opaque token and resolves nothing by
  label, in which a stale label nonetheless makes a reference, as the
  record's own tools read it, pick out a different entry; or a showing that
  every such record must in practice resolve some references by label, so
  that the first case of the statement is empty.
tags:
- epistemology
- design-rationale
date: '2026-12-17'
line:
- record-as-apparatus
- nucleating-argument
bears_on:
- QUESTION-541
summary: >-
  Where an object's identity lives decides what kind of error a stale label
  is. Nucleation identifies by code, carried through renames by
  `formerly:` ([SYNTHESIS-013](../syntheses.d/SYNTHESIS-013.md)), so a lingering temporary code is an error
  of identity and fails the build. A record identifying by UUID can treat
  the same slip as presentation, an advisory finding, and cite by token
  rendered as the current label ([CASE-506](../cases.d/CASE-506.md)). It answers part of
  [QUESTION-541](../questions.d/QUESTION-541.md): for reference, the invariant is the token, and labels are
  a view. Relayed from simple-substrate's OBS-026. The wording is the
  assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations SYNTHESIS-013, CLAIM-2042 — Proposed; the account of identity by code, and the companion claim on undecidable invariants -->

# CLAIM-2041: Where identity is carried by an opaque token, a stale label is an error of presentation, not of identity

## The argument

Let a reference be resolved to an entry by some procedure R. If R reads
only the token, and the token of an entry never changes, then a reference
written with the right token resolves to the same entry whatever label
the prose around it uses, and whatever label the entry now carries. A
stale label changes what a reader takes the reference to be, not what R
returns. If R reads the label, as a record that identifies by code does
(a code is its label), then a stale label either resolves to nothing or,
after reuse, to another entry. That is the whole derivation; it is short
because the distinction is one of where R looks.

## Consequences

- Severity follows. A check for stale labels guards identity in the
  second kind of record and is properly blocking (nucleation's
  `workflow-temp-codes`); in the first it guards presentation and can be
  advisory ([CASE-506](../cases.d/CASE-506.md)).
- Citations across records are the hard case for the first kind too.
  One of simple-substrate's design principles cites "GL-008@2" from its predecessor journal
  as text, and the record now has an unrelated GL-008: text written as a
  label from elsewhere is resolved by a reader as a local label. Only a
  token, or a label qualified by its record, avoids it.

## What it does not settle

Which properties, beyond reference, an object must keep across a revision
of grammar to be the same object: its proposition, its standing, its
relations. [QUESTION-541](../questions.d/QUESTION-541.md) asks that, and [CLAIM-2042](CLAIM-2042.md) takes one kind of
object further.
