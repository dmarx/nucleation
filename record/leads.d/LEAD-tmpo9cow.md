---
status: Open
title: 'Restate the rate-ratio claim so the closure margin carries the branching'
stage: specified
delegation: human
method:
- conceptual
tags:
- complex-systems
- mathematics
date: '2026-12-22'
line:
- formal-apparatus
advances:
- CLAIM-781
summary: >-
  [CLAIM-781](../claims.d/CLAIM-781.md)'s statement says "the ratio of the rate within a level's blocks
  to the rate between them is the margin by which the block aggregate is a
  slow manifold and the coarse variable closes". Two readings qualify that:
  Bachas and Huberman ([THEORY-2141](../theory.d/THEORY-2141.md), [NOTE-2218](../notes.d/NOTE-2218.md)) find a subtree's relaxation
  stable only while the per-level rate ratio beats the branching (gb < 1),
  and Bovier and colleagues ([THEORY-2137](../theory.d/THEORY-2137.md), [NOTE-2225](../notes.d/NOTE-2225.md)) find the ratio that
  matters combines rates with valley masses and capacities. The limit is
  now in the claim's "What it does not say". Whether the statement is
  restated so the margin is the rate ratio against the number of states per
  block, and not the ratio alone, is the owner's.
---
<!-- pattern-ok-file: retired-citations CLAIM-781 — Proposed; the claim whose statement the lead proposes to change -->

# LEAD-tmpo9cow: Restate the rate-ratio claim so the closure margin carries the branching

## Why

[CLAIM-781](../claims.d/CLAIM-781.md) holds that one number, the ratio of between-level to within-level rates, is both the margin by which a block's aggregate closes and, in logarithm, the spacing of its level in the time geometry's tree. Two readings of 2026-11-21 say the margin is not that ratio alone.

- **The branching.** In Bachas and Huberman's ultradiffusion ([THEORY-2141](../theory.d/THEORY-2141.md), read in [NOTE-2218](../notes.d/NOTE-2218.md)), relaxation within a subtree is stable only while the per-level rate ratio beats the branching, gb < 1; otherwise the subtree collapses to a single state. The number of states in a block is a third term beside the between-level rate difference and the within-level spread.
- **Masses and capacities.** In Bovier and colleagues' metastability ([THEORY-2137](../theory.d/THEORY-2137.md), read in [NOTE-2225](../notes.d/NOTE-2225.md)), the ratio that sets a valley's low-lying eigenvalue combines rates with valley masses and capacities, which depend on the shape of the space.

The claim's dated note of 2026-11-21 recorded both and said "whether to restate it is left to its next revision". The limit has moved into the claim's "What it does not say" (version 5, 2026-12-22). The statement still says the ratio is the margin.

## What it would do

The owner decides whether to restate the statement so the closure margin is the rate ratio set against the number of states per block (Bachas and Huberman's gb < 1), with masses and capacities named or left to the limit, or to keep the statement and let the limit carry it. The ruling is written on [CLAIM-781](../claims.d/CLAIM-781.md) as a revision with a history item, and the lead is then Done.

## Where it came from

The bearing sweep's owed list (B089, from [NOTE-2218](../notes.d/NOTE-2218.md); S140, from [NOTE-2225](../notes.d/NOTE-2225.md)), worked under [ADR-tmpdjgbj](../decisions.d/ADR-tmpdjgbj.md) on 2026-12-22: the limit is the agent's and went into the claim's text, and the change of statement is the owner's.
