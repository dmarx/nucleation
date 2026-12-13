---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmp2lth6](../notes.d/NOTE-tmp2lth6.md)): Lectures 4 and 5 of CMU 15-411, Fall 2013, from the course site.'
title: 'Lecture notes on liveness analysis and dataflow analysis (15-411 Compiler Design)'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Registered and read as a supplement to Kildall (LIT-tmpr8yno), for
    liveness and dead-code elimination, which that paper does not treat
    (ADR-114), on LEAD-tmp7hpp8. Two lecture-note PDFs on the course site,
    linked from its schedule page: Lecture 4, "Liveness Analysis",
    September 5, 2013, 11 pp.,
    https://www.cs.cmu.edu/~fp/courses/15411-f13/lectures/04-liveness.pdf;
    Lecture 5, "Dataflow Analysis", September 10, 2013, 10 pp.,
    https://www.cs.cmu.edu/~fp/courses/15411-f13/lectures/05-dataflow.pdf.
    Course pages, lawful to read (ADR-074, ADR-113). Not held before: the
    tree and every remote head were searched for "15-411" and the titles.
tags:
- software-engineering
date: '2026-12-13'
published: '2013-09-05'
url: 'https://www.cs.cmu.edu/~fp/courses/15411-f13/schedule.html'
first_author: 'Pfenning'
keywords:
- 'liveness analysis'
- 'neededness'
- 'dead code elimination'
- 'dataflow analysis'
- 'reaching definitions'
implementations: []
summary: >-
  Frank Pfenning and André Platzer's lecture notes for CMU 15-411 Compiler
  Design (Fall 2013), Lectures 4 and 5: liveness stated as inference rules
  saturated to a fixed point, undecidable and so approximated; liveness
  keeps a variable whose value only feeds itself, so dead-code elimination
  needs neededness, seeded from instructions that have an effect and
  propagated only through uses whose result is needed; and reaching
  definitions. Read beside Kildall ([LIT-tmpr8yno](LIT-tmpr8yno.md)) for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md)
  ([NOTE-tmp2lth6](../notes.d/NOTE-tmp2lth6.md), [THEORY-tmpvprs2](../theory.d/THEORY-tmpvprs2.md)).
---
<!-- inactive-ok-file: THEORY-tmpvprs2 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1412 — Proposed; the claim whose reading relies on these notes -->

# LIT-tmpqzqcl: Lecture notes on liveness analysis and dataflow analysis (15-411 Compiler Design)

Frank Pfenning and André Platzer, 15-411 Compiler Design, Carnegie Mellon
University, Fall 2013: "Lecture Notes on Liveness Analysis" (Lecture 4,
September 5, 2013) and "Lecture Notes on Dataflow Analysis" (Lecture 5,
September 10, 2013). Read in full: [NOTE-tmp2lth6](../notes.d/NOTE-tmp2lth6.md); the account:
[THEORY-tmpvprs2](../theory.d/THEORY-tmpvprs2.md).

## Standing in the record

A supplement ([ADR-114](../decisions.d/ADR-114.md)): the record's account of the difference between
what is used and what is needed, on which its reading of root-relative
liveness ([CLAIM-1412](../claims.d/CLAIM-1412.md)) relies.
