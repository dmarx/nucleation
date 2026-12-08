---
status: Active
title: 'A Concise and Formal Definition of RAF Sets and the RAF Algorithm'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Registered and read as a stand-in for Hordijk and Steel (2004),
    LIT-3552, whose one located lawful copy (the University of Canterbury
    repository) answered with a Cloudflare challenge on 2026-12-08. Not
    held before: the record was searched for the arXiv id, the title and
    the first author. The arXiv API gives 2303.01809, submitted
    2023-03-03, one author, Wim Hordijk, 7 pages; no journal reference.
    Read in full from the arXiv PDF. It restates the 2004 paper's
    definition and algorithm, attributing both to it; it is not the 2004
    paper and is not filed as it (ADR-114). No email address was sent to
    any service.
tags:
- complex-systems
- network-science
- natural-sciences
date: '2026-12-08'
published: '2023-03-03'
arxiv: '2303.01809'
first_author: 'Hordijk'
keywords: ['autocatalytic sets', 'RAFs', 'origin of life', 'chemical reaction networks']
implementations: ['CatlyNet']
summary: >-
  Hordijk (2023), arXiv 2303.01809, a seven-page reference note. It
  defines a reflexively autocatalytic and food-generated (RAF) set, a set
  of reactions each of which has at least one catalyst and all its
  reactants in the closure of the food set under those reactions, and
  gives the algorithm, attributed to Hordijk and Steel (2004), that finds
  the unique maximal RAF in polynomial time by repeatedly removing
  reactions that fail either condition. A RAF is a structural property:
  "although the RAF set is present topologically", it may take a waiting
  time to be realized dynamically. Read as the stand-in for LIT-3552.
---
<!-- inactive-ok-file: LIT-3552 — Unfetched; the work this note stands in for -->

# LIT-tmprh06x: A Concise and Formal Definition of RAF Sets and the RAF Algorithm

Hordijk (2023), arXiv 2303.01809.

## Key takeaways

- A RAF set is a set of reactions R′ such that, for each of its reactions,
  at least one catalyst and all reactants lie in the closure of the food
  set relative to R′, the closure being computed "regardless of whether a
  reaction is catalyzed or not" (Section 2).
- The RAF algorithm returns "the unique maximal RAF set (maxRAF)" or the
  empty set, in worst-case time O(|X||R|³) (Section 3).
- A RAF says nothing of rates or persistence: the note's own example is a
  RAF that needs a spontaneous uncatalysed reaction before it "is realized
  dynamically" (Section 2). The stricter CAF requires an order in which
  each reaction's reactants and a catalyst are already available.

## Standing in the record

Read on 2026-12-08 for LEAD-399 as the neighbour of Hordijk and Steel
(2004), LIT-3552, which could not be fetched. It restates that paper's
definition and algorithm and its sub-quadratic average running time, and
attributes them to it; it does not restate the 2004 paper's random polymer
model or its numerical results.
