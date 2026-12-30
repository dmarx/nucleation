---
number: 1834
status: Proposed
formerly:
- CLAIM-tmp2xd3b
title: 'A vocabulary value should become an entry when it acquires an identity governed on its own'
short_label: "Promote governed values"
statement: >-
  A value of a vocabulary should be promoted to a referable entry of a
  scheme when it acquires an identity governed on its own: when the
  record needs it to carry its own history, standing, provenance,
  relations or revision; a vocabulary classifies entries, while a scheme
  individuates them
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A value that carries its own history, standing or relations and is
  still better kept as a vocabulary term, with nothing lost to the
  record; or a promotion that the criterion licenses and that loses the
  record something a vocabulary gave it (stable slugs, grouping,
  indexing) without a way to keep it.
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
bears_on:
- QUESTION-579
complements:
- CLAIM-469
summary: >-
  A's, at the close of A1 of the exchange "Consolidate Luria Config"
  (ChatGPT, shared 2026-12-05): "A vocabulary member should be promoted
  to a referable document when it acquires independently governed
  identity. A vocabulary classifies objects. A scheme individuates
  objects." Luria's own decision on promoting a vocabulary (its pull
  request 345, which added the `promote_vocabulary` migration) states
  the same criterion: "When a record needs a value to carry more (a
  parent, a status, relations, a history), that's a type error." A does
  not cite it. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1836 — Proposed or new; entries this entry cites as open -->

# CLAIM-1834: A vocabulary value should become an entry when it acquires an identity governed on its own

## The claim

A1's closing principle: "A vocabulary member should be promoted to a
referable document when it acquires independently governed identity. A
vocabulary classifies objects. A scheme individuates objects. Once a
vocabulary member needs its own history, standing, provenance,
relationships or revision, it has outgrown classification."

## Where it is already stated

Luria's decision for its `promote_vocabulary` migration (luria pull request
345) gives the same test: "A vocabulary is a shorthand for a tiny
constrained scheme: values with a label and a blurb, nothing else. When a
record needs a value to carry more (a parent, a status, relations, a
history), that's a type error. The repair is the long form, not a richer
vocabulary." The claim is held here as its application to this record,
which [CLAIM-469](CLAIM-469.md) describes in general: "a promoted vocabulary makes a value
an entity".

## The cases A gives

- `works`: blurbs record folding, series membership and drafts, "relationships
  and properties of documents, not definitions of vocabulary words".
- `lines`: lines are split ([ADR-082](../decisions.d/ADR-082.md)), mapped to the atlas's scopes
  ([ADR-146](../decisions.d/ADR-146.md)) and set aside.
- `topics`, after the owner's U2: its values have a genealogy ([CLAIM-1836](CLAIM-1836.md)).

The promotions are [LEAD-381](../leads.d/LEAD-381.md) and [LEAD-397](../leads.d/LEAD-397.md).
