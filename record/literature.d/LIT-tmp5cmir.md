---
status: Active
status_note: 'Read 2026-12-13 ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md)) from MIT DSpace, as a stand-in for the CACM 1983 article ([LIT-tmpdo3sd](LIT-tmpdo3sd.md)), which was Unfetched.'
title: 'A Real Time Garbage Collector Based on the Lifetimes of Objects (MIT A.I. Memo 569A)'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Registered and read as a stand-in (ADR-114) for Lieberman and Hewitt's
    CACM article of 1983 (LIT-tmpdo3sd), whose publisher copy at
    dl.acm.org served a Cloudflare challenge. This is the authors' revised
    MIT A.I. Laboratory memo, No. 569A, October 1981, 38 pages, in MIT's
    DSpace (handle 1721.1/6335), reached through DSpace's documented REST
    interface (ADR-101). Metadata from the memo's title page and DSpace's
    record (dc.identifier.other AIM-569a, dc.date.issued 1981-10-01). Hayes
    (1997, LIT-tmp1h6bs, p. 181) gives the lineage of the CACM paper: "Also
    report TM-184, Laboratory for Computer Science, MIT, Cambridge, MA, July
    1980 and AI Lab Memo 569, 1981."
tags:
- software-engineering
date: '2026-12-13'
published: '1981-10-01'
url: 'https://hdl.handle.net/1721.1/6335'
first_author: 'Lieberman'
keywords:
- 'generational garbage collection'
- 'object lifetimes'
- 'real-time garbage collection'
- 'weak pointers'
implementations: []
summary: >-
  Lieberman and Hewitt's revised memo (MIT A.I. Memo 569A, October 1981),
  an earlier version of their CACM 1983 paper: a proposal, without
  measurements, for a real-time copying collector that divides memory into
  small regions by generation, condemns young regions often and old ones
  seldom on the stated hypothesis that young regions hold most garbage, and
  routes the rare pointers from older to younger objects (and weak
  pointers) through per-region entry tables so that condemning a young
  region needs only younger memory scanned. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) as a
  stand-in for [LIT-tmpdo3sd](LIT-tmpdo3sd.md).
---
<!-- inactive-ok-file: THEORY-tmp89gzb — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# LIT-tmp5cmir: A Real Time Garbage Collector Based on the Lifetimes of Objects (MIT A.I. Memo 569A)

Lieberman, H., and Hewitt, C. (1981). A Real Time Garbage Collector Based
on the Lifetimes of Objects. A.I. Memo No. 569A (revised), Artificial
Intelligence Laboratory, Massachusetts Institute of Technology, October
1981. 38 pp.

Read: [NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md). The record's account of it: [THEORY-tmp89gzb](../theory.d/THEORY-tmp89gzb.md).

## Standing in the record

Registered and read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md), as a stand-in for
the CACM 1983 version ([LIT-tmpdo3sd](LIT-tmpdo3sd.md)), which the record could not fetch. It
stands in for the design: regions by generation, condemnation falling with
age, entry tables for forward-in-time and weak pointers. It is a proposal,
and it says the lifetime premise awaits measurement; whether the 1983 text
adds measurements or changes the design is unknown.
