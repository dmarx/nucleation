---
number: 144
status: Open
formerly:
- LEAD-tmpq1z2m
title: 'Fit the dynamic beta-Bernoulli feature model to a mechanistic organizational simulator that does not assume its prior, with a shared-driver null, and score it on held-out interventions on the coupling'
short_label: "Fit feature model to sim"
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: metadata
stage: specified
delegation: agent
urgency: high
method:
- empirical
- formal
tags:
- probabilistic-modeling
- social-ontology
- novelty-unchecked
date: '2026-11-19'
line:
- distributed-agency
advances:
- QUESTION-276
- CLAIM-1175
operationalized_in:
- CASE-165
- CASE-337
- CASE-498
summary: >-
  The question states that recovery under the model's own prior is not
  enough. Named in [QUESTION-276](../questions.d/QUESTION-276.md). Filed by the backlog audit of 2026-11-19.
---

# LEAD-144: Fit the dynamic beta-Bernoulli feature model to a mechanistic organizational simulator that does not assume its prior, with a shared-driver null, and score it on held-out interventions on the coupling

## What it would do

Build the simulator, fit [CASE-165](../cases.d/CASE-165.md)'s model, compare with modes a shared
exogenous driver produces without interaction, and predict held-out
interventions.

Where the record names it:

- [QUESTION-276](../questions.d/QUESTION-276.md): "feature discovery can be tested against a world that did
  not itself assume IBP-distributed employees"
- [QUESTION-276](../questions.d/QUESTION-276.md): "predicts the effect of intervening on the coupling"

## What would count

Features that beat the shared-driver null and predict interventions answer
[QUESTION-276](../questions.d/QUESTION-276.md); features no better than the null do not.

## Note of 2026-11-22: run, in one linear family, and what remains

<!-- pattern-ok-block: retired-citations CASE-337, CLAIM-910 — new; this date's study and its finding -->
Done by the assistant on this date ([CASE-337](../cases.d/CASE-337.md); code, tests and
outputs under scratch/studies/lead-144/, about twenty minutes of CPU). The
simulator has 24 members in six overlapping groups and three worlds:
coupling along the communication graph, a shared driver per group with no
interaction (the null, its gain tuned to match the within-group
correlation), and half of each. [CASE-165](../cases.d/CASE-165.md)'s finite beta-Bernoulli model
was fitted beside a graph-restricted autoregression, the two combined, the
graph with the true driver observed, and the graph fitted with shocks to
half the members, and every model was scored on held-out pulses and cuts.
By the lead's test the features fail: they are no better than the null
(more of them, better aligned, under the null), and with the graph they
predict interventions no better than the graph alone, which is itself
wrong under the driver ([CLAIM-910](../claims.d/CLAIM-910.md)). Choices made where the lead
left them open: a linear-Gaussian simulator with scalar activity; the
allocation held fixed over 600 days; communication only, no authorization
layer; the null matched on within-group correlation; and two intervention
readings of the features (cause of holders, realized by holders) run as
alternatives, since the model itself fixes neither.

What remains: a joint state-space fit with the features as persistent
latent drivers beside the graph (the arm most likely to defeat the claim);
a nonlinear simulator with team records and authorization, as [CASE-165](../cases.d/CASE-165.md)
§7–8 and [CASE-166](../cases.d/CASE-166.md) describe; and the dynamic parts of [CASE-165](../cases.d/CASE-165.md) (sticky
allocation, per-member activations, social and team terms). Status and
stage are the owner's.

## Note of 2026-11-22: the same test, proposed for a self

In the exchange "Explain First Contact RL" (ChatGPT, shared 2026-11-22), A15 §8 proposed as "the decisive experiment" for a coupled-organization account of the self what this lead runs for an organization: "compare two systems whose ordinary behavior is matched, but whose internal organization differs", one with "several modules responding to a common external driver", the other with "overlapping dispositions that mutually regulate and maintain one another"; then "suppress one mode, interrupt its access to shared information, change a governance relation, or remove the external coordinating signal". It adds outcome measures this lead's held-out scoring could include: whether the two "differ in how they adapt, recover, or form new distinctions" ([CLAIM-532](../claims.d/CLAIM-532.md)'s maintained new distinction). It names the defeater: if the two "remain indistinguishable under appropriately rich intervention histories, then calling one organization a more integrated self adds no demonstrated explanatory value". [CLAIM-414](../claims.d/CLAIM-414.md) holds the finite construction in which matched ordinary trajectories hide such differences and a specified intervention exposes them. The claim this lead would test for the self is [CLAIM-1175](../claims.d/CLAIM-1175.md), whose defeater cites the same outcome. Filed as a note, not a new lead, since the design is this lead's. Status and stage unchanged.

## Note of 2026-12-09: the design pre-registered

<!-- pattern-ok-block: retired-citations CASE-498, ADR-195 — new; the pre-registration and the decision it applies -->
The joint state-space arm run on this date (pull request
dmarx/nucleation#1083, not yet merged) was fitted to worlds its own model
generated, and no world held a perspective realized by its members. Its
pre-registration for the next run, under [ADR-195](../decisions.d/ADR-195.md), is [CASE-498](../cases.d/CASE-498.md). It
adds a realized-perspective world, generates every world by mechanisms none of
the fitted models shares, and fixes the interventions that tell a realized
perspective from a shared driver. The owner reviews it before the run. Status
and stage unchanged.
