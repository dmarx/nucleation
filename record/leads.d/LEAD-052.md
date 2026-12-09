---
number: 52
status: Done
formerly:
- LEAD-tmp8w5n1
title: 'Train on synthetic data with a known tree and spectral strength per level varied independently of the tree, and map when acquisition is coarse-first, fine-first, simultaneous or mixed'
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
- formal
tags:
- learning-theory
- representation-learning
- novelty-unchecked
date: '2026-11-19'
line:
- learned-structure
advances:
- QUESTION-217
- QUESTION-039
operationalized_in:
- CASE-351
summary: >-
  Named in [QUESTION-217](../questions.d/QUESTION-217.md). Filed by the backlog audit of 2026-11-19.
---

# LEAD-052: Train on synthetic data with a known tree and spectral strength per level varied independently of the tree, and map when acquisition is coarse-first, fine-first, simultaneous or mixed

## What it would do

Train deep linear, kernel-regime and small nonlinear networks and report a
phase diagram of acquisition order; state sufficient conditions as a
theorem where possible.

Where the record names it:

- [QUESTION-217](../questions.d/QUESTION-217.md): "synthetic data with a known tree, with the spectral
  strength assigned to each level varied independently of the tree"

## What would count

Order set by spectral strength rather than depth answers [QUESTION-217](../questions.d/QUESTION-217.md) for
these classes and bears on [QUESTION-039](../questions.d/QUESTION-039.md).


## Note of 2026-11-22: carried out

<!-- inactive-ok-file: CASE-351 CLAIM-929 CLAIM-930 — new; the study and claims of this lead, filed 2026-11-22 -->

Done on 2026-11-22 (scratch/studies/lead-052/, with eleven tests): exact
kernel flow, NTK-parametrized ReLU networks of width 64 to 4096, deep
linear networks of two and three layers, and two-layer ReLU networks from
small and order-one scale, on a depth-3 tree over a grid of target
strengths and a grid of input against target strengths
([CASE-351](../cases.d/CASE-351.md)). The theorem the lead hoped for holds for two classes on
tree-symmetric data ([CLAIM-929](../claims.d/CLAIM-929.md)): kernels order the levels by input
strength alone, decoupled deep linear networks by input times target
strength. The small ReLU network keeps the linear direction with a
compressed spread ([CLAIM-930](../claims.d/CLAIM-930.md)). What remains: data off the tree
symmetry, sampled or noisy items, hidden-layer probes as decoders, larger
trees and networks, and explanations for the ReLU network's compression
and the three-layer linear network's heavier weighting of target strength.

## Note of 2026-12-09: done

<!-- inactive-ok-block: ADR-tmpzir9r — Proposed or new; the evidence the closing cites, and the decision on pre-registration -->
Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met in a simulation, run before [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md) required a pre-registration, so closing it records that the work was done and promotes nothing. Evidence: [CASE-351](../cases.d/CASE-351.md), [CLAIM-929](../claims.d/CLAIM-929.md), [CLAIM-930](../claims.d/CLAIM-930.md). What remains: Off-symmetry data, larger trees and networks. Further work on it would be a new lead.
