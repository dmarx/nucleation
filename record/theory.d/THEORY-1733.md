---
number: 1733
status: Active
formerly:
- THEORY-tmp4d13i
title: 'Gated ontology evolution lifts data agents'
statement: >-
  Chong et al. (2026) report that EvoOntology, an agent-facing ontology with
  content, schema and tool layers that an evolution agent revises by
  single-level typed patches accepted only when a paired evaluation on a
  held-out validation split improves, raised data agents' DDR-Bench
  trajectory accuracy by 17.8 points on average over a no-ontology baseline,
  that removing the acceptance gate cost 11.2 points, and that evolving the
  schema layer alone lowered performance by 8.7 points.
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Promoted to Active on 2026-12-07 by the assistant's judgement of
    stability, at the owner's word that promote_when is a guide and the
    record decides for itself whether a reading is stable: its statement
    is attributional ('Chong et al. (2026) report that ...'), with the
    reported figures, and the paper was read; it does not assert that the
    gains generalize. Its promote_when is not met as written.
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
  The central account of [LIT-2311](../literature.d/LIT-2311.md), read in [NOTE-1872](../notes.d/NOTE-1872.md). Proposed until its
  promote_when is met.
---

# THEORY-1733: Gated ontology evolution lifts data agents

## The account

Chong et al. (2026) report that EvoOntology, an agent-facing ontology with content, schema and tool layers that an evolution agent revises by single-level typed patches accepted only when a paired evaluation on a held-out validation split improves, raised data agents' DDR-Bench trajectory accuracy by 17.8 points on average over a no-ontology baseline, that removing the acceptance gate cost 11.2 points, and that evolving the schema layer alone lowered performance by 8.7 points.

