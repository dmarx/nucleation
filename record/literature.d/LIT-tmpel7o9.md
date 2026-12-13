---
status: Active
status_note: 'Read 2026-12-13 ([NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md)), from a course copy of the author''s manuscript of the IWMM 1992 paper (LLNCS footnote), not the longer ACM Computing Surveys draft.'
title: 'Uniprocessor garbage collection techniques'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1007/BFb0017182); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read the same day by a delegated reader for LEAD-tmp7hpp8
    (NOTE-tmp4uqhb, THEORY-tmp0lsym); status Deferred to Active. Copy:
    https://users.dcc.uchile.cl/~etanter/CC5116/gcsurvey.pdf, a course page
    (ADR-074), the author's manuscript of this paper (its footnote: "This
    paper will appear in the proceedings of the 1992 International Workshop
    on Memory Management (St. Malo, France, September 1992) in the
    Springer-Verlag Lecture Notes in Computer Science series"). The longer
    draft "[Submitted to ACM Computing Surveys]", which most mirrors carry,
    is a different text and was not used. Metadata: title, author
    (University of Texas at Austin) and LNCS 637 are right; OpenAlex's year
    2005 is the Springer ebook date, so `published:` stays 1992-09-01. The
    page range was not checked against the printed volume.
tags:
- software-engineering
date: '2026-12-13'
published: '1992-09-01'
doi: '10.1007/BFb0017182'
first_author: 'Wilson'
keywords:
- 'garbage collection'
- 'survey'
implementations: []
summary: >-
  Wilson (IWMM 1992, LNCS 637): an introductory survey of uniprocessor
  collectors, reference counting, mark-sweep, mark-compact, copying and the
  treadmill; incremental tracing through tricolor marking with read or
  write barriers (snapshot-at-beginning, incremental update); and
  generational collection, remembering old-to-new pointers. Its theses: a
  collector frees only what no legal future action can reach, every
  strategy trades space for detection work, and constant factors and
  locality decide among collectors. Parallel, distributed and conservative
  collection and weak pointers are out of scope. Read in [NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md) for
  [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpnjs8j ARG-tmpy5jte THEORY-tmp0lsym — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1395 — Proposed; the claim the reading qualifies -->

# LIT-tmpel7o9: Uniprocessor garbage collection techniques

Wilson, P. R. (1992). Uniprocessor garbage collection techniques. In the
proceedings of the 1992 International Workshop on Memory Management (St.
Malo, France), LNCS 637. Springer-Verlag.

Read: [NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md), from the author's manuscript of this paper. The
record's account of it: [THEORY-tmp0lsym](../theory.d/THEORY-tmp0lsym.md).

## Standing in the record

Registered and read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md), for the costs and
vocabulary of garbage collection. It states the premise of a collector's
guarantee, that garbage cannot be reached again, which a record lacks
([ARG-tmpy5jte](../arguments.d/ARG-tmpy5jte.md)), and which pointers generational collectors remember, which
qualifies [CLAIM-1395](../claims.d/CLAIM-1395.md)'s borrowing ([ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md)). The longer draft of the
same survey submitted to ACM Computing Surveys is a different text and is
not registered.
