---
number: 489
status: Open
formerly:
- LEAD-tmpmnalw
title: 'Read Demaine, Iacono and Langerman on retroactive data structures, with Chen et al., Chung et al., Kaplan et al. and Naor and Teague, for what revising a past costs beyond correcting the present'
short_label: "Read on retroactive data"
stage: specified
delegation: agent
method:
- reading
urgency: medium
priority: 20
tags:
- databases
- mathematics
- learning-theory
date: '2026-12-09'
line:
- self-correction
- records-of-inquiry
advances:
- CLAIM-1979
- QUESTION-105
- CLAIM-1427
summary: >-
  A10 §2 of the exchange "Paper Neighborhood Overview" (ChatGPT,
  2026-12-09) separates dynamic maintenance, partial retroactivity and
  full retroactivity and says the literature shows "these capabilities can
  have substantially different computational costs". [CLAIM-1979](../claims.d/CLAIM-1979.md) files the
  separation with a construction of the assistant's and attributes the
  costs to works unread here: Demaine, Iacono and Langerman (2007,
  [LIT-3969](../literature.d/LIT-3969.md), which A10 ranks third for reading), Chen et al. (2018,
  [LIT-4026](../literature.d/LIT-4026.md)), Chung et al. (2022, [LIT-3990](../literature.d/LIT-3990.md)), Kaplan et al. (2026, [LIT-4001](../literature.d/LIT-4001.md))
  and, for history independence, Naor and Teague (2001, [LIT-4066](../literature.d/LIT-4066.md)). All are
  registered Deferred and unread. Ranked second because an Active claim
  cites this literature for what its construction does not show, how much
  dearer the history query is. The plan is the assistant's (Claude, in
  this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-1978 — Proposed; the correction-budget hierarchy a retroactive bound would be prior art for -->

# LEAD-489: Read Demaine, Iacono and Langerman on retroactive data structures, with Chen et al., Chung et al., Kaplan et al. and Naor and Teague, for what revising a past costs beyond correcting the present

## The plan

[LEAD-464](LEAD-464.md) lists Demaine, Iacono and Langerman among the works of its
branch but plans to read only its first four; this lead takes it with its
successors, which [LEAD-464](LEAD-464.md) does not name. Read in this order.

1. Chen, Demaine, Gu, Vassilevska Williams, Xu and Yu (SWAT 2018),
   [LIT-4026](../literature.d/LIT-4026.md). Copy: DROPS (LIPIcs SWAT 2018, paper 33), CC BY, and arXiv
   1804.06932. Read it first because it restates the model in an open copy.
   Look for the definitions of partial and full retroactivity and the size
   of the separation between them, in time and in space.
2. Demaine, Iacono and Langerman (2007), [LIT-3969](../literature.d/LIT-3969.md). Copy: no open copy
   known (OpenAlex: closed). If no lawful copy is found, take the model and
   results from Chen et al.'s restatement and say so in the NOTE. Look for
   which operations admit cheap retroactivity, the general lower bound,
   and whether the extra cost is in time, in space or both.
3. Chung, Demaine, Hendrickson and Lynch (ISAAC 2022), [LIT-3990](../literature.d/LIT-3990.md). Copy:
   DROPS (LIPIcs ISAAC 2022, paper 32), CC BY, and arXiv 2211.14664. Look
   for which lower bounds are conditional and on what.
4. Kaplan, Kohen, Mansour, Nissim and Stemmer (2026), [LIT-4001](../literature.d/LIT-4001.md). Copy:
   arXiv 2609.05329. Look for how unlearning is cast as a retroactive
   operation, and whether the retained state is bounded by the deletions
   allowed, as in [CLAIM-1978](../claims.d/CLAIM-1978.md).
5. Naor and Teague (STOC 2001), [LIT-4066](../literature.d/LIT-4066.md). Copy: no open copy known
   (OpenAlex: closed); read it only if a lawful copy is found. Look for
   the definition of history independence: a state that reveals nothing
   of the order of operations beyond what the current content fixes.

File a NOTE and a THEORY for each work read.

## Outcomes

- [CLAIM-1979](../claims.d/CLAIM-1979.md) shows that a state correction-safe for the present query
  can merge histories that a corrected past query tells apart. A
  separation in the literature between partial and full retroactivity in
  space, for a structure the record's threshold learner is an instance of,
  supports it and gives the cost it does not state; a separation in time
  only qualifies its reach to memory. A known result that already states
  [CLAIM-1979](../claims.d/CLAIM-1979.md)'s construction makes it a restatement, to be cited as such.
- [QUESTION-105](../questions.d/QUESTION-105.md) asks for the least retained state for a stated family of
  revisions. A space bound for full retroactivity answers part of it for
  the family "revise a past operation and query the past"; the dated note
  on [QUESTION-105](../questions.d/QUESTION-105.md) says for which structures.
- [CLAIM-1427](../claims.d/CLAIM-1427.md): history independence is the property that a condensation
  forgets order. If Naor and Teague's definition is the quotient by
  order, [CLAIM-1427](../claims.d/CLAIM-1427.md)'s least safe condensation under insertions and
  deletions of named items is history independent, and the note says so;
  if it is not, the note says what separates them.
- Kaplan et al. bear on [LEAD-468](LEAD-468.md): a retained state bounded by the deletion
  budget would be prior art for [CLAIM-1978](../claims.d/CLAIM-1978.md)'s count beyond thresholds.
