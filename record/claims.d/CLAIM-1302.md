---
number: 1302
status: Superseded
formerly:
- CLAIM-tmpmq8lk
title: 'A feed''s memory is provenance, not cache'
statement: >-
  A feed's memory is the durable provenance of the decisions and events that
  shaped it and not a cache of what it displayed, since a cache says what
  was shown and a memory says why, so a feed can be modelled as a versioned
  query with an append-only history of editorial actions, and curation
  becomes part of the record it curates
version: 4
history:
- version: 2
  date: '2026-11-25'
  note: >-
    Gains the line scholarly-publishing (atlas scope 15) under ADR-
    tmpd3ckn: the entry is in that scope's core fiber in the hyperarticle
    atlas v0.3 (scratch/atlas/atlas-v0.3.md), and each atlas scope is
    documented as a line. No other change.
- version: 3
  date: '2026-11-25'
  note: >-
    Joins the work hyperarticles (ADR-145): Article 3 of A45 in the
    exchange "Hyper article interpretation" states its proposition without
    citing it, in §6. No other change.
- version: 4
  date: '2026-11-28'
  note: >-
    Superseded by CLAIM-1572, which restates it in the owner's terms
    of U17 of the exchange "Explain Questions Answer Game" (2026-11-28): a
    feed is a cache, and what this claim described is a record. The
    content is unchanged; on U17 this wording, "a feed's memory is
    provenance, not cache", is false by definition. Demonstrated at the
    owner's request; merging it is the owner's adoption.
role: thesis
warrant: interpretive
defeated_if: >-
  A feed whose kept output history, without any record of decisions,
  answers the questions A11 says a memory answers (what was considered
  important, which recommendations were revised, who identified a result
  first, and why each was included), so that provenance adds nothing a
  cache of outputs lacks.
tags:
- databases
- design-rationale
date: '2026-11-25'
line:
- records-of-inquiry
- scholarly-publishing
works:
- hyperarticles
uses:
- TERM-177
rests_on:
- CLAIM-250
summary: >-
  A11 of the exchange "Hyper article interpretation" (2026-11-22),
  developing the owner's U5 ([TERM-177](../terms.d/TERM-177.md)): memory "means maintaining
  durable provenance for the decisions and events that shaped the view.
  The difference is that a cache tells you what was displayed. A memory
  can tell you why." And: "a feed could be modeled as a versioned query
  plus an append-only history of editorial actions", so that "Curation
  becomes part of the scientific record." The wording is A's (ChatGPT's,
  at A11 of the exchange "Hyper article interpretation"); adopting it is
  the owner's call.
superseded_by:
- CLAIM-1572
---
<!-- inactive-ok-file: CLAIM-1572 — Proposed or Superseded; the restatements of two hyperarticle claims in the owner's terms of 2026-11-28, and what they replace -->

<!-- inactive-ok-file: TERM-177 until 2027-02-28 — Superseded; a premise this claim depends on (`uses`), replaced by the owner's feed (cache); this claim is itself superseded, by its restatement in the new terms -->
<!-- inactive-ok-file: CLAIM-250 CLAIM-1321 — Proposed or Superseded; the owner's feed, what a record should preserve through revision, and the assistant's refinement -->

# CLAIM-1302: A feed's memory is provenance, not cache

## The claim

A11: "memory shouldn't mean merely keeping a cache of previously generated
feed results. It means maintaining durable provenance for the decisions
and events that shaped the view. The difference is that a cache tells you
what was displayed. A memory can tell you why."

The model: "a versioned query plus an append-only history of editorial
actions. That separates the current output from the decisions and
historical states that produced it." And so "curation isn't just how we
navigate the scientific record. Curation becomes part of the scientific
record."

## Where the record meets it

What a memory keeps, on this reading, is what [CLAIM-250](CLAIM-250.md) says a developing
argument should preserve through revision: its accountability structure,
what was asserted, why, how it was challenged and what justified the
change. The record's own curation journal is curation kept as part of the
record, in A11's sense. [CLAIM-1321](CLAIM-1321.md) (the assistant's) divides the memory
further and says where a luria record keeps each part.

## What it does not say

Not that the history must be append-only in a luria record, which rewrites
its entries to stay true and leaves the history of what was written to git
([LU-DP-017](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-17)).

## Note of 2026-11-28: the exchange "Explain Questions Answer Game", U14–A29


The owner, at U17
(https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2):
"CLAIM-1302 is describing a feed with additional specific structure. a
"feed" is just a cache, we should come up with a new term the structure
claim-1302 is describing. the main property of a feed is just its memory.
maybe we could use the term "record" here". The owner's U14 had used "feed"
for a cache of what a position has received, and A28 §1 first read this
claim as describing a second function of one feed ("Feed as cache | Feed as
memory"). U17 makes them two things: the feed ([TERM-197](../terms.d/TERM-197.md)) and the record
([TERM-196](../terms.d/TERM-196.md)), bound by [DISTINCTION-007](../distinctions.d/DISTINCTION-007.md). On that reading this claim's
content survives as a claim about records, and A29 proposes the retitle
"Curatorial records preserve the provenance of selection". Neither the title
nor the status is changed here; restating the claim in the new term, and
whether "not cache" then still says anything about feeds, is the owner's
call.

## Note of 2026-12-07: out of hyperarticles, which its successor holds

Re-read at the owner's request under [ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md) as revised on 2026-12-07 (a
citation of a Superseded entry passes to its successor): Article 3 §6 of A45 states the proposition ([ADR-145](../decisions.d/ADR-145.md)); [CLAIM-1572](CLAIM-1572.md) restates the same content in the owner's terms of 2026-11-28. The passage
draws on nothing that [CLAIM-1572](CLAIM-1572.md) does not hold, and [CLAIM-1572](CLAIM-1572.md) is a member of hyperarticles, so
this entry leaves the work. The note is the assistant's (Claude, in this
session).

## Note of 2026-12-07: hyperarticles restored

At the owner's word of 2026-12-07: "retiring in the status should be
sufficient without modifying field values like this that might be useful
for reconstructing provenance". This entry was a member of hyperarticles
before it was superseded, so the work is restored to its `works:` as
provenance. The work's page leaves it out by status ([ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md)). Its
successor remains the in-force member that the work's citations pass to.
The note above that took the work out is left as written. The note is the
assistant's (Claude, in this session).
