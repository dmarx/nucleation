---
number: 506
status: Active
formerly:
- CASE-tmpjv8f5
title: simple-substrate converts its checks into native entries
short_label: "Checks become entries"
version: 1
standing: documented
kind: specimen
tags:
- design-rationale
- software-engineering
- epistemology
date: '2026-12-17'
illustrates:
- CLAIM-2041
- CLAIM-2042
bears_on:
- QUESTION-541
line:
- record-as-apparatus
- nucleating-argument
summary: >-
  A sibling record of inquiry, simple-substrate's project record, revised
  its grammar for checks between generations 173 and 201 of December 2026:
  each check moved from a profile file into an entry with standing, and kept
  its identity only if its query and expectation were identical. The record
  identifies entries by UUID and treats their labels as presentation. Used
  to show what such a record treats as an object's identity across a
  revision of grammar, and where it substitutes a decidable condition for
  the invariant it wants. Relayed from that record's OBS-026; the wording is
  the assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-2042 — Proposed; the claim the case illustrates -->

# CASE-506: simple-substrate converts its checks into native entries

## The case

simple-substrate (github.com/dmarx/simple-substrate) keeps a project record
in an RDF store. Each entry is identified by a UUID. A label such as
OBS-026 or DEC-004 is a field of the entry, optional, and may change. The
record was cited here at its main branch, commit
99ebeda85d4d828a86d3a702e94bb3a8c580b5e6 (generation 238).

**The revision of grammar.** Until generation 173, the record's checks,
SPARQL queries every candidate state must pass, lived as a list in a
profile file. Its decision DEC-003 moved them onto entries of a Check
scheme, with a status, an adoption basis, and grounds recorded when one
stands down. The migration is bounded in code (`luria_sdk/nativize.py` at
that commit): a profile check is removed only if an Active native check in
the same state "has the identical query and expectation, blocking for an
enforced check and advisory for an observed (expect null) one. The
governing constraint set is therefore unchanged; only where it lives
changes." Name and location may change; query, expectation and severity may
not.

**Labels across a rename.** One of its decisions was relabelled from
PROP-001 to DEC-004. Prose elsewhere in the record still said PROP-001. In
nucleation the same slip, a temporary or former code left in prose, fails
the build (`workflow-temp-codes` in `luria.yaml`'s `fail_on`). There, the
slip was made an advisory check, not a blocking one, and the remedy chosen
was to cite by identity and render the current label.

**Labels across records.** One of that record's design principles cites "GL-008@2"
from its predecessor journal, while the record now has an unrelated GL-008
of its own. A label borrowed from another record reads as a local one.

**A third criterion.** Its continuous integration replays every
contribution and requires the result to reproduce the published state
byte for byte.

## What it can show

That a record which carries identity in an opaque token can treat a stale
label as an error of presentation ([CLAIM-2041](../claims.d/CLAIM-2041.md)); and that, for one kind
of object, it fixes identity across a grammar revision by a condition
stronger than the invariant it wants, because the invariant, the set of
states a check rejects, is undecidable for its query language
([CLAIM-2042](../claims.d/CLAIM-2042.md)). It is one record and one revision, documented by its own
source and code; it does not show what other records do, and the
byte-identical replay is a criterion for the whole state, which says
nothing yet about individual objects.
