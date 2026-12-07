---
number: 167
status: Active
formerly:
- CASE-tmp30dzl
title: 'The nitroplast (UCYN-A)'
statement: >-
  The nitroplast: UCYN-A, a streamlined nitrogen-fixing cyanobacterium in a
  marine alga, whose division is coupled to the host's and which imports
  host-encoded proteins, reclassified as an early-stage organelle in 2024
version: 5
history:
- version: 2
  date: '2026-10-27'
  note: >-
    Note of 2026-10-27 (batch 2) added from the reading of LIT-1560.
- version: 3
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-277, now that a case can carry `bears_on`
    (ADR-092); added as that decision's demonstration. Its text
    names the question: "transition QUESTION-277 asks about". No line
    changes (ADR-085). No other change.
- version: 4
  date: '2026-11-12'
  note: >-
    Draws on THEORY-1100 ("Import alone gives genetic integration
    (THEORY-1100)"). First application of draws_on (ADR-095). No
    other change.
- version: 5
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: documented
kind: specimen
tags:
- endosymbiosis
- individuation
date: '2026-10-27'
line: distributed-agency
reported_in:
- LIT-1562
- LIT-1560
summary: >-
  Candidatus Atelocyanobacterium thalassa (UCYN-A), a metabolically streamlined nitrogen-fixing cyanobacterium known as an endosymbiont of a marine alga, is integrated into the alga's cell architecture and organellar division and imports proteins encoded by the algal genome. Coale et al. call it an early-stage organelle, the nitroplast ([LIT-1562](../literature.d/LIT-1562.md)). Used as the case where the line between endosymbiont and organelle is drawn by stated criteria.
bears_on:
- QUESTION-277
draws_on:
- THEORY-1100
---
<!-- inactive-ok-file: NOTE-1738 — Skimmed; the reading filed from the same exchange -->
<!-- inactive-ok-file: LIT-1562 — Deferred; the unread works that report the case, provenance only (ADR-051) -->

# CASE-167: The nitroplast (UCYN-A)

## The case

UCYN-A is a nitrogen-fixing cyanobacterium with a streamlined
metabolism, previously reported as an endosymbiont of a unicellular marine
alga. Coale et al. ([LIT-1562](../literature.d/LIT-1562.md)) show that it is tightly integrated into the
alga's cell architecture and organellar division, and that it imports
proteins encoded by the algal genome. They call these characteristics of
organelles, and conclude that UCYN-A "has evolved beyond endosymbiosis" as an
early-stage nitrogen-fixing organelle, the "nitroplast". Nitrogen fixation
had been known only in prokaryotes. [LIT-1560](../literature.d/LIT-1560.md) places it among the recently
evolved organelles with protein import.

## What it can show

- **A boundary drawn by criteria.** Coale et al. name two criteria for
  calling it an organelle: division coupled to the host's, which is
  cohesion (R), and imported host-encoded proteins, which is control (C).
  That makes the case a test of whether those dimensions mark the
  transition [QUESTION-277](../questions.d/QUESTION-277.md) asks about.
- **Recency.** Like *Paulinella* ([CASE-174](CASE-174.md)), it lets organellogenesis
  be studied without relying only on the ancient mitochondrion and plastid.

Documented in a work the record has not read. What it shows rests on its
abstract until it is read.

## Note of 2026-10-27 (batch 2): the review read

Sørensen et al. ([LIT-1560](../literature.d/LIT-1560.md), read in [NOTE-1241](../notes.d/NOTE-1241.md)) confirm the case from
Coale et al.'s results: one UCYN-A per host cell, coordinated division,
vertical transmission, and more than 350 imported nucleus-encoded
proteins. They add three points:

- **Import without transfer.** No gene transfer from UCYN-A to the nucleus
  has been found. Import alone gives genetic integration ([THEORY-1100](../theory.d/THEORY-1100.md)).
- **A new signal.** 62% of imported proteins carry a C-terminal "UCYN-A
  transit peptide", presumably cleaved, unlike any known organelle signal.
- **The host's dependence is conditional.** "When nitrogen compounds are
  externally provided in culture, B. bigelowii can lose UCYN-A". So the
  host's dependence (D) depends on its environment, while the symbiont's
  does not. R and C are high, and D is asymmetric.

UCYN-A's genome is about 1.4 Mbp, and the partnership is about 91 million
years old.

## Note of 2026-11-12: Nakhal et al. (2026), read

From the reading in [NOTE-1738](../notes.d/NOTE-1738.md) ([LIT-2365](../literature.d/LIT-2365.md)), the reader's assessment as
checked by the filer: use "vertical transmission" for symbiont inheritance;
result 3 is a measured analogue at the community level, a minor link.
