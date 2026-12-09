---
status: Proposed
title: 'Features fitted jointly with the graph separate a common driver from coupling, as the driver'
statement: >-
  Where a shared external driver and members' coupling produce the same
  within-group correlation, beta-Bernoulli features fitted jointly with the
  communication graph, as persistent latent drivers in one state-space
  model, tell the two apart: they take the driver and leave the coupling to
  the graph, so that the features are many and group-shaped where nobody
  interacts and few where members do; given enough observation (here 2,400
  days, not 600), the fit's predictions of held-out pulses and cuts
  approach those of the graph with the driver observed
version: 1
role: thesis
warrant: empirical
defeated_if: >-
  In the linear family of CASE-337, or a stated wider one, either (a) the
  joint fit's feature count, feature variance share or alignment with the
  groups fails to separate coupled worlds from their matched driver nulls
  across a further set of organizations (the ranges overlap), or is larger
  under coupling; or (b) with 2,400 days or more of observation, its
  driver-world cut error stays within a factor of two of the graph alone's,
  or its pulse error exceeds twice the observed driver's, across
  organizations; or (c) a sampler that reaches a higher likelihood than the
  one used here puts the shared movement back into the graph's coupling.
tags:
- probabilistic-modeling
- social-ontology
- causality
date: '2026-12-09'
line:
- distributed-agency
bears_on:
- QUESTION-276
grounds:
- CASE-tmpp4s8z
complements:
- CLAIM-910
summary: >-
  Found by [LEAD-144](../leads.d/LEAD-144.md)'s run of 2026-12-09 ([CASE-tmpp4s8z](../cases.d/CASE-tmpp4s8z.md)), the arm
  [CLAIM-910](CLAIM-910.md)'s defeater names. Fitted jointly with the graph, the features
  separated the worlds in all seven organizations (0 to 2 features under
  coupling, 6 to 8 under the driver), in the direction that marks the
  common cause; at 600 days the driver world's cut error was halved (0.10
  against the graph's 0.18, the observed driver's 0.006), and at 2,400
  days it was 0.023 against 0.19 and 0.003, with pulses within 1.4 times
  the observed driver's. What this does to CLAIM-910 admits three readings,
  filed below as alternatives for the owner. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-tmpp4s8z CASE-337 CLAIM-910 — new and Proposed; the study this claim rests on, the study it varies, and the claim it is read against -->

# CLAIM-tmpkngzj: Features fitted jointly with the graph separate a common driver from coupling, as the driver

## The claim

Take the setting of [CLAIM-910](CLAIM-910.md): overlapping working groups whose members'
activity shows the same within-group correlation whether they influence
one another along their ties or each group answers to an external driver
of its own. Fit, instead of features then graph, one model in which the
graph's coupling and persistent latent drivers under the beta-Bernoulli
prior compete for the same movement. Then:

1. The fit tells the worlds apart, from activity and the graph alone. In
   every organization of [CASE-tmpp4s8z](../cases.d/CASE-tmpp4s8z.md) the driver world gave more features
   (6 to 8 against 0 to 2), a larger share of variance to them (0.24 to
   0.49 against 0.04 to 0.11) and features matching the groups (Jaccard
   0.82 against 0.04).
2. It tells them apart as the driver. The feature statistic is large where
   nobody interacts and small where members do; the coupling is what the
   graph keeps.
3. Its intervention predictions depend on how much it has seen. At 600
   days the driver world's invented coupling is halved and its cut error
   remains about fifteen times the observed driver's; in the mixed world it
   gains nothing. At 2,400 days (five organizations) its pulse error is
   within 1.4 times the observed driver's, its cut error 0.023 where the
   graph's is 0.19 and the observed driver's 0.003, and the mixed world's
   half coupling is recovered; under coupling it equals the graph
   throughout.

## Three readings for [CLAIM-910](CLAIM-910.md)

The result does not settle what it does to [CLAIM-910](CLAIM-910.md), and the readings
would be filed differently. They are the owner's to choose between.

- **A. [CLAIM-910](CLAIM-910.md) is defeated in its first clause and should be narrowed.**
  Its statement says features "do not tell them apart". That holds of the
  bare model and of the two-stage fit it was run on, and not of a joint
  fit, which does. Its defeater (a) asked for a statistic "larger in
  coupled worlds"; that wording assumed the separating feature would mark
  interaction, and a separation the other way round still refutes "do not
  tell them apart". On this reading [CLAIM-910](CLAIM-910.md) is revised to two-stage and
  bare procedures, and this claim objects to its first clause.
- **B. [CLAIM-910](CLAIM-910.md) stands by its own defeater, and this corroborates its
  point.** Defeat (a) is not met, since the statistic is larger under the
  driver. Defeat (b) is not met at the study's scale (600 days), nor by
  the letter at 2,400, where the cut error is still five to ten times the
  observed driver's. And the result confirms what [CLAIM-910](CLAIM-910.md) drew from
  [CASE-337](../cases.d/CASE-337.md): what the features under this prior track is the common cause,
  not the interaction; a perspective claimed from them gets no support. On
  this reading the relation is `corroborates`.
- **C. [CLAIM-910](CLAIM-910.md)'s negative is one of scale.** With four times the data the
  joint fit does what defeat (b) asks for in substance: pulses within twice
  the ceiling, cuts within a few hundredths of the truth where the graph
  errs by a fifth, no loss under coupling. The two-stage and 600-day
  failures are of sample size and search, not of the prior. On this
  reading [CLAIM-910](CLAIM-910.md) should state its scale, and its (b) is met for pulses
  and missed for cuts only by a ratio to a near-zero ceiling.

The assistant's lean, if one is wanted, is that the readings are not
exclusive: A on the first clause, B on what the features mean, C on the
intervention clause. Which to adopt is the owner's call.

## What follows for [QUESTION-276](../questions.d/QUESTION-276.md)

[QUESTION-276](../questions.d/QUESTION-276.md)'s condition (ii), separating modes from those a common cause
produces, is met by the joint fit, but as a common-cause detector: what the
features find is the null. A perspective realized by interaction would be,
in this model, what the graph keeps, which no feature represents. Its
condition (iii) is met at 2,400 days in this family for pulses and, nearly,
for cuts. So the inferred structure predicts interventions better than the
relations alone when it is fitted with them, and because it absorbs what
is not organization.

## What it does not say

- Anything beyond the linear family, one size and one coupling strength,
  or beyond a driver whose membership is the groups'.
- That 600 days could not suffice with a better sampler (split-merge,
  tempering): the chains disagreed, and the mixed world's best chain fell
  short of the truth's likelihood.
- That [CASE-165](../cases.d/CASE-165.md)'s dynamic model would behave alike: its sticky allocation,
  per-member activations and social and team terms were not run, nor was a
  nonlinear simulator.
