---
number: 2042
status: Proposed
formerly:
- CLAIM-tmpyg5sf
status_note: >-
  Stated generally from one documented instance ([CASE-506](../cases.d/CASE-506.md)). Whether
  records in practice choose the stronger stand-in, rather than a weaker
  and cheaper one, is not checked beyond it.
title: 'Where an invariant of identity is undecidable, a stronger decidable condition stands in for it'
short_label: "Decidable identity proxy"
statement: >-
  When what an object must preserve across a revision of grammar to keep
  its identity cannot be decided, a record that must decide it uses a
  decidable condition strictly stronger than the invariant; it then refuses
  some identity-preserving revisions and admits none that break identity
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A record that, facing an undecidable identity condition for some kind of
  object, settles it by a decidable condition that admits revisions
  breaking the invariant (weaker, not stronger) and keeps that condition
  once the breach is known; or a kind of object whose identity condition
  turns out to be decidable, so that the case reduces to an ordinary check.
tags:
- epistemology
- logic
- design-rationale
date: '2026-12-17'
line:
- record-as-apparatus
bears_on:
- QUESTION-541
summary: >-
  A check written as a SPARQL query is the same check across a change of
  representation if it rejects the same states, but whether two queries do
  is undecidable in general. simple-substrate's migration of its checks
  requires the identical query and expectation instead ([CASE-506](../cases.d/CASE-506.md)): a
  condition that can be checked, and that refuses some faithful rewrites.
  The proxy errs toward refusing, the safe side of [DP-4](../../docs/design-principles.md#dp-4)'s counterfeit
  warning. A partial answer to [QUESTION-541](../questions.d/QUESTION-541.md) for one kind of object.
  Relayed from simple-substrate's OBS-026. The wording is the assistant's
  (Claude, in this session).
---

# CLAIM-2042: Where an invariant of identity is undecidable, a stronger decidable condition stands in for it

## The instance

A check is a query evaluated against every candidate state, with an
expected result. What makes two checks the same check is the set of states
they reject. Equivalence of SPARQL queries is undecidable in general,
since SPARQL can express the relational algebra, whose query equivalence
is undecidable. simple-substrate needed to decide, for each check it moved
from a profile file onto an entry, that the entry is the same check. Its
migration code admits a move only when query and expectation are
identical ([CASE-506](../cases.d/CASE-506.md)). Identical text implies identical rejection;
the converse fails.

## The general form

Identity across a revision is wanted as an invariant; a record has to
decide it when it migrates. If the invariant is undecidable, the record
picks a decidable condition, and the only safe choice is one that implies
the invariant. The cost is refused revisions: a faithful rewrite of a
query is not admitted as the same check, and has to come in as a new one
that supersedes the old.

## Bearing

On [QUESTION-541](../questions.d/QUESTION-541.md): for objects whose identity is a behaviour (what a check
rejects, what a query returns), the invariant is the behaviour, and the
record's working criterion is a stronger syntactic proxy. On [DP-4](../../docs/design-principles.md#dp-4): the
proxy is the reverse of the counterfeit [DP-4](../../docs/design-principles.md#dp-4) warns of, a check that the
shape alone passes; here the check is stricter than the purpose.
