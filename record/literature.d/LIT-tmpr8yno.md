---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md)), from the Naval Postgraduate School''s Calhoun repository (hdl:10945/42162), a US Government work; pages 194-206.'
title: 'A unified approach to global program optimization'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/512927.512945); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read in full for LEAD-tmp7hpp8 (NOTE-tmpa3yrd, THEORY-tmpyuype). Status
    Active. Copy: Calhoun, the Naval Postgraduate School's DSpace repository,
    item hdl:10945/42162, reached through its REST interface (ADR-101).
    Citation corrected from the text: Gary A. Kildall, Computer Science
    Group, Naval Postgraduate School, Monterey; pages 194-206. The copy has
    no venue header; POPL 1973 and the month rest on Crossref. The
    registered summary is corrected: the paper's answer is the meet over all
    paths, which its iteration is proved to reach, and it treats live
    expressions, not dead-code elimination; the supplement on liveness and
    dead code is LIT-tmpqzqcl (ADR-114).
tags:
- software-engineering
- mathematics
date: '2026-12-13'
published: '1973-10-01'
doi: '10.1145/512927.512945'
first_author: 'Kildall'
keywords:
- 'dataflow analysis'
- 'lattice'
- 'program optimization'
implementations: []
summary: >-
  Kildall (POPL 1973, pp. 194-206): one worklist algorithm for global
  program analysis, parameterized by a local "optimizing function" for a
  straight-line block. Over a finite meet-semilattice, with a local
  function that distributes over the meet (his "homomorphism property"),
  the iteration halts, in any order, at the meet over all paths of the facts
  each path guarantees. Instances: constant propagation, common
  subexpressions, redundant register loads, and live-expression analysis
  run backward with union, which also picks the register to displace by
  distance to the next use. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) ([NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md),
  [THEORY-tmpyuype](../theory.d/THEORY-tmpyuype.md)).
---
<!-- inactive-ok-file: THEORY-tmpyuype — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# LIT-tmpr8yno: A unified approach to global program optimization

Gary A. Kildall, "A unified approach to global program optimization",
POPL 1973 (venue and month from Crossref; the copy has no venue header),
pp. 194-206. Read in full:
[NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md); the account: [THEORY-tmpyuype](../theory.d/THEORY-tmpyuype.md).

## Standing in the record

The source of the record's dataflow frame for the forgetting line
([QUESTION-552](../questions.d/QUESTION-552.md)): a local rule plus a global closure with termination and
order-independence guaranteed, and liveness as what licenses discarding a
value. Read beside Pfenning and Platzer's course notes ([LIT-tmpqzqcl](LIT-tmpqzqcl.md)) for
dead-code elimination.
