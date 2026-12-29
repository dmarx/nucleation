---
number: 620
status: Open
formerly:
- LEAD-tmpow097
title: Decide whether to narrow the reading on SGD transitions now that the
  sampled antecedents do not rise in training's order
short_label: "Narrow SGD transitions?"
stage: specified
delegation: human
method:
- conceptual
tags:
- learning-theory
- model-comparison
- loss-landscapes
date: '2026-12-22'
line:
- learned-structure
advances:
- THEORY-1275
- QUESTION-363
blocked_on:
- the owner's ruling on narrowing THEORY-1275
summary: THEORY-1275 (Active, narrowed at v2 on 2026-11-06) says the critical
  sample sizes of the chain 4⁺⁺⁻ → 4⁺ → 5 → 5⁺ rise in training's order at
  the point estimates. CASE-402 (LEAD-175, Done 2026-12-09) sampled the target
  and found no crossing above n ≈ 1 for the first two steps, 5 → 5⁺ near 780
  and 5 → 6 near 270 (CLAIM-1162, Active), so the rising order is not supported
  as computed; "the posterior at n = 1,000 favours the 6-gon" stands. Raised
  in THEORY-1275's note of 2026-11-22. Narrowing drops or qualifies the first
  clause; not narrowing keeps a clause the record's own computation no longer
  supports. The status review could rule this under ADR-065 (the owner delegated
  these rulings), as it did at v2.
---

# LEAD-620: Decide whether to narrow the reading on SGD transitions now that the sampled antecedents do not rise in training's order

## Why

[THEORY-1275](../theory.d/THEORY-1275.md) (Active, narrowed at v2 on 2026-11-06) says the critical sample sizes of the chain 4⁺⁺⁻ → 4⁺ → 5 → 5⁺ rise in training's order at the point estimates. [CASE-402](../cases.d/CASE-402.md) ([LEAD-175](LEAD-175.md), Done 2026-12-09) sampled the target and found no crossing above n ≈ 1 for the first two steps, 5 → 5⁺ near 780 and 5 → 6 near 270 ([CLAIM-1162](../claims.d/CLAIM-1162.md), Active), so the rising order is not supported as computed; "the posterior at n = 1,000 favours the 6-gon" stands. Raised in [THEORY-1275](../theory.d/THEORY-1275.md)'s note of 2026-11-22. Narrowing drops or qualifies the first clause; not narrowing keeps a clause the record's own computation no longer supports. The status review could rule this under [ADR-065](../decisions.d/ADR-065.md) (the owner delegated these rulings), as it did at v2.

## What it would do

The owner rules, and the ruling is written on the entries it concerns as a revision, with a history item. The lead is then Done.

## Where it came from

A dated note that left the choice to the owner, found by the owner-waits study of 2026-12-22 (the owner: "we should push these up into LEADs"):

- [THEORY-1275](../theory.d/THEORY-1275.md), its section "Note of 2026-11-22: the antecedents sampled, and the SGD sweep ([LEAD-175](../leads.d/LEAD-175.md))" (W493 in scratch/studies/owner-waits/manifest.tsv).
