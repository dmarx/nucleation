---
number: 464
status: Open
formerly:
- LEAD-tmpczttv
title: 'Read the dynamic-streaming, deletion-robust and learning-unlearning literature for memory bounds under deletion'
short_label: "Read on deletion bounds"
version: 2
stage: specified
delegation: agent
urgency: high
priority: 12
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
history:
- version: 1
  date: '2026-12-09'
  note: Filed.
- version: 2
  date: '2026-12-09'
  note: >-
    Cited the works by their codes, now registered; set the reading order with Cherapanamjeri et al. first; stage specified, urgency high, priority 12, at the owner's "file LEADs to prioritize readings of the recently added literature".
---

<!-- pattern-ok-file: retired-citations CLAIM-1978 — Proposed; the claim whose novelty check this lead carries -->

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

## Note of 2026-12-09: the works registered, and the order

The works A10 named are now registered, all Deferred and unread. Read
them in this order:

1. Cherapanamjeri et al., [LIT-4028](../literature.d/LIT-4028.md) (arXiv 2506.13048). Read it first: it
   decides whether [CLAIM-1978](../claims.d/CLAIM-1978.md)'s count is already known, which the owner's
   choice on that claim waits on.
2. Ghazi et al., [LIT-3894](../literature.d/LIT-3894.md).
3. "Data Streams with Bounded Deletions", [LIT-4070](../literature.d/LIT-4070.md), and "Streaming Maximal
   Matching with Bounded Deletions", [LIT-3978](../literature.d/LIT-3978.md).
4. Mirzasoleiman, Karbasi and Krause, [LIT-4069](../literature.d/LIT-4069.md), and "Coresets Remembered
   and Items Forgotten", [LIT-4006](../literature.d/LIT-4006.md).

Read these only if the first four leave [CLAIM-1978](../claims.d/CLAIM-1978.md)'s count or
[QUESTION-105](../questions.d/QUESTION-105.md)'s bounds open: [LIT-4002](../literature.d/LIT-4002.md) (deletion-robust submodular
maximization over matroids), [LIT-4157](../literature.d/LIT-4157.md) (mergeable summaries), and the
adversarially robust streaming papers [LIT-4044](../literature.d/LIT-4044.md), [LIT-4159](../literature.d/LIT-4159.md), [LIT-4004](../literature.d/LIT-4004.md) and
[LIT-3876](../literature.d/LIT-3876.md). Demaine, Iacono and Langerman ([LIT-3969](../literature.d/LIT-3969.md)) is read under
[LEAD-489](LEAD-489.md), which plans the retroactive data structures.

Priority 12 puts this lead just after the Hopkins lead ([LEAD-472](LEAD-472.md),
priority 10) among the reading leads for this exchange. Urgency is high
because [CLAIM-1978](../claims.d/CLAIM-1978.md)'s standing waits on step 1. The plan and the ranking
are the assistant's (Claude, in this session), at the owner's "file LEADs
to prioritize readings of the recently added literature".
