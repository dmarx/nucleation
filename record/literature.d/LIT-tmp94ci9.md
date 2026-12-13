---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md)), from a course reading-list copy of the published OOPSLA ''04 pages 50-68; the ACM Digital Library served a bot check.'
title: 'A unified theory of garbage collection'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/1028976.1028982); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read in full the same day by a delegated reader for LEAD-tmp7hpp8
    (NOTE-tmpc8jq2, THEORY-tmpdwqgx); status Deferred to Active. Copy:
    https://web.eecs.umich.edu/~weimerw/2012-4610/reading/bacon-garbage.pdf,
    on a course reading list (ADR-074). The registered metadata is right:
    David F. Bacon, Perry Cheng and V.T. Rajan, IBM T.J. Watson Research
    Center, OOPSLA 2004 (Vancouver, 24-28 October 2004), pp. 50-68.
tags:
- software-engineering
date: '2026-12-13'
published: '2004-10-01'
doi: '10.1145/1028976.1028982'
first_author: 'Bacon'
keywords:
- 'garbage collection'
- 'tracing'
- 'reference counting'
implementations: []
summary: >-
  Bacon, Cheng and Rajan (OOPSLA 2004, pp. 50-68): tracing and reference
  counting compute one fix-point equation over the object graph, tracing
  its least and counting its greatest solution, which differ by exactly the
  cyclic garbage; every practical collector partitions memory and assigns
  tracing or counting to each partition and boundary, a write barrier or
  remembered set being counting, so that collecting any subset
  independently counts references at its boundary and leaves cycles that
  cross it. With a uniform cost model (collection cost, frequency, mutation
  overhead, space). Read in [NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md) for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpu0zl4 THEORY-tmpdwqgx — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 TERM-186 CLAIM-1395 — Proposed; the claims and term the reading bears on -->

# LIT-tmp94ci9: A unified theory of garbage collection

Bacon, D. F., Cheng, P., and Rajan, V. T. (2004). A unified theory of
garbage collection. *OOPSLA '04*, pp. 50-68. ACM.

Read in full: [NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md). The record's account of it: [THEORY-tmpdwqgx](../theory.d/THEORY-tmpdwqgx.md).

## Standing in the record

Registered and read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md). The original of the
forgetting line's contrast between tracing and reference counting
([CLAIM-1412](../claims.d/CLAIM-1412.md)): it carries the half about self-citing clusters
([ARG-tmpu0zl4](../arguments.d/ARG-tmpu0zl4.md)) and not the contrast with citation frequency. Its result
that collecting a subset is counting at the subset's boundary bears on
tiers and regional review passes ([TERM-186](../terms.d/TERM-186.md), [CLAIM-1395](../claims.d/CLAIM-1395.md), [LEAD-315](../leads.d/LEAD-315.md)).
