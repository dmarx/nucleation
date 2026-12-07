---
number: 1623
status: Active
formerly:
- CLAIM-tmp8haei
title: 'A portfolio served from one preparation is what makes interrogation strategic'
statement: >-
  The condition under which interrogating a producer is a genuine game,
  that one preparation fixed before a request arrives must serve several
  possible requests through shared state or resources, is the condition of
  a producer keeping a portfolio of heterogeneous requirements, so the
  portfolio a service accumulates over its horizon is what makes its
  interrogation strategic and its preparation something to be governed
  across the portfolio rather than request by request; this does not show
  that the portfolio's frustration or the individuation of its
  obstructions arises from the game
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: interpretive
defeated_if: >-
  A producer that keeps a portfolio of heterogeneous requirements served
  from one preparation fixed in advance, against which the worst query
  distribution is a single query whose best response is attainable for
  every query at once; or one with no portfolio, serving each request from
  preparation chosen after it arrives, whose interrogation still has a
  mixed query strategy at equilibrium.
tags:
- game-theory
- operations-research
- society-and-governance
date: '2026-12-02'
line:
- readiness
- distributed-agency
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1032
- CLAIM-1599
bears_on:
- QUESTION-555
- QUESTION-524
summary: >-
  A48 §2.7.2, last paragraphs, of the exchange "Branch · Branch · Propose
  Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), from the
  manuscript sketch: a join of [CLAIM-1032](CLAIM-1032.md)'s condition for a genuine
  interrogation game with the owner's portfolio of U16 of "Propose
  Executive Summaries" ([CLAIM-1599](CLAIM-1599.md)). The narrowing in its last clause,
  and the controls of the run, are the assistant's (Claude, in this
  session), after the audit of A46–A48 (item 5.3); outline item F3 of the
  work organizational-origins-of-misalignment. The wording is A's
  (ChatGPT, at A48 of the exchange "Branch · Branch · Propose Executive
  Summaries"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1032 CLAIM-1599 ARG-230 — Proposed; the two claims joined and the argument for the first -->

# CLAIM-1623: A portfolio served from one preparation is what makes interrogation strategic

## The claim

A48 §2.7.2 builds the coupled case: a unit of preparatory capacity split
x₁ + x₂ = 1 between two possible requirements before learning which will
arrive, with loss Lᵢ = 1 − xᵢ. "The difference does not arise from a
reduction in the producer's capacity to respond to either requirement
considered separately. It arises because the responses must be realized
through a shared organization established before the particular
requirement becomes known." Then: "The producer must govern a portfolio of
possible requirements through a maintained organization. This is closely
related to the developmental problem of service provision. A producer that
acquires commitments across a range of consumers must often maintain
capacities whose organization cannot be separately optimized for every
possible demand."

## The join ([ADR-075](../decisions.d/ADR-075.md))

[CLAIM-1032](CLAIM-1032.md) (with [ARG-230](../arguments.d/ARG-230.md)): the interrogation game is a game, with a mixed
query strategy at equilibrium, only when one prepared policy must serve
several queries through shared state or resources. [CLAIM-1599](CLAIM-1599.md), the
owner's: a service becomes complex through the portfolio of heterogeneous
consumers it must keep over its horizon. Neither says that the second is
the first's condition. The join does, and it settles a comparison they
leave open: a producer whose portfolio is served from separate pools, or
from preparation chosen after each request, has a portfolio and no game.
So the portfolio makes interrogation strategic only through shared
preparation, and that is the route this claim names (explanatory
integration).

## The check

Run with `python3 -I` on 2026-12-02 (the script is short enough to give):

```python
# F3: A48 s2.7.2. Shared preparation x1+x2=1, loss L_i = 1 - x_i.
import itertools
grid = [i/1000 for i in range(1001)]
V, xs = min((max(1-x, 1-(1-x)), x) for x in grid)
print("shared preparation, fixed before the query: V =", V, "at x1 =", xs)
# uniform query distribution: expected loss is 1/2 for every allocation -> producer indifferent, value 1/2
print("uniform query, expected loss over allocations: min", min(0.5*(1-x)+0.5*x for x in grid), "max", max(0.5*(1-x)+0.5*x for x in grid))
# a pure query against x1=1/2 also gives 1/2: equilibrium (uniform, x=1/2) value 1/2
print("best response of query to x1=1/2:", max(1-0.5, 1-0.5))
# control 1: preparation chosen after the query arrives -> loss 0, no game
print("control, allocate after query: loss", max(min(1-x for x in grid), min(1-x for x in grid)))
# control 2: separate pools, a unit for each requirement -> decomposes, worst-query value 0
print("control, separate unit per requirement: V =", max(1-1, 1-1))
# control 3: a portfolio served from separate pools but under one total budget 1 -> shared again
print("control, separate pools under one budget = shared: V =", V)
```


| arrangement | worst-case loss |
|---|---|
| shared unit, fixed before the query (A's case) | 0.5, at x₁ = 1/2 |
| uniform query distribution, any allocation | 0.5 (the producer is indifferent; with x₁ = 1/2 an equilibrium, as A says) |
| control: preparation chosen after the query | 0 |
| control: a separate unit for each requirement | 0 (decomposes; [CLAIM-1032](CLAIM-1032.md)'s single worst query) |
| control: separate pools under one total budget | 0.5 (shared again) |

Every value of A's reproduces; the controls show the game appears with the
shared preparation and disappears without it.

## What it does not say

The audit's gap, stated by the assistant: non-decomposable robust design is
not the complexity of U16, which is frustration among demands, the
individuation of recurring obstructions and the governance they call for.
The construction shows only that preparation must be governed across the
portfolio. A48 itself warns: "The conclusion should not be generalized into
a claim that every coupled response problem requires a genuinely mixed
equilibrium." And the payoffs of the diagnostic and developmental forms of
the game remain [QUESTION-524](../questions.d/QUESTION-524.md)'s.
