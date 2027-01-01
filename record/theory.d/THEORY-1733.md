---
number: 1733
status: Active
formerly:
- THEORY-tmp4d13i
title: 'Gated ontology evolution lifts data agents'
short_label: "Gated ontology evolution"
statement: >-
  Chong et al. (2026) report that EvoOntology, an agent-facing ontology with
  content, schema and tool layers that an evolution agent revises by
  single-level typed patches accepted only when a paired evaluation on a
  held-out validation split improves, raised data agents' DDR-Bench
  trajectory accuracy by 17.8 points on average over a no-ontology baseline,
  that removing the acceptance gate cost 11.2 points, and that evolving the
  schema layer alone lowered performance by 8.7 points.
version: 3
history:
- version: 2
  date: '2026-12-07'
  note: status
- version: 3
  date: '2026-12-29'
  note: >-
    The summary no longer says the entry is Proposed (ADR-188); it is
    Active. What it holds is unchanged.
tags:
- databases
- anthology-candidate
date: '2026-11-12'
source:
- LIT-2311
promote_when: >-
  the figures are confirmed against the paper's Tables 1, 5 and 6, or an
  independent run of the released code reproduces a gain from gated
  evolution and a loss from schema-only evolution on DDR-Bench.
bears_on:
- QUESTION-458
summary: >-
  The central account of [LIT-2311](../literature.d/LIT-2311.md), read in
  [NOTE-1872](../notes.d/NOTE-1872.md).
---

# THEORY-1733: Gated ontology evolution lifts data agents

## The account

Chong et al. (2026) report that EvoOntology, an agent-facing ontology with content, schema and tool layers that an evolution agent revises by single-level typed patches accepted only when a paired evaluation on a held-out validation split improves, raised data agents' DDR-Bench trajectory accuracy by 17.8 points on average over a no-ontology baseline, that removing the acceptance gate cost 11.2 points, and that evolving the schema layer alone lowered performance by 8.7 points.

