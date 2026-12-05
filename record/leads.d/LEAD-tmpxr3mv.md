---
status: Open
title: 'Promote the works and lines vocabularies to WORK and LINE schemes, keeping their pages, chains and slugs'
version: 1
stage: idea
method:
- operationalization
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-tmp649gi
- CLAIM-tmp2xd3b
presupposes:
- LEAD-tmpg7bca
summary: >-
  From A1 §2 of the exchange "Consolidate Luria Config" (ChatGPT, shared
  2026-12-05): "Promote `works` and `lines` to schemes. These are by far
  the strongest candidates." A2 later ranks them below TOPIC. The
  wording is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: ADR-146 ADR-149 — Proposed or new; entries this entry cites as open -->

# LEAD-tmpxr3mv: Promote the works and lines vocabularies to WORK and LINE schemes, keeping their pages, chains and slugs

## What it would do

Promote `works` to WORK: a work's kind (article, collection, series),
status, provenance and members, with a collection's `contains` distinct from
its articles' own memberships, as [ADR-149](../decisions.d/ADR-149.md) requires for the atlas. Promote
`lines` to LINE: a line's organizing question, scope and exclusions, and its
genealogy (split by [ADR-082](../decisions.d/ADR-082.md), mapped to the atlas's scopes by [ADR-146](../decisions.d/ADR-146.md), set
aside). A2's distinction: "A LINE is not a SYNTHESIS. A synthesis is an
account of the inquiry at a particular point in its development. The inquiry
itself persists across revisions of that account." Keep `axis: line`, the
work and line pages and the templates that read `vocabulary("lines")`,
through [LEAD-tmpg7bca](LEAD-tmpg7bca.md).

## What is not yet settled

A1 counted 18 works and 24 lines; on 2026-12-05 the works vocabulary held 31
terms. A WORK would sit beside LIT, which holds others' works: A1 calls them
"two notions of a work", both deserving identity. Whether a line's set-aside
is a status of the LINE is the migration's to settle.
