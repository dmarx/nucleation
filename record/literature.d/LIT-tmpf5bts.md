---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md)), pp. 98-105, from a course readings folder at the University of Michigan.'
title: 'Register allocation & spilling via graph coloring'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/800230.806984); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read in full for LEAD-tmp7hpp8 (NOTE-tmp7jf4l, THEORY-tmprh1iu). Status
    Active. Copy:
    https://web.eecs.umich.edu/~mahlke/courses/583f18/reading/chaitin82.pdf,
    course readings (ADR-074), with the ACM permission notice. Citation
    confirmed from the text: G. J. Chaitin, IBM Research, Yorktown Heights;
    pages 98-105; the ACM code 0-89791-074-5/82/006/0098 agrees with June
    1982. The registered summary was right; it is sharpened to the spill rule
    the paper states.
tags:
- software-engineering
date: '2026-12-13'
published: '1982-06-01'
doi: '10.1145/800230.806984'
first_author: 'Chaitin'
keywords:
- 'register allocation'
- 'spilling'
- 'graph coloring'
implementations: []
summary: >-
  Chaitin (SIGPLAN Symposium on Compiler Construction 1982, pp. 98-105):
  register allocation by coloring the graph of symbolic registers that are
  live at once. Nodes with fewer neighbours than registers are removed
  safely; when none remain, the allocator spills to storage the node whose
  frequency-weighted cost of stores and reloads, divided by its degree, is
  least, counting recomputation and removed copies, then rebuilds the graph
  and repeats. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) ([NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md), [THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md)).
---
<!-- inactive-ok-file: THEORY-tmprh1iu — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1403 CLAIM-1365 — Proposed; the claims this reading bears on most -->

# LIT-tmpf5bts: Register allocation & spilling via graph coloring

G. J. Chaitin, "Register allocation & spilling via graph coloring",
SIGPLAN Symposium on Compiler Construction, June 1982 (venue from
Crossref; the pages print none), pp. 98-105. Read in full: [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md); the account:
[THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md).

## Standing in the record

The literal case of demotion under a capacity limit: what leaves fast
storage while staying in force, chosen by recovery cost per unit of
contention relieved ([CLAIM-1403](../claims.d/CLAIM-1403.md), [CLAIM-1365](../claims.d/CLAIM-1365.md)).
