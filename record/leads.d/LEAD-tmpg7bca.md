---
status: Open
title: 'Let a luria vocabulary be derived from a scheme, keeping its values as stable slugs'
version: 1
stage: idea
method:
- operationalization
tags:
- design-rationale
- software-engineering
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-tmp649gi
- CLAIM-tmp2xd3b
summary: >-
  From A1 §2 and A2 §3 of the exchange "Consolidate Luria Config"
  (ChatGPT, shared 2026-12-05): "a scheme [could] provide the effective
  values of a vocabulary, retaining stable slugs and existing indexing
  behavior while making the source documents authoritative. This is a
  proposed extension, not a capability I found in the current schema."
  The wording is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: QUESTION-tmp649gi CLAIM-tmp2xd3b — Proposed or new; entries this entry cites as open -->

# LEAD-tmpg7bca: Let a luria vocabulary be derived from a scheme, keeping its values as stable slugs

## What it would do

In luria: a vocabulary whose terms are read from a scheme's entries, A2's
hypothetical `vocabularies.topics: {source: TOPIC, key: slug, label:
title}`, so that entries keep tagging by slug while the terms' identities,
histories and relations live in entries. A2: "the vocabulary becomes a
projection of the record, not an independently maintained definition."
Grouping, `axis` and templates that read the vocabulary keep working.

## What is not yet settled

Luria's `promote_vocabulary` already makes entries from a vocabulary but
rewrites the values to typed references (`AREA-runtime`); this lead keeps
the bare slug as the value. Whether a derived vocabulary may be closed, and
how a new topic is added (an entry, then a tag), is for the design.
