---
number: 381
status: Open
formerly:
- LEAD-tmpez9d2
title: 'Promote the topics to a TOPIC scheme with broader, differentiated-from and related relations, the vocabulary derived from it'
short_label: "Add a TOPIC scheme"
version: 1
stage: idea
method:
- operationalization
tags:
- design-rationale
- information-retrieval
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-579
- CLAIM-1836
- CLAIM-1835
presupposes:
- LEAD-383
summary: >-
  From A2 §§3 and 5 of the exchange "Consolidate Luria Config" (ChatGPT,
  shared 2026-12-05), which put TOPIC first, above WORK and LINE, after
  the owner's U2 ([CLAIM-1836](../claims.d/CLAIM-1836.md)). The wording is A's; adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1836, CLAIM-1835 — Proposed or new; entries this entry cites as open -->

# LEAD-381: Promote the topics to a TOPIC scheme with broader, differentiated-from and related relations, the vocabulary derived from it

## What it would do

Migrate the `topics` vocabulary to a TOPIC scheme, one entry per topic, with
its scope, what it includes and excludes, and why it was split off, and with
the relations of [CLAIM-1835](../claims.d/CLAIM-1835.md): `broader`, `differentiated_from` and
`related`, and `introduced_by` for the decision that added it. Keep the tags
entries carry as they are, by deriving the closed vocabulary from the scheme
by slug ([LEAD-383](LEAD-383.md)), so that no entry's tags change. Then, as a separate
step, let a topic's page list the entries under its narrower topics too, and
derive the LIT scheme's philosophy group from the hierarchy.

A2 adds two things the migration should do. Take the curation flags out of
the topical vocabulary: [ADR-005](../decisions.d/ADR-005.md) put `anthology-candidate` there "because of
the available indexing machinery", and the flags since added ([ADR-171](../decisions.d/ADR-171.md),
in an open pull request) followed it. And keep historical classification as
it was: "preserve existing tag order, primary topics and historical
classifications, then introduce hierarchical retrieval separately. Otherwise
we risk changing the meaning of the historical co-occurrence data while
trying to learn from it."

## What is not yet settled

The first hierarchy should come from [LEAD-375](LEAD-375.md)'s reconstruction and
co-occurrence graph, "rather than assuming a hierarchy from the existing
labels" (A2). Luria's `promote_vocabulary` migration turns values into
entries, but rewrites tag values to codes; keeping the slugs needs
[LEAD-383](LEAD-383.md). Whether the curation flags become a field of their own waits
on the registry of [LEAD-373](LEAD-373.md).
