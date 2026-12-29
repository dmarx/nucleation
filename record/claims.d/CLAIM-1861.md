---
number: 1861
status: Proposed
formerly:
- CLAIM-tmp4zmw6
title: 'The one-scheme rule kept what a chain checks'
short_label: "One-scheme rule enables"
statement: >-
  Luria's rule that a chain walks one scheme was enabling as well as
  restrictive, in the sense of a constraint that stores work later
  activity need not redo: it keeps a chain's `invariant` meaningful, so
  that every member of a chain's component holds a value of one field, and
  so when the cross-scheme dialectic left the chain for a view, the chains
  that check line and topic crossings kept their checks instead of being
  diluted by a mixed chain whose members carry different fields
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that a chain could cross schemes while keeping its invariant
  checks, so that the rule protected nothing the record uses; or that no
  check of the record's depends on chains being single-scheme.
tags:
- design-rationale
- software-engineering
date: '2026-12-05'
line:
- record-as-apparatus
uses:
- TERM-234
summary: >-
  The alternative reading of the owner's word of 2026-12-05, "we should
  note the forced migration from chains to views as an example of a
  'productive constraint' in action": the constraint was productive as an
  enabling constraint, in [TERM-234](../terms.d/TERM-234.md)'s sense, by keeping what chains check,
  not, or not only, by forcing a better design ([CLAIM-1862](CLAIM-1862.md)). The two
  readings are not exclusive, and the owner chooses which to keep. The
  wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1862, CASE-464, TERM-234 — Proposed; the alternative reading, the episode, the term it uses and the decision it describes -->

# CLAIM-1861: The one-scheme rule kept what a chain checks

## The claim

[TERM-234](../terms.d/TERM-234.md) defines a constraint as "restrictive as a limit, and enabling
where it stores work that later activity need not redo". Luria's rule
restricted: `objects_to` could not reach THEORY. It also stores work.
Because a chain walks one scheme, its `invariant` (`line` on claims,
`tags` on readings and works) is a field every member carries. So a
chain's report that a component crosses lines is checked once by luria,
not recomputed by each reader.

Widening the dialectic chain to cross into THEORY would have kept the
page but made it a chain whose members carry different fields. The rule
refused that, and the migration ([CASE-464](../cases.d/CASE-464.md), [ADR-176](../decisions.d/ADR-176.md)) left the
checking chains as they were and moved only the page that checks nothing.

## Where it is weakest

The dialectic chain declared no invariant, so in that chain the rule
protected nothing directly. The work it stores is in the other chains, and
in the meaning of "chain" across the record. Whether that is enough to
call this episode's constraint enabling, rather than merely consistent,
is the owner's call.
