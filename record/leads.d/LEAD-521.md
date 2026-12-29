---
number: 521
status: Open
formerly:
- LEAD-tmpzcxxv
title: 'Fit relational event models to gang conflict to test whether a rivalry is individuated as a generating relation'
short_label: "Fit gang event models"
stage: idea
delegation: human
method:
- empirical
- operationalization
urgency: medium
blocked_on: >-
  Event-level gang conflict data with the identities of the individuals
  involved, such as the Los Angeles data of Gravel and colleagues or the
  Chicago homicide network of Papachristos (LIT-4239), which are held by their authors
  or by police agencies under access agreements.
tags:
- network-science
- individuation
- social-science
date: '2026-12-14'
line:
- distributed-agency
advances:
- CLAIM-1600
- CLAIM-2017
- CLAIM-2016
summary: >-
  A17 §2 of the exchange "Wars of the Roses" (ChatGPT, 2026-12-14) offers
  Gravel and colleagues' 2023 relational event models of Los Angeles gang violence ([LIT-4216](../literature.d/LIT-4216.md), not read) as "an empirical opening
  for distinguishing a sequence of responses to specific harms from an
  established relational organization with its own persistence dynamics",
  and says it "does not yet establish that the conflict satisfies the
  project's stronger criteria for individuality". This lead maps those
  models onto [CLAIM-1600](../claims.d/CLAIM-1600.md)'s three conditions for an individuated generating
  relation. The pointer is A's (ChatGPT, at A17); the design is the
  assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-2017, CLAIM-2016 — Proposed; the claims of this filing that the lead would test -->

# LEAD-521: Fit relational event models to gang conflict to test whether a rivalry is individuated as a generating relation

## Why

A17 §2 reports that in three years of Los Angeles gang conflict, as A
summarizes the paper, four mechanisms were compared: retaliation ("A
previous injury prompts a response"), rivalry ("An established
antagonistic relationship predicts subsequent conflict"), inertia ("Past
aggression predicts continued aggression toward the same group") and
reputation. "Their findings suggest that retaliation matters, but
**established rivalry and inertia are stronger predictors of subsequent
violence**." A: "This provides an empirical opening for distinguishing a
sequence of responses to specific harms from an established relational
organization with its own persistence dynamics."

The exchange's question, from the owner's U6 ([CLAIM-2017](../claims.d/CLAIM-2017.md)), is whether
a feud is an organization in its own right. [CLAIM-1600](../claims.d/CLAIM-1600.md) gives a criterion
for when a recurring conflict is individuated: a relation generates its
manifestations, persists while they turn over, and supports predictions or
interventions that treating each manifestation separately would miss. A
relational event model can estimate each of these three.

## The design

1. **A generating relation.** Fit a relational event model to dated
   attacks between groups. It should have a retaliation term (the hazard
   of an attack by B on A rises after an attack by A on B, then decays) and
   a dyad-level term for persistent rivalry (a propensity for the pair that
   does not decay between events). Condition 1 holds for a dyad if its
   rivalry term is needed beyond retaliation and inertia.
2. **Persisting through turnover.** Add the identities of the individuals
   in each event. Test whether a dyad's rivalry term holds across periods
   in which the individuals involved are wholly replaced, compared with the
   periods before and after. A rivalry carried by particular people falls
   when they leave. A rivalry carried by the relation does not. This is
   [CASE-098](../cases.d/CASE-098.md)'s pattern, a rivalry that outlives its carriers, put to
   measurement.
3. **Predictive gain.** On held-out later periods, compare the next-event
   prediction of a model with the dyad-level terms against one with only
   event-to-event retaliation. Condition 3 holds if the first does better.
4. **Both levels.** Where the data carry a measure of group cohesion, add
   cross-lagged terms for [CLAIM-2016](../claims.d/CLAIM-2016.md)'s two paths: hostility received
   predicting later cohesion, and cohesion predicting later attacks.

Gravel and colleagues' finding of little dominance hierarchy is a reminder
that A's mechanisms are the paper's, not general. Step 2 needs
individual-level data that the published models may not use.

## What it would settle

If conditions 1 to 3 hold for some dyads, those rivalries are individuated
relations in [CLAIM-1600](../claims.d/CLAIM-1600.md)'s sense, which is evidence for [CLAIM-2017](../claims.d/CLAIM-2017.md)'s
feud as an organization at the dyad level. If only retaliation is needed,
the conflict is a chain of responses, and the feud-as-organization reading
has no support in that system.
