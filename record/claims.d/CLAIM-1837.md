---
number: 1837
status: Proposed
formerly:
- CLAIM-tmppajqt
title: 'Part of the record''s configuration is knowledge about the record that belongs on the record'
short_label: "Config holds knowledge"
statement: >-
  Some of what the record's configuration declares, the identities,
  histories and relations of its works, lines and topics, is knowledge
  about the record's own organization rather than configuration of its
  machinery, and belongs in entries that can be cited, revised and
  retired; the configuration should keep the grammar (schemes, reusable
  fields, relations, closed vocabularies and enforcement)
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  That the knowledge in question is used only by the machinery (to
  validate, group or render), so that nothing in the record cites,
  revises or retires it; or that moving it into entries costs a
  capability the configuration gives and no migration keeps.
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
bears_on:
- QUESTION-579
rests_on:
- CLAIM-1834
summary: >-
  A's, at A1 of the exchange "Consolidate Luria Config" (ChatGPT, shared
  2026-12-05): "some of its configuration is actually knowledge about
  the record that should itself live on the record, rather than
  configuration of the record's machinery", with A1 §7's layering of
  configuration (the grammar), meta-record, research record, and
  integration and presentation. The wording is A's; adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1834 — Proposed or new; entries this entry cites as open -->

# CLAIM-1837: Part of the record's configuration is knowledge about the record that belongs on the record

## The claim

A1 opens: "Nucleation has reached the point where some of its
configuration is actually knowledge about the record that should itself
live on the record, rather than configuration of the record's machinery."
A1 §7 layers the result:

- **configuration, the grammar**: schemes, reusable field types,
  relations, controlled vocabularies and enforcement;
- **meta-record, the organization of inquiry**: ADR, DP, a review scheme,
  LINE and WORK;
- **research record, the substance of inquiry**: the argument and reading
  schemes;
- **integration and presentation**: syntheses, summaries, chains, indexes
  and manuscript views.

A calls it "a conceptual layering, not necessarily a proposal to split the
repository into separate records".

## What it rests on

[CLAIM-1834](CLAIM-1834.md): a value is knowledge about the record once it has an identity of
its own. The size of the configuration is A's signal, not its argument:
"The size of `luria.yaml` is a useful signal of that, not merely a
maintenance nuisance."
