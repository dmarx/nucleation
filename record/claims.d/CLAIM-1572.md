---
number: 1572
status: Proposed
formerly:
- CLAIM-tmpb476o
title: A record keeps the provenance of selection
short_label: "Records explain curation"
statement: >-
  A record of a curated collection keeps the durable provenance of the
  decisions and events that shaped what the collection shows, not only
  what it showed: a feed (TERM-197) retains content, and a record
  (TERM-196) retains how the content came to be there, so a curated
  collection can be kept as a versioned query with an append-only history
  of editorial actions, and curation becomes part of the record it curates
version: 2
role: thesis
warrant: interpretive
defeated_if: >-
  A record whose kept output history, without any record of decisions,
  answers the questions A11 says such a memory answers (what was
  considered important, which recommendations were revised, who
  identified a result first, and why each was included), so that
  provenance adds nothing a cache of outputs lacks.
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): complements CLAIM-1344, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
tags:
- databases
- design-rationale
date: '2026-11-28'
line:
- records-of-inquiry
- scholarly-publishing
works:
- hyperarticles
rests_on:
- CLAIM-250
uses:
- TERM-196
- TERM-197
complements:
- CLAIM-1344
summary: >-
  [CLAIM-1302](CLAIM-1302.md) restated in the owner's terms of U17 of the exchange "Explain
  Questions Answer Game" (2026-11-28): a feed is just a cache, and what
  [CLAIM-1302](CLAIM-1302.md) described is a record. The content is A11's in the exchange
  "Hyper article interpretation" (2026-11-22). The title is A29's proposed
  restatement, "Curatorial records preserve the provenance of selection",
  shortened. The restatement was made by the assistant at the owner's
  request, to demonstrate the recommendation; nothing is added. The
  wording is A's (ChatGPT's, at A11 and A29); adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1344 — not in force; named in the line-hygiene history note as relation targets -->
<!-- pattern-ok-file: retired-citations CLAIM-1321 — Proposed or Superseded; the restatements of two hyperarticle claims in the owner's terms of 2026-11-28, and what they replace -->
<!-- pattern-ok-file: retired-citations CLAIM-1302, CLAIM-1573, DISTINCTION-007 — Proposed or Superseded; the claim this restates, its premise and successor, and the owner's terms -->

# CLAIM-1572: A record keeps the provenance of selection

## The claim

This restates [CLAIM-1302](CLAIM-1302.md) in the owner's terms. A11 said a feed's memory
"means maintaining durable provenance for the decisions and events that
shaped the view. The difference is that a cache tells you what was
displayed. A memory can tell you why." On the owner's U17, a feed is the
cache ([TERM-197](../terms.d/TERM-197.md)), and the memory that tells why is a record
([TERM-196](../terms.d/TERM-196.md)). [DISTINCTION-007](../distinctions.d/DISTINCTION-007.md) keeps the two apart. So the claim is
about records. A record of a curated collection is "a versioned query plus
an append-only history of editorial actions", and "Curation becomes part
of the scientific record."

## What changed from [CLAIM-1302](CLAIM-1302.md)

Only the terms. [CLAIM-1302](CLAIM-1302.md) said "a feed's memory is provenance, not
cache"; on the owner's U17 a feed's memory is a cache by definition, so
that sentence became false as worded, not as meant. Its premise, its
defeater and its standing (A's, Proposed) carry over. [CLAIM-1573](CLAIM-1573.md)
restates [CLAIM-1321](CLAIM-1321.md), which rested on [CLAIM-1302](CLAIM-1302.md), in the same terms.

## Where the record meets it

What a record keeps, on this reading, is what [CLAIM-250](CLAIM-250.md) says a developing
argument should preserve through revision: its accountability structure,
what was asserted, why, how it was challenged and what justified the
change. The record's own curation journal is curation kept as part of the
record.

## What it does not say

Not that the history must be append-only in a luria record. A luria record
rewrites its entries to stay true and leaves the history of what was
written to git ([LU-DP-017](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-17)).
