---
number: 1367
status: Proposed
formerly:
- CLAIM-tmp6n4ed
title: 'Enshittification of search is the engine optimizing its own ranking against its users'
statement: >-
  In the three-stage decay of a platform, the engine's later stages are the
  engine doing to its users what publishers' optimization does, putting
  results the ranking's owner profits from ahead of those the user needs,
  so publisher-side optimization and platform decay are one proxy-optimum
  structure on two sides of the ranking; and since quality content and its
  absence are both stable for a platform, a long enough period in which the
  ranking pays cheap optimized content, whoever's optimization caused it,
  can move the web into a decline that restoring the ranking does not undo
version: 2
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that platform decay in search and publisher optimization degrade
  results through unrelated mechanisms, with no shared structure of a
  ranking optimized against the user's need; or a period of rewarding cheap
  optimized content after which quality returns once the ranking is
  restored.
history:
- version: 2
  date: '2026-12-02'
  note: >-
    Carries learned-structure as well, at ADR-085: it answers
    QUESTION-549, whose first line is learned-structure, so it takes
    part in that line's argument. Applied in the ADR-085 sweep of
    2026-12-02, which brought the record into line with the rule. No
    other change.
tags:
- search-and-ranking
- economics
- society-and-governance
date: '2026-11-27'
line:
- organizational-normativity
- dependence-and-domination
- learned-structure
- gamed-evaluators
answers:
- QUESTION-549
rests_on:
- CLAIM-1381
- CLAIM-1287
grounds:
- THEORY-150
- THEORY-470
- THEORY-1701
summary: >-
  The enshittification part of the owner's request of 2026-11-27. It uses
  [THEORY-150](../theory.d/THEORY-150.md) (Doctorow's three stages of platform decay), [THEORY-470](../theory.d/THEORY-470.md) (decay
  follows weakened constraints, which is [CLAIM-1287](CLAIM-1287.md) for platforms) and
  [THEORY-1701](../theory.d/THEORY-1701.md) (Montero-Porras, Smets and Lenaerts: quality and its absence
  both stable, decline irreversible past a threshold). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1287 THEORY-150 THEORY-470 THEORY-1701 CLAIM-1399 DISTINCTION-002 — Proposed, Open or new; the claims and accounts it uses, the question, and the claims beside it -->

# CLAIM-1367: Enshittification of search is the engine optimizing its own ranking against its users

## The claim

[THEORY-150](../theory.d/THEORY-150.md) gives the three stages of platform decay. The platform is first
good to its users, then abuses them to favour its business customers, then
abuses both to claw the value back, each stage made possible by the lock-in
the last built. In search, the second and third stages are the engine
placing ads, sponsored results and its own properties above what the user
needs.

That is what publishers' optimization does, from the other side. Both put
something the ranking's beneficiary profits from in place of relevance. On
[DISTINCTION-002](../distinctions.d/DISTINCTION-002.md)'s test, both are proxy optima. The page optimized for
rank satisfies the ranking. The ranking optimized for revenue satisfies the
engine's objective. Both fail the user's need.

[THEORY-470](../theory.d/THEORY-470.md) says decay follows the weakening of four constraints: competition,
regulation, interoperability and workers' bargaining power. That is [CLAIM-1287](CLAIM-1287.md)
for platforms: a narrow optimizer comes to value weakening its constraints,
with no change in the character of those who run it.

## Why it may not reverse

[THEORY-1701](../theory.d/THEORY-1701.md)'s model has quality content and its absence both stable on a
platform. A long enough period of rewarding cheap content tips the system
into a decline that restoring the original payoff does not undo. Publishers'
optimization and the engine's decay both reward cheap content, and so does
LLM-written content made for retrieval ([CLAIM-1399](CLAIM-1399.md)). On this model the
web's quality is not guaranteed to come back when the ranking is fixed.

## What it does not say

That publishers and the engine are equally to blame. The engine holds the
jurisdiction.
