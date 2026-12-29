---
number: 65
status: Done
formerly:
- LEAD-tmpaxs5j
title: 'Remove core units from Ito and Kaneko''s core-periphery system and see whether the periphery refills the core'
short_label: "Remove Ito–Kaneko core"
version: 4
history:
- version: 3
  date: '2026-12-05'
  note: metadata
- version: 4
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09 ("mark those four leads
    done"): its "what would count" was met.
stage: idea
delegation: agent
urgency: high
method:
- empirical
tags:
- complex-systems
- ecology
- untried
date: '2026-11-19'
line:
- distributed-agency
advances:
- QUESTION-132
operationalized_in:
- CASE-313
summary: >-
  The record calls it the cheap decision of whether a held case shows
  recovery when rare. Named in [QUESTION-132](../questions.d/QUESTION-132.md). Filed by the backlog audit of
  2026-11-19.
---

# LEAD-065: Remove core units from Ito and Kaneko's core-periphery system and see whether the periphery refills the core

## What it would do

Reimplement Ito and Kaneko's coupled-map system, remove core units, and
measure whether peripheral units move into the core.

Where the record names it:

- [QUESTION-132](../questions.d/QUESTION-132.md): "Removing core units and seeing whether the periphery
  refills the core would decide it cheaply."

## What would count

Refilling classes the system as one whose differentiation recovers when
rare, a case for [QUESTION-132](../questions.d/QUESTION-132.md); no refilling classes it as a frozen
arrangement.

## Note of 2026-11-22: run

The model was reimplemented from [NOTE-1414](../notes.d/NOTE-1414.md)'s equations, checked against
arXiv's v1. The removal study was run on 12 seeds at the paper's
parameter point, with code, tests and results under
`scratch/studies/lead-065/`. It is filed as [CASE-313](../cases.d/CASE-313.md), with the claim
[CLAIM-875](../claims.d/CLAIM-875.md).

The periphery refills the core in every seed. With the core deleted, a
new core of 17.2 ± 0.8 units forms from former periphery units within
10⁶ steps. A same-sized network that lost periphery instead has one of
17.0 ± 1.1, and the new core has the original's one-way structure.
Half a core removed is made up from the periphery. A core cut to 10⁻³ of
its influence is regained by its own members, who make up 92% of the
core 10⁶ steps later.

By this lead's criterion, the system is one whose differentiation
recovers when rare, not a frozen arrangement. The claim files two
readings of what that means for [QUESTION-132](../questions.d/QUESTION-132.md), for the owner to choose
between: the first outcome at the level of roles, or a fourth outcome,
role regeneration by interchangeable holders.

**What remains:**

- other parameter points in the desynchronized phase, other N and δ;
- recovery of a periphery unit made rare.

The lead's status and stage are left for the owner.

## Note of 2026-12-09: done

Marked Done at the owner's word of 2026-12-09. [CASE-313](../cases.d/CASE-313.md) met its criterion: with the core deleted, the periphery refilled it in every seed, so the system's differentiation recovers when rare. Other parameter points and a rare periphery unit remain as extensions; [CLAIM-875](../claims.d/CLAIM-875.md)'s two readings of what this means for [QUESTION-132](../questions.d/QUESTION-132.md) are still the owner's. Extensions, if wanted, are new leads.
