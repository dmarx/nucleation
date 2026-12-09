---
status: Proposed
title: 'Matched routers stay level with or ahead of governance through game-theoretic ratings, unknown propensities and entrenchment'
statement: >-
  Among specialist denoisers after a reversal of expertise, with the router
  given the same audit records, delay and cost, governance whose procedure
  is Nash averaging or alpha-Rank does worse than loss rates under cycles
  and is moved more by duplicated members, Nash averaging's invariance to
  copies failing when payoffs are estimated from few duels; unknown or
  zero audit propensities and a grant reset leave the region-only router
  ahead; and with continued training both entrench alike, the best router
  matching governance within 0.2% and governance ahead by that margin in
  one of twelve settings
version: 1
history:
- version: 1
  date: '2026-12-09'
  note: >-
    Filed 2026-12-09 by the assistant, carrying out the remainder of
    LEAD-077, from the run filed beside it.
role: thesis
warrant: empirical
defeated_if: >-
  A run of the same design in which governance with a game-theoretic
  procedure, under unknown or zero audit propensities, or with continued
  training, has lower held-out error after the reversal than every router
  given the same audit records, delay, cost and context, each at the
  temperature and forgetting rate it does best at before the reversal, by
  more than 1% on most seeds; a win against a router at a setting tuned for
  governance does not count.
tags:
- self-governance
- learning-theory
- game-theory
date: '2026-12-09'
line:
- distributed-agency
bears_on:
- QUESTION-271
grounds:
- CASE-tmpud1z9
- THEORY-946
complements:
- CLAIM-906
summary: >-
  The finding of the second run for [LEAD-077](../leads.d/LEAD-077.md): the four items its note of
  2026-11-22 left, each run with the router matched. It extends [CLAIM-906](CLAIM-906.md)
  to game-theoretic procedures, propensities, the grant reset and an
  entrenchment arm swept over rate and capacity. Its one exception, a
  margin of 0.2% for governance in one training setting, is what the
  readings filed beside it divide on. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-906 — Proposed; the first run's finding, which this one extends -->
<!-- inactive-ok-file: CASE-tmpud1z9 CLAIM-tmpt72ic CLAIM-tmpn9ku2 — new; the run and the two readings filed with this claim -->

# CLAIM-tmp099ie: Matched routers stay level with or ahead of governance through game-theoretic ratings, unknown propensities and entrenchment

## The claim

In [CASE-tmpud1z9](../cases.d/CASE-tmpud1z9.md), with the router given the same audit records, the same
one-episode delay and the same number of probes as governance, each method
at its best pre-reversal temperature, 12 paired seeds, held-out truth:

- **Cycles.** Nash averaging and alpha-Rank as governance's procedure do
  worse than loss rates and than fixed allocation, 12 of 12. The router
  allocating per item wins against all three, 12 of 12.
- **Duplication.** Three copies of one member raise its operator's weight
  under every mechanism, most under Nash averaging (by 0.18 of the largest
  share, 0.0109 in error). [THEORY-946](../theory.d/THEORY-946.md)'s invariance to copies needs exact
  payoffs. With payoffs estimated from 20 duels a pair, copies doubled the
  copied class's Nash mass (0.33 to 0.68). With exact payoffs they left it
  unchanged (0.35).
- **Unknown propensities.** Governance beats the contextual router (10 of
  12) and loses to the region-only router (12 of 12).
- **Zero propensities.** Governance cannot reallocate and equals fixed
  allocation; no mechanism learns where the audit never looks.
- **Grant reset.** Resetting the grants at the reversal helps governance
  (12 of 12) and still leaves it behind the region-only router (12 of 12).
  The grants carry inertia and nothing a router lacks.
- **Entrenchment.** With continued training both mechanisms entrench alike.
  Where governance held the old incumbent more (next type, ρ 0.2, rank 4)
  it lost by 0.027. In one setting of twelve (new types, ρ 0.05, rank 8)
  governance had lower error than every router at every setting tried,
  0.1976 against 0.1979, on 12 of 12 seeds against the region-only router.

The 1% in the defeat condition is the assistant's choice, set above the
one margin found. Whether that margin counts against [CLAIM-467](CLAIM-467.md) and
[CLAIM-906](CLAIM-906.md) is what the readings filed beside this claim divide on:
[CLAIM-tmpt72ic](CLAIM-tmpt72ic.md) and [CLAIM-tmpn9ku2](CLAIM-tmpn9ku2.md).

## What it does not say

- That no procedure or parameter could win. One target per game-theoretic
  procedure and one intensity were tried.
- Anything about the entrenchment loop in which access is the only way to
  competence and the right member cannot be found without it.
- Anything about real models or organizations.
