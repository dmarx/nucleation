---
status: Active
title: 'feed (cache)'
statement: >-
  feed: a view on a record that manages the availability of the record's
  content to the consumers downstream of it, and so is functionally a
  cache from their perspective; the persistence and provenance of the
  items are the record's (TERM-tmpcxbrk), not the feed's, and a feed may
  or may not publish provenance to its consumers
version: 3
history:
- version: 2
  date: '2026-11-28'
  note: >-
    Adopted, superseding TERM-177, at the owner's request of 2026-11-28 to
    demonstrate the recommendation: the term is the owner's own
    correction, so it replaces the owner's earlier definition rather than
    rivalling it. Merging this is the owner's adoption.
- version: 3
  date: '2026-11-29'
  note: >-
    Restated at the owner's review of dmarx/nucleation#889, 2026-11-29:
    "importantly: the 'cache' is a *view* on a *record*. the persistence
    and provenance of the items isn't the feed's problem: it's the
    record's. The feed is a 'cache' to the extent that it manages
    availability for its downstream consumers, so from their perspective
    it is functionally a cache, and might or might not publish
    provenance information to those consumers." The old statement made
    the feed a memory of its own that retains content with no account of
    why; a feed is now a view on a record, responsible for availability,
    with persistence and provenance on the record. The old statement
    read: "feed: a cache; the content a position in a network has
    received over a window of time, retained so that it stays available
    to be consumed, with no account of why any item entered it; its one
    defining property is its memory, and the structure that would make
    that memory's formation reconstructible belongs to a record (TERM-
    tmpcxbrk), not to the feed".
tags:
- information-retrieval
- databases
date: '2026-11-28'
line:
- records-of-inquiry
- organizational-affect
summary: >-
  The owner's correction at U17 of the exchange "Explain Questions Answer
  Game" (ChatGPT, 2026-11-28): "[CLAIM-1302](../claims.d/CLAIM-1302.md) is describing a feed with
  additional specific structure. a "feed" is just a cache, we should come
  up with a new term the structure claim-1302 is describing. the main
  property of a feed is just its memory." It narrows the owner's own
  [TERM-177](TERM-177.md) ("A 'view' (with a memory) over data"), whose gloss, A11's in
  the exchange "Hyper article interpretation", added a history of "what it
  contained and why"; the why is what U17 removes. A29's wording, "A cache
  of content accumulated through an ongoing process of encounter or
  delivery", is A's. Filed in the owner's voice; adopting it is the owner's call; it
  supersedes TERM-177 (2026-11-28).
---
<!-- inactive-ok-file: CLAIM-tmpb476o CLAIM-tmpwiyyr — Proposed or Superseded; the restatements of two hyperarticle claims in the owner's terms of 2026-11-28, and what they replace -->
<!-- inactive-ok-file: CLAIM-1302 CLAIM-1321 CLAIM-1344 CLAIM-tmppiv05 CLAIM-tmptpeh3 DISTINCTION-tmpz91qv TERM-177 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# TERM-tmpe1umo: feed (cache)

## Definition

The owner, U17 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2):
"a "feed" is just a cache ... the main property of a feed is just its
memory." The owner's U14 had already used the word so: a node's feed "is
effectively a cache of information their position in the network has
encountered over some time window".

A29 (A's) states it as "A cache of content accumulated through an ongoing
process of encounter or delivery", and: "A feed need not know why something
entered it, where it originated or what judgments contributed to its
inclusion. It needs only to retain content over some interval, making that
content available for subsequent consumption."

The job it does: it is the term the minimal network model of U14 is stated
in ([CLAIM-tmppiv05](../claims.d/CLAIM-tmppiv05.md)). That model needs a feed's retention, its arrival rate
and its sampling rate ([CLAIM-tmptpeh3](../claims.d/CLAIM-tmptpeh3.md)), and nothing about the provenance of
what it holds.

## Note of 2026-11-29: a view on a record

The owner, reviewing this term: "importantly: the "cache" is a *view* on a *record*. the persistence and provenance of the items isn't the feed's problem: it's the record's. The feed is a "cache" to the extent that it manages availability for its downstream consumers, so from their perspective it is functionally a cache, and might or might not publish provenance information to those consumers."

So the feed is not a second kind of memory beside the record. It is a view
on one, and what it manages is availability: which items its consumers can
reach, and when. That is why it is a cache from their side. Whether it also
tells them where an item came from is a choice the feed makes, not part of
what a feed is. This brings back the "view" of the owner's earlier [TERM-177](TERM-177.md)
("A 'view' (with a memory) over data"); what stays dropped is A11's gloss,
which put the history of why on the feed.

## What it replaces

[TERM-177](TERM-177.md), the owner's earlier definition, is a view with a memory. Its
gloss, which was A's and not the owner's, keeps "what it contained and
why". This term keeps the memory and drops the why. The two could not both
be adopted for the same use. Since this one is the owner's own correction,
it supersedes [TERM-177](TERM-177.md) (2026-11-28). The hyperarticle claims stated in
[TERM-177](TERM-177.md) are restated where they need the why:

- [CLAIM-1302](../claims.d/CLAIM-1302.md) as [CLAIM-tmpb476o](../claims.d/CLAIM-tmpb476o.md);
- [CLAIM-1321](../claims.d/CLAIM-1321.md) as [CLAIM-tmpwiyyr](../claims.d/CLAIM-tmpwiyyr.md).

Both successors are stated with [TERM-tmpcxbrk](TERM-tmpcxbrk.md). [CLAIM-1344](../claims.d/CLAIM-1344.md), the owner's
"journal as a feed over editors", keeps its words; its note of 2026-11-28
says what this term changes for it.

## Distinctions

From a record ([TERM-tmpcxbrk](TERM-tmpcxbrk.md)), by what each is responsible for (availability against persistence and provenance):
[DISTINCTION-tmpz91qv](../distinctions.d/DISTINCTION-tmpz91qv.md). A29: "a record can be consumed as a feed, and a feed
can be augmented with recordkeeping. Neither needs to be identified with the
other."

## Note of 2026-11-29: what holds it back


It rivals [TERM-177](TERM-177.md), which is not Superseded, and [CLAIM-1302](../claims.d/CLAIM-1302.md), [CLAIM-1321](../claims.d/CLAIM-1321.md)
and [CLAIM-1344](../claims.d/CLAIM-1344.md) still use [TERM-177](TERM-177.md)'s sense, in which a feed keeps why each
item entered it ("A feed's memory is provenance, not cache"). The owner's
U17 favours this term; the missing step is the ruling that supersedes
[TERM-177](TERM-177.md) and restates those three claims in [TERM-tmpcxbrk](TERM-tmpcxbrk.md) where they need
the why.
