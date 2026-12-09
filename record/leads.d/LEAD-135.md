---
number: 135
status: Done
formerly:
- LEAD-tmpoe54n
title: 'Run individuation by probing at rising budgets'
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09: its criterion was met in a simulation, run before ADR-tmpzir9r required a pre-registration, so closing it records that the work was done and promotes nothing.
stage: specified
delegation: agent
urgency: medium
method:
- empirical
- formal
tags:
- mathematics
- individuation
- complex-systems
- novelty-unchecked
date: '2026-11-19'
line:
- realizability
- formal-apparatus
advances:
- QUESTION-382
- CLAIM-583
- CLAIM-322
operationalized_in:
- CASE-202
summary: >-
  Named in [CASE-202](../cases.d/CASE-202.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: CASE-202 — Proposed; cited in the backlog audit of 2026-11-19 -->
<!-- inactive-ok-file: CASE-373 CLAIM-968 — the executed study and finding filed from this lead's run of 2026-11-22 -->

# LEAD-135: Run individuation by probing at rising budgets

## What it would do

Run [CASE-202](../cases.d/CASE-202.md): probe a system for units at rising budgets and record when
the verdicts on its individuals stabilize.

Where the record names it:

- [CASE-202](../cases.d/CASE-202.md): "an explicit individuation-by-probing component"

## What would count

Verdicts that stabilize at a finite budget support [CLAIM-583](../claims.d/CLAIM-583.md); verdicts
that keep changing bear on [QUESTION-382](../questions.d/QUESTION-382.md).

## Note of 2026-11-22: run executed

Carried out in a delegated worktree. The individuation-by-probing component
of [CASE-202](../cases.d/CASE-202.md) was built in numpy over finite transition systems and run on
[CLAIM-583](../claims.d/CLAIM-583.md)'s seed pair: the distinguish-or-not verdict agrees under the
static probe family (budget 0), parts at a budget of one move, and stabilizes
there. A constructed family shows the stabilization budget can be set to any
finite length. The executed study is [CASE-373](../cases.d/CASE-373.md) and the finding
[CLAIM-968](../claims.d/CLAIM-968.md) (code: `scratch/studies/lead-135/`). The finite
stabilization budget is the support for [CLAIM-583](../claims.d/CLAIM-583.md) that "what would count"
names. Not run: [CASE-202](../cases.d/CASE-202.md)'s maintenance ([CLAIM-566](../claims.d/CLAIM-566.md)) and
architecture-change readouts, and a destructive probe for the control; these
remain. Status and stage unchanged; the owner marks the lead.

## Note of 2026-12-09: done

<!-- inactive-ok-block: ADR-tmpzir9r — Proposed or new; the evidence the closing cites, and the decision on pre-registration -->
Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met in a simulation, run before [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md) required a pre-registration, so closing it records that the work was done and promotes nothing. Evidence: [CASE-373](../cases.d/CASE-373.md), [CLAIM-968](../claims.d/CLAIM-968.md): stabilizes at budget one. What remains: Maintenance and architecture readouts. Further work on it would be a new lead.
