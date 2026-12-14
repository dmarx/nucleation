---
status: Done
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
  collection theory." The forgetting line under [QUESTION-552](../questions.d/QUESTION-552.md) holds about
  fifteen claims, most of them A's from one exchange and argued by analogy
  to garbage collection and caching, none with a literature `grounds`; its
  leads are all empirical, operational or formal. This lead reads the
  sources of those analogies, in four strands, and then says which claims
  survive them. Urgency high at the owner's request. The plan is the
  assistant's (Claude, in this session); the owner approved it ("make it
  so").
---
<!-- inactive-ok-file: CLAIM-1361 CLAIM-1365 CLAIM-1368 CLAIM-1389 CLAIM-1412 CLAIM-1448 TERM-186 — Proposed or newly registered; the works this lead reads and the claims it reads them against -->

# LEAD-tmp7hpp8: Read the garbage-collection, compiler, belief-revision and cognitive literatures on forgetting, for a theory of productive pruning that the record's forgetting claims can rest on

## Why

Crafting Interpreters ([LIT-tmpa4ids](../literature.d/LIT-tmpa4ids.md)), read the same day, gave the record
its first literal account of a garbage collector, and qualified
[CLAIM-1412](../claims.d/CLAIM-1412.md) (roots the collector cannot see). The line's claims borrow
tracing against counting ([CLAIM-1412](../claims.d/CLAIM-1412.md)), generations ([CLAIM-1361](../claims.d/CLAIM-1361.md)), weak
relations ([CLAIM-1389](../claims.d/CLAIM-1389.md), [CLAIM-1448](../claims.d/CLAIM-1448.md)), tiers ([TERM-186](../terms.d/TERM-186.md), [CLAIM-1365](../claims.d/CLAIM-1365.md)) and
correction-safe condensation ([CLAIM-1427](../claims.d/CLAIM-1427.md)) without having read where these
come from. Of caching, only Sleator and Tarjan is read ([LIT-1093](../literature.d/LIT-1093.md),
[NOTE-903](../notes.d/NOTE-903.md)); ARC and TinyLFU are registered and unread ([LIT-3310](../literature.d/LIT-3310.md),
[LIT-3271](../literature.d/LIT-3271.md)), and are outside this lead's plan. Belief
revision is read ([LIT-1050](../literature.d/LIT-1050.md), [NOTE-874](../notes.d/NOTE-874.md), [THEORY-347](../theory.d/THEORY-347.md), [THEORY-353](../theory.d/THEORY-353.md)) but tied
only to [QUESTION-289](../questions.d/QUESTION-289.md) and [QUESTION-105](../questions.d/QUESTION-105.md), not to this line.

## The plan

Read in four strands, one reader per strand or half-strand, each against
the claims named.

1. **Garbage collection.**
   - Bacon, Cheng and Rajan 2004 ([LIT-tmp94ci9](../literature.d/LIT-tmp94ci9.md)): tracing and counting as
     duals. Against [CLAIM-1412](../claims.d/CLAIM-1412.md)'s contrast.
   - Dijkstra et al. 1978 ([LIT-tmpq9pph](../literature.d/LIT-tmpq9pph.md)): collecting while the program
     runs; the tricolor invariant. Against pruning a record while filing
     continues.
   - Lieberman and Hewitt 1983 ([LIT-tmpdo3sd](../literature.d/LIT-tmpdo3sd.md)) and Ungar 1984
     ([LIT-tmpoxvxq](../literature.d/LIT-tmpoxvxq.md)): generations. Against [CLAIM-1361](../claims.d/CLAIM-1361.md).
   - Hayes 1997 ([LIT-tmp1h6bs](../literature.d/LIT-tmp1h6bs.md)): ephemerons, conditional liveness. Against
     [CLAIM-1389](../claims.d/CLAIM-1389.md) and [CLAIM-1448](../claims.d/CLAIM-1448.md).
   - Wilson 1992 ([LIT-tmpel7o9](../literature.d/LIT-tmpel7o9.md)): the survey, for costs and vocabulary.
2. **Compiler analyses.**
   - Kildall 1973 ([LIT-tmpr8yno](../literature.d/LIT-tmpr8yno.md)): dataflow as a lattice fixed point,
     the frame of liveness and dead-code elimination. Against [CLAIM-1389](../claims.d/CLAIM-1389.md)'s
     propagation to a fixed point.
   - Weiser 1984 ([LIT-tmpq1jm6](../literature.d/LIT-tmpq1jm6.md)): slicing, keeping only what can affect a
     criterion. Against pruning relative to declared roots.
   - Chaitin 1982 ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md)): spilling under register pressure.
     Against [TERM-186](../terms.d/TERM-186.md)'s tiers and [CLAIM-1440](../claims.d/CLAIM-1440.md).
3. **Belief revision.**
   - Harman 1986 ([LIT-tmprudn6](../literature.d/LIT-tmprudn6.md)): clutter avoidance, and not keeping
     track of justifications. The copy is likely the obstacle.
   - AGM ([LIT-1050](../literature.d/LIT-1050.md), already read): reread [NOTE-874](../notes.d/NOTE-874.md) against [CLAIM-1427](../claims.d/CLAIM-1427.md) and
     the recovery postulate; no new reading.
4. **Adaptive forgetting in cognition.**
   - Anderson and Schooler 1991 ([LIT-tmpxnb1l](../literature.d/LIT-tmpxnb1l.md)): retention tracks need
     probability. Against [CLAIM-1368](../claims.d/CLAIM-1368.md) and [CLAIM-1594](../claims.d/CLAIM-1594.md).
   - Bjork and Bjork 1992 ([LIT-tmpi6yze](../literature.d/LIT-tmpi6yze.md)): storage against retrieval
     strength. Against [CLAIM-1365](../claims.d/CLAIM-1365.md) and [TERM-186](../terms.d/TERM-186.md).
   - Richards and Frankland 2017 ([LIT-tmpprimi](../literature.d/LIT-tmpprimi.md)): forgetting for
     generalization. Against [CLAIM-1455](../claims.d/CLAIM-1455.md) and [CLAIM-758](../claims.d/CLAIM-758.md).

Each reading is filed as read-and-file steps 5-9 say: LIT, NOTE, THEORY,
dated notes, relations where a reading is evidence.

## Done when

Every work is read or its copy's obstacle recorded, the readings are
filed, and a closing note on [QUESTION-552](../questions.d/QUESTION-552.md) says, claim by claim, which of
the line's borrowings the sources carry, which they qualify, and what
theory of productive forgetting the four strands together suggest, with
what is offered to the owner rather than filed (read-and-file step 12).

## Note of 2026-12-13: done

Every work is read or its obstacle recorded: eleven read, Lieberman and
Hewitt's CACM paper ([LIT-tmpdo3sd](../literature.d/LIT-tmpdo3sd.md)) read through their MIT memo
([LIT-tmp5cmir](../literature.d/LIT-tmp5cmir.md)), and Richards and Frankland ([LIT-tmpprimi](../literature.d/LIT-tmpprimi.md)) Unfetched, with
two stand-ins read. Each reading is filed with its NOTE, THEORY, dated
notes and, where a support judgement is load-bearing or contested, its ARG.
The closing note is on [QUESTION-552](../questions.d/QUESTION-552.md), "the forgetting lead's readings, taken
together"; what the strands suggest jointly is offered to the owner there
and not filed. Status set to Done.
