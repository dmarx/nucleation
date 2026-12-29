---
number: 1483
status: Proposed
formerly:
- CLAIM-tmpgi8hw
title: 'Under abundance, richer appraisal thins as one over the population, and vanishes only where assurance has budget priority'
short_label: "Plenty thins appraisal"
statement: >-
  In A18's budget model, with N candidates, a fixed budget B, an adequacy
  check costing 2 per candidate, a pass rate a and richer appraisal costing
  8 per adequate candidate, assurance taken first, the share of adequate
  candidates that get richer appraisal is min(1, (B − 2N)/(8aN)) while 2N <
  B and zero once N ≥ B/2; under any fixed split of the budget instead,
  that share falls as one over N and never reaches zero; so falling
  coverage as production grows is dilution, true of any fixed budget,
  while its collapse to nothing, the crowding-out A18 reads from the model,
  comes from the priority the model stipulates for assurance
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the computation: a value of the model's
  coverage that differs from min(1, (B − 2N)/(8aN)) for 2N < B, a positive
  coverage at N ≥ B/2 under assurance priority, or a fixed split under
  which coverage reaches zero at finite N.
tags:
- mathematics
- society-and-governance
- operations-research
date: '2026-11-28'
line:
- formal-apparatus
- scholarly-publishing
summary: >-
  A gap fill ([ADR-137](../decisions.d/ADR-137.md), the model's reading) for A18 §13 of the exchange
  "Explain Questions Answer Game" (ChatGPT, 2026-11-28), whose figure
  stipulates "QA receives budget priority" and whose text concludes: "The
  model reveals a possible crowding-out mechanism. As production expands,
  the institution may devote increasingly large portions of its evaluative
  budget to basic assurance." Checked with `python3 -I`. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-272, CLAIM-1485 — Proposed, Rejected or new; filed or cited in the filing of 2026-11-28 from the exchange "Explain Questions Answer Game" -->

# CLAIM-1483: Under abundance, richer appraisal thins as one over the population, and vanishes only where assurance has budget priority

## The derivation

A18's figure: checked = min(N, ⌊B/2⌋), adequate = a·checked, remainder =
B − 2·checked, appraised = min(adequate, ⌊remainder/8⌋), coverage =
appraised/adequate. For N ≤ B/2 every candidate is checked and coverage =
min(1, (B − 2N)/(8aN)) up to the floor; for N ≥ B/2 the remainder is 0.

At A's defaults (B = 400, a = 0.8), computed with `python3 -I`: coverage
is 0.925 at N = 50, 0.3125 at N = 100, 0.10 at N = 150 and 0 from N = 200.

With a fixed split, a share f of B to appraisal: appraised = min(aN,
fB/8), coverage = min(1, fB/(8aN)), positive for every N and falling as 1/N.

## What it changes

[CLAIM-1485](CLAIM-1485.md)'s crowding-out clause, that assurance takes an increasing portion of
the budget, is true in the model because the model gives assurance
priority. What any fixed budget gives is dilution: per-candidate richer
appraisal falls as production grows, whatever the allocation. The two
predict differently: under priority, an institution's richer appraisal
stops at a volume threshold; under dilution it thins smoothly. Which holds
of conference reviewing or code review is empirical. [ARG-272](../arguments.d/ARG-272.md) records the
support judgement.
