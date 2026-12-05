---
number: 321
status: Open
formerly:
- LEAD-tmpkhlh1
title: 'Build organizations that behave alike and differ in affective architecture, perturb them, and test the distinction against standard models of action selection'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
method:
- formal
- empirical
tags:
- emotion-and-affect
- complex-systems
- motivation
- novelty-unchecked
date: '2026-11-28'
line:
- organizational-affect
- distributed-agency
advances:
- CLAIM-1473
- CLAIM-1469
- QUESTION-553
summary: >-
  A9 §14 of the exchange "Hyper Palatable Foods Explained" (ChatGPT,
  2026-11-28), on the owner's U6: "a computational workbench around four
  independently manipulable classes of variables", constituent concerns,
  affective communication, governing relations and cross-level
  organization, with "systems with indistinguishable ordinary behavior but
  differing affective architectures", perturbed. A states the condition a
  meaningful test must meet, that the distinction "improves predictions
  over existing models of regulatory control, motivation and action
  selection, rather than merely showing that the mechanisms can be made
  different by construction", and gives no design for meeting it. Stage
  idea. The wording is A's (ChatGPT, in the exchange "Hyper Palatable
  Foods Explained"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1470 — filed from the same exchange, Proposed or Open -->

# LEAD-321: Build organizations that behave alike and differ in affective architecture, perturb them, and test the distinction against standard models of action selection

## The lead

A9 §14's example: "suppose three modeled organizations all exhibit low
rates of food-seeking behavior. One achieves this through satisfaction of
nutritional requirements, another through attenuation of hunger-related
communication, and another through competing motivational precedence.
Under novel metabolic demands or changes in environmental incentives, these
organizations might respond differently."

| Variable | Intervention |
|---|---|
| Constituent concerns and discrepancies | Change what a perspective maintains or how frustrated it is. |
| Affective communication | Change the reliability, gain or availability of its signals. |
| Governing relations | Change the conditions under which its dispositions acquire authority. |
| Cross-level organization | Change how constituent dispositions jointly constitute composite-level readiness. |

## What it must show

Not that the three can be built; A9 §7's widget already builds them, and
they give the same response by construction (originating demand 15, 90, 90;
response 15 in each, checked with `python3 -I`). It must show that a model
carrying the architecture predicts the responses to perturbation better
than a model of action selection fitted to the same unperturbed behaviour.
That needs a held-out perturbation chosen before fitting. [CLAIM-1470](../claims.d/CLAIM-1470.md)'s
third condition and [QUESTION-553](../questions.d/QUESTION-553.md) add a second test: that the composite
disposition, once changed, "subsequently helps coordinate constituent
activity".
