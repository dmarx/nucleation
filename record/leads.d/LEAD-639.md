---
number: 639
status: Open
formerly:
- LEAD-tmpow123
title: Decide whether the central-path account of collapse under MSE is rejected
  on the small-model test of its refutation clause
short_label: "Reject central path?"
stage: specified
delegation: human
method:
- conceptual
tags:
- learning-theory
- representation-learning
- loss-landscapes
date: '2026-12-22'
line:
- learned-structure
advances:
- THEORY-797
- CLAIM-933
blocked_on:
- the owner's ruling on whether CASE-352 and CLAIM-933 reject THEORY-797
summary: 'The promote_when says the account "is refuted if, near the central
  path, the ω_j spread apart or stall while L⊥_LS stays negligible". [LEAD-035](LEAD-035.md)''s
  note of 2026-11-22 on [THEORY-797](../theory.d/THEORY-797.md) ([CASE-352](../cases.d/CASE-352.md), [CLAIM-933](../claims.d/CLAIM-933.md), Proposed) finds exactly
  that in small ReLU networks, three seeds. With no weight decay the ω_j spread
  apart. With it they stall. The renormalized control matches the law. The
  test is at toy scale, not in the networks the account is about. The owner
  can reject [THEORY-797](../theory.d/THEORY-797.md) or keep it Proposed until a test at scale. A status
  change like this belongs to the status review under [ADR-057](../decisions.d/ADR-057.md): a pass changes
  statuses in its own pull request, and the owner assents by merging.'
---
<!-- pattern-ok-file: retired-citations CASE-352 CLAIM-933 THEORY-797 — named as the entries the choice is about -->

# LEAD-639: Decide whether the central-path account of collapse under MSE is rejected on the small-model test of its refutation clause

## Why

The promote_when says the account "is refuted if, near the central path, the ω_j spread apart or stall while L⊥_LS stays negligible". [LEAD-035](LEAD-035.md)'s note of 2026-11-22 on [THEORY-797](../theory.d/THEORY-797.md) ([CASE-352](../cases.d/CASE-352.md), [CLAIM-933](../claims.d/CLAIM-933.md), Proposed) finds exactly that in small ReLU networks, three seeds. With no weight decay the ω_j spread apart. With it they stall. The renormalized control matches the law. The test is at toy scale, not in the networks the account is about. The owner can reject [THEORY-797](../theory.d/THEORY-797.md) or keep it Proposed until a test at scale. A status change like this belongs to the status review under [ADR-057](../decisions.d/ADR-057.md): a pass changes statuses in its own pull request, and the owner assents by merging.

## What it would do

The owner rules, and the ruling is written on the entries it concerns as a revision, with a history item. The lead is then Done.

## Where it came from

A dated note that left the choice to the owner, found by the owner-waits study of 2026-12-22 (the owner: "we should push these up into LEADs"):

- [THEORY-797](../theory.d/THEORY-797.md), its section "Note of 2026-11-22: [LEAD-035](../leads.d/LEAD-035.md), the promote_when's refutation met in small models" (W513 in scratch/studies/owner-waits/manifest.tsv).
