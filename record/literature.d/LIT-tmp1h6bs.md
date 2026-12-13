---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmpech7c](../notes.d/NOTE-tmpech7c.md)), from the published OOPSLA ''97 pages 176-183 on AMiner, a scholarly third-party site ([ADR-074](../decisions.d/ADR-074.md)); the ACM Digital Library served a bot check.'
title: 'Ephemerons: a new finalization mechanism'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/263698.263733); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read for LEAD-tmp7hpp8 by a delegated reader, from
    https://static.aminer.org/pdf/PDF/000/522/273/ephemerons_a_new_finalization_mechanism.pdf
    (NOTE-tmpech7c). The DOI kept, 10.1145/263698.263733, is Crossref's
    record for the OOPSLA '97 proceedings, whose ISBN (0-89791-908-4) the
    copy's own ACM line carries; the same pages are also printed in ACM
    SIGPLAN Notices 32(10), DOI 10.1145/263700.263733. Author Barry Hayes
    (PlaceWare); the paper states that "George Bosworth invented ephemerons
    and designed the algorithms presented in this paper".
tags:
- software-engineering
date: '2026-12-13'
published: '1997-10-09'
doi: '10.1145/263698.263733'
first_author: 'Hayes'
keywords:
- 'ephemeron'
- 'weak reference'
- 'finalization'
implementations: []
summary: >-
  Hayes (OOPSLA '97), describing George Bosworth's design: ephemerons,
  key-value associations whose value is traced only after the key has been
  reached by a route not through ephemerons, so that a three-phase trace
  reports to the application every association no query from outside the
  tables can reach, which weak pairs fail to do when a value refers back
  to its key. Assumes the tables' keys cannot be enumerated. Read for
  [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpvs75s THEORY-tmpex58u — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1389 — Proposed; the claim the reading bears on -->

# LIT-tmp1h6bs: Ephemerons: a new finalization mechanism

Hayes, B. (1997). Ephemerons: a new finalization mechanism. In Proceedings
of the 12th ACM SIGPLAN Conference on Object-Oriented Programming,
Systems, Languages, and Applications (OOPSLA '97), 176-183. ACM. Also in
ACM SIGPLAN Notices 32(10). The mechanism is George Bosworth's, as the
paper states.

Read: [NOTE-tmpech7c](../notes.d/NOTE-tmpech7c.md). The record's account of it: [THEORY-tmpex58u](../theory.d/THEORY-tmpex58u.md).

## Standing in the record

Registered and read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md), as the source of
the ephemeron [CLAIM-1389](../claims.d/CLAIM-1389.md) cites. It gives a retention requirement
conditional on another object's liveness, computed to a fixed point
([ARG-tmpvs75s](../arguments.d/ARG-tmpvs75s.md)), and states the condition under which it is sound, that the
table's keys cannot be enumerated, which a record does not meet.
