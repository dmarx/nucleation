---
number: 476
status: Active
formerly:
- CASE-tmpo6hrx
title: 'Numeric check of siphons, self-replicable siphons and RAF sets on the production-cycle model'
short_label: "Siphon and RAF check"
statement: >-
  Over 300 random production graphs of two to seven capacities, written as
  reaction networks with one catalytic reaction per production edge and a
  decay reaction per capacity, the siphons were exactly the nonempty
  ancestor-closed sets when production vanishes only as every producer
  does (300 of 300), while with production needing every producer 209
  graphs had siphons that were not ancestor-closed; no network had a
  conservation law; every siphon was critical and drainable; a minimal
  siphon was self-replicable exactly when it held a production cycle (300
  of 300); and the maximal RAF of the system making each capacity from
  food under its producers' catalysis was exactly the set of capacities
  with a cycle among their ancestors (300 of 300). In 60 mass-action runs
  every acyclic graph went extinct; in 60 runs on cyclic graphs the
  vanished set was always a siphon; a two-cycle with decay 1 died at
  production rates 0.5 and 0.9 and persisted at 1.1 and 2.0
version: 1
standing: documented
kind: executed-study
tags:
- mathematics
- complex-systems
date: '2026-12-08'
line:
- formal-apparatus
- distributed-agency
illustrates:
- CLAIM-516
draws_on:
- THEORY-2587
- THEORY-2617
- THEORY-2612
bears_on:
- QUESTION-580
summary: >-
  Run on 2026-12-08 for [LEAD-399](../leads.d/LEAD-399.md) by scratch/studies/lead-399/crn_check.py
  (tested by test_crn_check.py; output in crn_check_results.json; seed
  399), CPU, numpy and scipy, about ten seconds. It checks by enumeration
  and linear programming the definitions of Angeli, De Leenheer and Sontag
  (siphon, P-semiflow), Deshpande and Gopalkrishnan (critical, drainable,
  self-replicable) and Hordijk (the RAF algorithm) on [CLAIM-516](../claims.d/CLAIM-516.md)'s model,
  and runs the mass-action dynamics with a crowding term 2C → C to bound
  them. A check of [CLAIM-1969](../claims.d/CLAIM-1969.md)'s proofs on small cases, not a proof.
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1969 — Proposed; the claim the check checks -->

# CASE-476: Numeric check of siphons, self-replicable siphons and RAF sets on the production-cycle model

## Set-up

[CLAIM-516](../claims.d/CLAIM-516.md)'s capacities are written as species. Production is a catalytic
reaction C_j → C_j + C_i for each production edge j → i ("or" production:
Pᵢ = Σⱼ kⱼᵢcⱼ, vanishing only when every producer does, [CLAIM-516](../claims.d/CLAIM-516.md)'s
hypothesis read literally), or one reaction Σⱼ C_j → Σⱼ C_j + C_i needing
every producer ("and" production, vanishing when any producer does). Each
capacity decays, C_i → 0, and for the runs also crowds, 2C_i → C_i. Random
graphs (self-loops allowed) of 2 to 7 capacities, edge probability 0.1 to
0.5; random acyclic graphs for the extinction runs.

## Results (crn_check_results.json)

| check | result |
|---|---|
| siphons = ancestor-closed sets, "or" production | 300 / 300 |
| ancestor-closed sets are siphons, "and" production | 300 / 300 |
| graphs with a siphon not ancestor-closed, "and" production | 209 / 300 |
| no P-semiflow (no conservation law) | 300 / 300 |
| every siphon critical and drainable | 300 / 300 |
| minimal siphon self-replicable iff it contains a cycle | 300 / 300 |
| maxRAF = capacities with a cycle among their ancestors | 300 / 300 |
| acyclic graphs extinct, mass action (production up to 7.5, decay 1) | 60 / 60 |
| vanished set is a siphon, cyclic graphs | 60 / 60 |
| two-cycle, decay 1: production 0.5, 0.9 / 1.1, 2.0 | extinct / persists (0.1, 1.0) |

A single reaction f → p catalysed by p, and one catalysed only by food,
are each returned as RAFs.

## What it shows and does not

It confirms on small cases the correspondences that [CLAIM-1969](../claims.d/CLAIM-1969.md) proves:
the record's ancestor-closed sets are Angeli, De Leenheer and Sontag's
siphons (under "or" production only), its production cycle is Deshpande
and Gopalkrishnan's self-replicability and Hordijk and Steel's RAF
condition, and its model never meets either paper's persistence condition.
It illustrates [CLAIM-516](../claims.d/CLAIM-516.md): acyclic graphs die whatever the production rate,
and a cycle persists or not with the rate. Random graphs of this size and
one seed are not a proof, and the runs are finite-time: "extinct" means
every amount below 10⁻⁶ at time 400.
