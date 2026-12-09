---
number: 464
status: Open
formerly:
- LEAD-tmpczttv
title: 'Read the dynamic-streaming, deletion-robust and learning-unlearning literature for memory bounds under deletion'
version: 1
stage: idea
delegation: agent
method:
- reading
tags:
- learning-theory
- databases
- mathematics
date: '2026-12-09'
line:
- records-of-inquiry
- formal-apparatus
advances:
- QUESTION-105
- CLAIM-1427
- CLAIM-1978
summary: >-
  A7 §7 of the exchange "Paper Neighborhood Overview" (ChatGPT,
  2026-12-09) named "dynamic streaming algorithms, including
  deletion-capable sketches, dynamic coresets, communication-complexity
  lower bounds and deletion-robust learning" as "The most valuable
  additional branch to investigate", following "naturally from [CLAIM-1427](../claims.d/CLAIM-1427.md)
  and the distinction between acquisition-safe and correction-safe
  condensation"; A10 §§1, 2 and 5 then listed works in it. None is
  registered. The wording is A's (ChatGPT, at A7 and A10 of the exchange
  "Paper Neighborhood Overview").
---

# LEAD-464: Read the dynamic-streaming, deletion-robust and learning-unlearning literature for memory bounds under deletion

## Where it comes from

A7 §7 ranks the branch above "classical sample compression alone" for
this record. A10 found the works, by A's account (unchecked here):

- Cherapanamjeri, Garg, Rajaraman, Sekhari, Shetty, "The Space Complexity
  of Learning-Unlearning Algorithms" (COLT 2025, arXiv 2506.13048). A10
  says it shows, for one-dimensional thresholds, that "Two retained data
  points suffice to represent the entire version space" while
  "Centralized learning–unlearning can nevertheless require memory linear
  in the original dataset size": the closest prior art for
  [CLAIM-1978](../claims.d/CLAIM-1978.md).
- Ghazi, Kamath, Kumar, Manurangsi, Sekhari, Zhang, "Ticketed
  Learning–Unlearning Schemes" (COLT 2023).
- "Data Streams with Bounded Deletions" (2018, arXiv 1803.08777) and
  "Streaming Maximal Matching with Bounded Deletions" (ICALP 2025):
  memory as a function of a deletion budget, the axis of
  [CLAIM-1978](../claims.d/CLAIM-1978.md).
- Mirzasoleiman, Karbasi, Krause, "Deletion-Robust Submodular
  Maximization" (ICML 2017), and "Coresets Remembered and Items
  Forgotten" (arXiv 2203.01241).
- Demaine, Iacono, Langerman, "Retroactive Data Structures" (2007).

## What the work would be

Register and read the first four, in that order. For each: what is
retained, under which deletions or revisions, with which queries, and what
memory bound, upper and lower. Then say of [CLAIM-1978](../claims.d/CLAIM-1978.md) whether its
count is known (its status_note waits on this), and of [QUESTION-105](../questions.d/QUESTION-105.md) which
retention bounds the literature already gives for declared revision
families. Readings are filed as THEORY with their notes.
