---
number: 1573
status: Proposed
formerly:
- CLAIM-tmpwiyyr
title: Only judgements need keeping in a feed's record
short_label: "Log only feed judgements"
statement: >-
  A record of a feed divides into the history of the feed's data, of its
  definition and of its decisions; where the feed is a deterministic query,
  why an object was included follows from the first two as its
  why-provenance, so only judgements, such as an editor's tag or an owner's
  ruling, must be kept as events, and a luria record keeps them in its
  sources while its generated views, which are feeds over it, keep none
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A deterministic view, with its data and its definition versioned, for
  which why an object was included at some past state cannot be recovered
  from those two histories; or a luria record whose generated views hold
  a judgement that no source does.
tags:
- databases
- software-engineering
date: '2026-11-28'
line:
- records-of-inquiry
- record-as-apparatus
- scholarly-publishing
rests_on:
- CLAIM-1572
grounds:
- THEORY-367
complements:
- CLAIM-1344
uses:
- TERM-196
- TERM-197
summary: >-
  [CLAIM-1321](CLAIM-1321.md) restated in the owner's terms of U17 of the exchange "Explain
  Questions Answer Game" (2026-11-28): a feed is a cache, and what must be
  kept of its history is a record. A29 proposed applying [CLAIM-1321](CLAIM-1321.md)'s
  decomposition "to recordkeeping"; this does so and changes nothing else.
  The restatement was made at the owner's request, to demonstrate the
  recommendation. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations TERM-177 — Proposed or Superseded; the restatements of two hyperarticle claims in the owner's terms of 2026-11-28, and what they replace -->
<!-- pattern-ok-file: retired-citations CLAIM-1321, CLAIM-1344, CLAIM-1304, CLAIM-1242 — Proposed or Superseded; the claim this restates, its premise, the owner's journal, A's tag, the assistant's claim on the host, and the owner's terms -->

# CLAIM-1573: Only judgements need keeping in a feed's record

## What changed from [CLAIM-1321](CLAIM-1321.md)

Only the terms. [CLAIM-1321](CLAIM-1321.md) spoke of "feed memory" in [TERM-177](../terms.d/TERM-177.md)'s sense, a
view with a memory. On the owner's U17 a feed is a cache ([TERM-197](../terms.d/TERM-197.md)),
and the structured memory the claim is about is a record ([TERM-196](../terms.d/TERM-196.md)).
The derivation, the defeater and the warrant carry over word for word
where the terms allow.

## The claim

**Three histories.** A feed's state at a time is fixed by the data then,
the definition then, and any judgements made into it then. A record of the
feed can keep each.

**The first two suffice for a query.** If the feed is a deterministic
function of its data and definition, then given both histories, its state
at any past time can be recomputed, and why each object was in it can be
read off the derivation. For positive relational queries that "why" is
the object's why-provenance: the minimal sets of source facts from which
the query still derives it ([THEORY-367](../theory.d/THEORY-367.md), Buneman, Khanna and Tan). A cache
of past outputs, which is what the feed itself keeps, adds nothing to that
except speed. A ranking that reads engagement, or a random draw, is
deterministic only once those inputs are counted as data.

**Judgements must be kept.** An editor's tag, a review or an owner's
ruling is not derived from anything the feed holds. If it is not kept in
the record as an event, with author, target and reason ([CLAIM-1304](CLAIM-1304.md)), the
why is lost.

**A luria record.** Its data are the sources, kept with their history in
git. Its definition is `luria.yaml`, whose changes are decided in ADRs and
kept in git. Its judgements are written into the sources themselves, as
history notes and journal entries, so far as they have been filed. These
are statuses, rulings, the voice each entry is filed in, and the curation
entries saying what was filed and why. The owner's choices are first
written on the host, in pull-request descriptions ([CLAIM-1242](CLAIM-1242.md)). Its
generated views are rebuilt by `luria index` and hold no hand-written
file. They are feeds over the record, in the owner's U17 sense: each
keeps only what it shows, and its git history is a cache of past
outputs. The record taken whole is a record in [TERM-196](../terms.d/TERM-196.md)'s sense, and
none of its views is.

## Is a journal a record?

The owner's [CLAIM-1344](CLAIM-1344.md) makes a journal "a feed over editors". On this
account, what a journal must keep is attributable judgements, kept as
events, with its rule for combining them declared. That is a record over
editors, which readers consume as a feed. [CLAIM-1344](CLAIM-1344.md) is the owner's, in
the owner's words, and is not restated here; its note of 2026-11-28 says
what U17 changes for it.

## What it does not say

Not that judgements are arbitrary, only that they are not derivable from
what the feed holds.
