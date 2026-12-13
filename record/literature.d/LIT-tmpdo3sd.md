---
status: Unfetched
status_note: 'Located 2026-12-13 at https://dl.acm.org/doi/pdf/10.1145/358141.358147 (the publisher''s copy, open per OpenAlex); not fetched: HTTP 403 with a Cloudflare challenge ("Just a moment..."). Read instead: the authors'' 1981 memo, [LIT-tmp5cmir](LIT-tmp5cmir.md) ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md)).'
title: 'A real-time garbage collector based on the lifetimes of objects'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/358141.358147); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Sought for LEAD-tmp7hpp8 by a delegated reader. The publisher's PDF at
    https://dl.acm.org/doi/pdf/10.1145/358141.358147 served a Cloudflare
    challenge on 2026-12-13 (ADR-053); not retried. CiteSeerX entries listed
    by OpenAlex were not tried, since their PDF links redirect to
    web.archive.org, which this session cannot reach. The authors' revised
    MIT A.I. Memo 569A (October 1981) was read from MIT DSpace instead and
    registered as its own work, LIT-tmp5cmir (ADR-114). Authors Henry
    Lieberman and Carl E. Hewitt, CACM 26(6):419-429, June 1983 (pages from
    Hayes 1997, LIT-tmp1h6bs, p. 181). The registered summary said it was
    "the first generational collector, collecting regions by age on the
    observation that young objects die sooner"; the memo version is a
    proposal, and calls the premise a "plausible assumption" awaiting
    measurement, not an observation reported.
tags:
- software-engineering
date: '2026-12-13'
published: '1983-06-01'
doi: '10.1145/358141.358147'
first_author: 'Lieberman'
keywords:
- 'generational garbage collection'
- 'object lifetimes'
implementations: []
summary: >-
  Lieberman and Hewitt (CACM 26(6), June 1983): the first proposal of
  generational garbage collection, a real-time copying collector that
  condemns young regions often and old ones seldom, with entry tables for
  pointers from older to younger objects. Not fetched (Cloudflare
  challenge); read in its 1981 memo version, [LIT-tmp5cmir](LIT-tmp5cmir.md), which presents
  it as a proposal whose lifetime premise awaits measurement. Registered
  for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: THEORY-tmp89gzb — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1361 — Proposed; the claim this work was registered to read against -->

# LIT-tmpdo3sd: A real-time garbage collector based on the lifetimes of objects

Lieberman, H., and Hewitt, C. (1983). A real-time garbage collector based
on the lifetimes of objects. Communications of the ACM, 26(6), 419-429.

Not read: the publisher's copy served a bot check (see the status note).

## Standing in the record

Registered for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md), as the origin of
generational collection, against [CLAIM-1361](../claims.d/CLAIM-1361.md). It is read through its
earlier version, MIT A.I. Memo 569A of October 1981 ([LIT-tmp5cmir](LIT-tmp5cmir.md),
[NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md), [THEORY-tmp89gzb](../theory.d/THEORY-tmp89gzb.md)), which stands in for its design: regions by
generation, condemnation falling with age, entry tables for pointers from
older to younger objects and for weak pointers. The memo is a proposal
without measurements, and says the lifetime premise must "await actual
implementation and measurement"; whether the 1983 text adds measurements or
changes the design is unknown until it is read.
