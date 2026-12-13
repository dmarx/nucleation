---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmph2o1v](../notes.d/NOTE-tmph2o1v.md)), from a course reading-list copy of the published pages 157-167; the ACM Digital Library served a bot check.'
title: 'Generation Scavenging: A non-disruptive high performance storage reclamation algorithm'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/800020.808261); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read for LEAD-tmp7hpp8 by a delegated reader, from the course copy
    https://people.cs.umass.edu/~emery/classes/cmpsci691s-fall2004/papers/p157-ungar.pdf
    (NOTE-tmph2o1v). `published:` corrected from Crossref's year-only
    1984-01-01 to April 1984, from the copy's ACM line "©1984 ACM
    0-89791-131-8/84/0400/0157"; no day is given. Venue per Crossref:
    Proceedings of the first ACM SIGSOFT/SIGPLAN software engineering
    symposium on Practical software development environments (SDE 1), pp.
    157-167. The registered summary's "old ones rarely" was corrected: old
    objects are not collected online at all but reclaimed offline.
tags:
- software-engineering
date: '2026-12-13'
published: '1984-04-01'
doi: '10.1145/800020.808261'
first_author: 'Ungar'
keywords:
- 'generational garbage collection'
- 'scavenging'
- 'tenuring'
- 'remembered set'
implementations: []
summary: >-
  Ungar (SDE 1, April 1984): Generation Scavenging, a measured two-generation
  collector, in Berkeley Smalltalk. New objects are copied at
  each scavenge from a remembered set of old objects that point to them;
  survivors of enough scavenges are tenured to an old space reclaimed only
  offline. On the Smalltalk-80 benchmarks it cut reclamation from 13 to
  1.5 percent of CPU time, with pauses under a third of a second. It names
  premature tenuring as the policy's failure. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmptwqrc THEORY-tmp2muzl — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1361 — Proposed; the claim the reading qualifies -->

# LIT-tmpoxvxq: Generation Scavenging: A non-disruptive high performance storage reclamation algorithm

Ungar, D. (1984). Generation Scavenging: A non-disruptive high performance
storage reclamation algorithm. In Proceedings of the First ACM
SIGSOFT/SIGPLAN Software Engineering Symposium on Practical Software
Development Environments, 157-167. ACM.

Read: [NOTE-tmph2o1v](../notes.d/NOTE-tmph2o1v.md). The record's account of it: [THEORY-tmp2muzl](../theory.d/THEORY-tmp2muzl.md).

## Standing in the record

Registered and read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md), against
[CLAIM-1361](../claims.d/CLAIM-1361.md)'s borrowing of the generational hypothesis. It carries the
software original and its economics, and shows that the saving comes from
a scavenge's cost growing with survivors, which a record's review of young
entries does not share ([ARG-tmptwqrc](../arguments.d/ARG-tmptwqrc.md)). Its tenuring problem names a failure
[LEAD-294](../leads.d/LEAD-294.md) could measure.
