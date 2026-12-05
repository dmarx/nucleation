---
status: Open
title: 'Promote the topics to a TOPIC scheme with broader, differentiated-from and related relations, the vocabulary derived from it'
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
- QUESTION-tmp649gi
- CLAIM-tmpihvi3
- CLAIM-tmp35uii
presupposes:
- LEAD-tmpg7bca
summary: >-
  From A2 §§3 and 5 of the exchange "Consolidate Luria Config" (ChatGPT,
  shared 2026-12-05), which put TOPIC first, above WORK and LINE, after
  the owner's U2 ([CLAIM-tmpihvi3](../claims.d/CLAIM-tmpihvi3.md)). The wording is A's; adopting it is
  the owner's call.
---
<!-- inactive-ok-file: QUESTION-tmp649gi CLAIM-tmpihvi3 CLAIM-tmp35uii LEAD-tmpg7bca LEAD-tmp2dbci LEAD-tmp1ua6u ADR-tmp9ies6 — Proposed or new; entries this entry cites as open -->

# LEAD-tmpez9d2: Promote the topics to a TOPIC scheme with broader, differentiated-from and related relations, the vocabulary derived from it

## What it would do

Migrate the `topics` vocabulary to a TOPIC scheme, one entry per topic, with
its scope, what it includes and excludes, and why it was split off, and with
the relations of [CLAIM-tmp35uii](../claims.d/CLAIM-tmp35uii.md): `broader`, `differentiated_from` and
`related`, and `introduced_by` for the decision that added it. Keep the tags
entries carry as they are, by deriving the closed vocabulary from the scheme
by slug ([LEAD-tmpg7bca](LEAD-tmpg7bca.md)), so that no entry's tags change. Then, as a separate
step, let a topic's page list the entries under its narrower topics too, and
derive the LIT scheme's philosophy group from the hierarchy.

A2 adds two things the migration should do. Take the curation flags out of
the topical vocabulary: [ADR-005](../decisions.d/ADR-005.md) put `anthology-candidate` there "because of
the available indexing machinery", and the flags since added (ADR-tmp9ies6,
in an open pull request) followed it. And keep historical classification as
it was: "preserve existing tag order, primary topics and historical
classifications, then introduce hierarchical retrieval separately. Otherwise
we risk changing the meaning of the historical co-occurrence data while
trying to learn from it."

## What is not yet settled

The first hierarchy should come from [LEAD-tmp2dbci](LEAD-tmp2dbci.md)'s reconstruction and
co-occurrence graph, "rather than assuming a hierarchy from the existing
labels" (A2). Luria's `promote_vocabulary` migration turns values into
entries, but rewrites tag values to codes; keeping the slugs needs
[LEAD-tmpg7bca](LEAD-tmpg7bca.md). Whether the curation flags become a field of their own waits
on the registry of [LEAD-tmp1ua6u](LEAD-tmp1ua6u.md).
