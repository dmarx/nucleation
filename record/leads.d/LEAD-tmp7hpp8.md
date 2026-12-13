---
status: Open
title: 'Read the garbage-collection, compiler, belief-revision and cognitive literatures on forgetting, for a theory of productive pruning that the record''s forgetting claims can rest on'
stage: specified
delegation: agent
method:
- reading
urgency: high
priority: 20
tags:
- software-engineering
- epistemology
- cognition
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
advances:
- QUESTION-552
- CLAIM-1412
- CLAIM-1361
- CLAIM-1389
- CLAIM-1448
- CLAIM-1365
- CLAIM-1427
- CLAIM-1440
- TERM-186
- CLAIM-1368
- CLAIM-1594
- CLAIM-1455
- CLAIM-758
summary: >-
  The owner, on 2026-12-13: "Something I think is currently underdeveloped
  on the record is something resembling a theory of productive information
  culling/pruning/forgetting. I was thinking the compiler literature might
  help us flesh that out. maybe we should also be looking at garbage
  collection theory." The forgetting line under QUESTION-552 holds about
  fifteen claims, most of them A's from one exchange and argued by analogy
  to garbage collection and caching, none with a literature `grounds`; its
  leads are all empirical, operational or formal. This lead reads the
  sources of those analogies, in four strands, and then says which claims
  survive them. Urgency high at the owner's request. The plan is the
  assistant's (Claude, in this session); the owner approved it ("make it
  so").
---
<!-- inactive-ok-file: CLAIM-1361 CLAIM-1365 CLAIM-1368 CLAIM-1389 CLAIM-1412 CLAIM-1448 LIT-3271 LIT-3310 LIT-tmp1h6bs LIT-tmp94ci9 LIT-tmpdo3sd LIT-tmpel7o9 LIT-tmpf5bts LIT-tmpi6yze LIT-tmpoxvxq LIT-tmpprimi LIT-tmpq1jm6 LIT-tmpq9pph LIT-tmpr8yno LIT-tmprudn6 LIT-tmpxnb1l QUESTION-289 TERM-186 — Proposed or newly registered; the works this lead reads and the claims it reads them against -->

# LEAD-tmp7hpp8: Read the garbage-collection, compiler, belief-revision and cognitive literatures on forgetting, for a theory of productive pruning that the record's forgetting claims can rest on

## Why

Crafting Interpreters (LIT-tmpa4ids), read the same day, gave the record
its first literal account of a garbage collector, and qualified
CLAIM-1412 (roots the collector cannot see). The line's claims borrow
tracing against counting (CLAIM-1412), generations (CLAIM-1361), weak
relations (CLAIM-1389, CLAIM-1448), tiers (TERM-186, CLAIM-1365) and
correction-safe condensation (CLAIM-1427) without having read where these
come from. Of caching, only Sleator and Tarjan is read (LIT-1093,
NOTE-903); ARC and TinyLFU are registered and unread (LIT-3310,
LIT-3271), and are outside this lead's plan. Belief
revision is read (LIT-1050, NOTE-874, THEORY-347, THEORY-353) but tied
only to QUESTION-289 and QUESTION-105, not to this line.

## The plan

Read in four strands, one reader per strand or half-strand, each against
the claims named.

1. **Garbage collection.**
   - Bacon, Cheng and Rajan 2004 (LIT-tmp94ci9): tracing and counting as
     duals. Against CLAIM-1412's contrast.
   - Dijkstra et al. 1978 (LIT-tmpq9pph): collecting while the program
     runs; the tricolor invariant. Against pruning a record while filing
     continues.
   - Lieberman and Hewitt 1983 (LIT-tmpdo3sd) and Ungar 1984
     (LIT-tmpoxvxq): generations. Against CLAIM-1361.
   - Hayes 1997 (LIT-tmp1h6bs): ephemerons, conditional liveness. Against
     CLAIM-1389 and CLAIM-1448.
   - Wilson 1992 (LIT-tmpel7o9): the survey, for costs and vocabulary.
2. **Compiler analyses.**
   - Kildall 1973 (LIT-tmpr8yno): dataflow as a lattice fixed point,
     the frame of liveness and dead-code elimination. Against CLAIM-1389's
     propagation to a fixed point.
   - Weiser 1984 (LIT-tmpq1jm6): slicing, keeping only what can affect a
     criterion. Against pruning relative to declared roots.
   - Chaitin 1982 (LIT-tmpf5bts): spilling under register pressure.
     Against TERM-186's tiers and CLAIM-1440.
3. **Belief revision.**
   - Harman 1986 (LIT-tmprudn6): clutter avoidance, and not keeping
     track of justifications. The copy is likely the obstacle.
   - AGM (LIT-1050, already read): reread NOTE-874 against CLAIM-1427 and
     the recovery postulate; no new reading.
4. **Adaptive forgetting in cognition.**
   - Anderson and Schooler 1991 (LIT-tmpxnb1l): retention tracks need
     probability. Against CLAIM-1368 and CLAIM-1594.
   - Bjork and Bjork 1992 (LIT-tmpi6yze): storage against retrieval
     strength. Against CLAIM-1365 and TERM-186.
   - Richards and Frankland 2017 (LIT-tmpprimi): forgetting for
     generalization. Against CLAIM-1455 and CLAIM-758.

Each reading is filed as read-and-file steps 5-9 say: LIT, NOTE, THEORY,
dated notes, relations where a reading is evidence.

## Done when

Every work is read or its copy's obstacle recorded, the readings are
filed, and a closing note on QUESTION-552 says, claim by claim, which of
the line's borrowings the sources carry, which they qualify, and what
theory of productive forgetting the four strands together suggest, with
what is offered to the owner rather than filed (read-and-file step 12).
