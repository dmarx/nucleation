---
number: 501
status: Done
formerly:
- LEAD-tmp7hpp8
title: 'Read the garbage-collection, compiler, belief-revision and cognitive literatures on forgetting, for a theory of productive pruning that the record''s forgetting claims can rest on'
short_label: "Read forgetting theory"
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
<!-- pattern-ok-file: retired-citations CLAIM-1361, CLAIM-1365, CLAIM-1368, CLAIM-1389, CLAIM-1412, CLAIM-1448, TERM-186 — Proposed or newly registered; the works this lead reads and the claims it reads them against -->

# LEAD-501: Read the garbage-collection, compiler, belief-revision and cognitive literatures on forgetting, for a theory of productive pruning that the record's forgetting claims can rest on

## Why

Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md)), read the same day, gave the record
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
   - Bacon, Cheng and Rajan 2004 ([LIT-4176](../literature.d/LIT-4176.md)): tracing and counting as
     duals. Against [CLAIM-1412](../claims.d/CLAIM-1412.md)'s contrast.
   - Dijkstra et al. 1978 ([LIT-4187](../literature.d/LIT-4187.md)): collecting while the program
     runs; the tricolor invariant. Against pruning a record while filing
     continues.
   - Lieberman and Hewitt 1983 ([LIT-4177](../literature.d/LIT-4177.md)) and Ungar 1984
     ([LIT-4184](../literature.d/LIT-4184.md)): generations. Against [CLAIM-1361](../claims.d/CLAIM-1361.md).
   - Hayes 1997 ([LIT-4174](../literature.d/LIT-4174.md)): ephemerons, conditional liveness. Against
     [CLAIM-1389](../claims.d/CLAIM-1389.md) and [CLAIM-1448](../claims.d/CLAIM-1448.md).
   - Wilson 1992 ([LIT-4178](../literature.d/LIT-4178.md)): the survey, for costs and vocabulary.
2. **Compiler analyses.**
   - Kildall 1973 ([LIT-4189](../literature.d/LIT-4189.md)): dataflow as a lattice fixed point,
     the frame of liveness and dead-code elimination. Against [CLAIM-1389](../claims.d/CLAIM-1389.md)'s
     propagation to a fixed point.
   - Weiser 1984 ([LIT-4186](../literature.d/LIT-4186.md)): slicing, keeping only what can affect a
     criterion. Against pruning relative to declared roots.
   - Chaitin 1982 ([LIT-4179](../literature.d/LIT-4179.md)): spilling under register pressure.
     Against [TERM-186](../terms.d/TERM-186.md)'s tiers and [CLAIM-1440](../claims.d/CLAIM-1440.md).
3. **Belief revision.**
   - Harman 1986 ([LIT-4190](../literature.d/LIT-4190.md)): clutter avoidance, and not keeping
     track of justifications. The copy is likely the obstacle.
   - AGM ([LIT-1050](../literature.d/LIT-1050.md), already read): reread [NOTE-874](../notes.d/NOTE-874.md) against [CLAIM-1427](../claims.d/CLAIM-1427.md) and
     the recovery postulate; no new reading.
4. **Adaptive forgetting in cognition.**
   - Anderson and Schooler 1991 ([LIT-4191](../literature.d/LIT-4191.md)): retention tracks need
     probability. Against [CLAIM-1368](../claims.d/CLAIM-1368.md) and [CLAIM-1594](../claims.d/CLAIM-1594.md).
   - Bjork and Bjork 1992 ([LIT-4181](../literature.d/LIT-4181.md)): storage against retrieval
     strength. Against [CLAIM-1365](../claims.d/CLAIM-1365.md) and [TERM-186](../terms.d/TERM-186.md).
   - Richards and Frankland 2017 ([LIT-4185](../literature.d/LIT-4185.md)): forgetting for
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
Hewitt's CACM paper ([LIT-4177](../literature.d/LIT-4177.md)) read through their MIT memo
([LIT-4175](../literature.d/LIT-4175.md)), and Richards and Frankland ([LIT-4185](../literature.d/LIT-4185.md)) Unfetched, with
two stand-ins read. Each reading is filed with its NOTE, THEORY, dated
notes and, where a support judgement is load-bearing or contested, its ARG.
The closing note is on [QUESTION-552](../questions.d/QUESTION-552.md), "the forgetting lead's readings, taken
together"; what the strands suggest jointly is offered to the owner there
and not filed. Status set to Done.
