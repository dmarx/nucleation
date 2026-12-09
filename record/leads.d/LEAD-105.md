---
number: 105
status: Done
formerly:
- LEAD-tmpi9mte
title: 'Run the crossed intervention on a conventionally trained network: change the optimizer with the network fixed, and disrupt a learned state with the optimizer fixed'
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09: its criterion was met in a simulation, run before ADR-tmpzir9r required a pre-registration, so closing it records that the work was done and promotes nothing.
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- agency
- learning-theory
- novelty-unchecked
date: '2026-11-19'
line:
- learned-structure
- distributed-agency
advances:
- CLAIM-367
operationalized_in:
- CASE-404
summary: >-
  Named in [CLAIM-367](../claims.d/CLAIM-367.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: CLAIM-367 — Proposed; cited in the backlog audit of 2026-11-19 -->

# LEAD-105: Run the crossed intervention on a conventionally trained network: change the optimizer with the network fixed, and disrupt a learned state with the optimizer fixed

## What it would do

Run both interventions on one trained network.

Where the record names it:

- [CLAIM-367](../claims.d/CLAIM-367.md): "crossed intervention coming out the other way on a
  conventionally trained network"

## What would count

The outcome is [CLAIM-367](../claims.d/CLAIM-367.md)'s defeat condition.

## Note of 2026-11-23: carried out on one small network

<!-- inactive-ok-file: CASE-404 CLAIM-1030 CLAIM-1138 CLAIM-1199 CLAIM-1011 — new; filed by the lead run of 2026-11-23 -->

Done on 2026-11-23 (scratch/studies/lead-105/, eight tests): both
interventions, crossed, on a width-32 two-layer ReLU network trained
conventionally on two tasks with a task-identity input, by heavy ball or by
Adam, twelve seeds each, against a conflicting demand (task B's target
turned against task A's). Study: [CASE-404](../cases.d/CASE-404.md).

The optimizer arm was not null. With the parameters fixed and each
optimizer at matched pace, the probe optimizer changed how much of A was
lost by −39% to +147%, and so did Adam's carried state. The learned-state
arm was not null either: re-initializing and healing the most
task-selective units raised the loss, and random units of equal number did
so less ([CLAIM-1030](../claims.d/CLAIM-1030.md)). So [CLAIM-367](../claims.d/CLAIM-367.md)'s defeat condition is not met.
Two readings of what the run does to [CLAIM-367](../claims.d/CLAIM-367.md) are filed as alternatives:
[CLAIM-1138](../claims.d/CLAIM-1138.md), that it corroborates the claim (the assistant's lean),
and [CLAIM-1199](../claims.d/CLAIM-1199.md), that the shares, set by the training optimizer,
count against its "most". A function-preserving rescaling, run as a
disruption, turned out to be an optimizer change in other coordinates
([CLAIM-1011](../claims.d/CLAIM-1011.md)).

What remains: a larger network, stochastic batches, and a conflict that
persists; a disruption aimed at a representation the network uses to
regulate updates, which needs [CASE-113](../cases.d/CASE-113.md)'s System B or C built; and a
disruption control matched on activity as well as on number.

## Note of 2026-12-09: done

<!-- inactive-ok-block: ADR-tmpzir9r — Proposed or new; the evidence the closing cites, and the decision on pre-registration -->
Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met in a simulation, run before [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md) required a pre-registration, so closing it records that the work was done and promotes nothing. Evidence: [CASE-404](../cases.d/CASE-404.md), [CLAIM-1030](../claims.d/CLAIM-1030.md): defeat not met; [CLAIM-1138](../claims.d/CLAIM-1138.md) / [CLAIM-1199](../claims.d/CLAIM-1199.md). What remains: Larger network; System B or C disruption. Further work on it would be a new lead.
