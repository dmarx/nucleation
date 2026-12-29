---
number: 1473
status: Proposed
formerly:
- CLAIM-tmpsyvwo
title: 'Affective architecture is not affective configuration'
short_label: "Affective architecture"
statement: >-
  An organization's affective configuration, the affective states its
  perspectives are in, is distinct from its affective architecture, the
  counterfactual sensitivities by which a change in one perspective's state
  conditions another's later affect under a context and over a horizon,
  identified by intervention and not by correlation; two organizations can
  share a configuration and differ in architecture, and an intervention can
  change the architecture without changing the configuration, so that
  learning, therapy, socialization and institutional reform can be read as
  changes of architecture
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that the sensitivities are fixed by the states, so that
  organizations sharing a configuration cannot differ in how a perturbation
  of one perspective propagates to another; or that no intervention can be
  specified that changes a sensitivity while leaving the states as they
  were, which would make the distinction unobservable. Not defeated by
  architectures that change slowly, or only together with states.
tags:
- emotion-and-affect
- causality
- complex-systems
date: '2026-11-28'
line:
- organizational-affect
- distributed-agency
rests_on:
- CLAIM-1471
complements:
- CLAIM-429
bears_on:
- QUESTION-063
summary: >-
  A9 §5 of the exchange "Hyper Palatable Foods Explained" (ChatGPT,
  2026-11-28), on the owner's U6: "we should characterize affective
  organization not just in terms of the current affective states of its
  perspectives, but also in terms of their **counterfactual sensitivities to
  one another**", K_ij(c, h), with "Affective configuration: {A_i(t)}" and
  "Affective architecture: {K_ij}". The record held the same split for the
  interpretation–cooperation loop, a change of state against a change of
  coupling ([CLAIM-429](CLAIM-429.md), Active), and asks in [QUESTION-063](../questions.d/QUESTION-063.md) how coupling is told
  from a shared drive; not the split for affect. A7 §6's toy model, checked
  here, shows the split by construction; the check is the assistant's
  (Claude, in this session). The wording is A's (ChatGPT, in the
  exchange "Hyper Palatable Foods Explained"); adopting it is the owner's
  call.
---


# CLAIM-1473: Affective architecture is not affective configuration

## The claim

A9 §5: "Consider two people who are both currently calm. One might be highly
responsive to changes in their physiological condition. Another might have
an organizational regime in which physiological demands have relatively
little influence over attention or behavior. Their present personal-level
affective states might be indistinguishable, while their affective
organizations differ substantially." "The relevant difference is
dispositional."

K_ij(c, h) "characterizes how changes in the affective state of perspective
i condition the subsequent affective organization of perspective j, under
context c and over horizon h". It "need not be a scalar"; where cardinal
and differentiable, K_ij = ∂A_j(t+Δt)/∂A_i(t). "But we should prefer an
interventionist interpretation over a merely correlational one", and ask
whether the relation "persist[s] when we account for shared environmental
causes", which is [QUESTION-063](../questions.d/QUESTION-063.md).

"An intervention can change the architecture without immediately changing
the configuration. Psychotherapy, institutional reform, socialization,
physiological adaptation and learning could all potentially be understood
as processes that modify affective architecture."

## Where the record had it

[CLAIM-429](CLAIM-429.md) (Active): in the loop between interpretation and cooperation, "an
intervention can change the loop's state or its coupling", and "where the
coupling does not depend on the state, only the second changes how later
evidence is taken". This claim is that split for affect, across
perspectives and levels. [TERM-051](../terms.d/TERM-051.md)'s drive profile is a related dispositional
description of who drives, but of drive, not affect.

## The model, checked (the assistant)

A7 §6 gives a minimal model of the split: constituent hunger readiness h,
satiation readiness s, gain g, integration weight w and an independent
incentive i, with eat = h·g·w + i, stop = s·(1 − w), net = eat − stop.
Checked with `python3 -I` on 2026-11-28: at A's defaults (h 45, s 70, g 1,
w 0.5, i 35) net = 57.5 − 35 = +22.5, "Readiness toward continued eating".
With h and s held, net is zero at w ≈ 0.304, so changing w alone flips the
composite's disposition: A's "a composite-level disposition can change
without a corresponding change in constituent affect" holds, by
construction. Two readings to keep:

- **The default verdict comes from the ungoverned term.** Without i, net at
  the defaults is −12.5, toward stopping, though satiation readiness (70)
  exceeds hunger readiness (45) only once weighted. The incentive enters
  outside w, so in this model the incentive is the one input governance
  does not condition, which is A5's hyper-palatability hypothesis built in,
  not shown ([CLAIM-1465](CLAIM-1465.md)).
- **w is architecture, h and s configuration.** The model's lesson is this
  claim's, and nothing more: A says so ("only a special illustrative
  case"). A test that the distinction predicts better than standard models
  is [LEAD-321](../leads.d/LEAD-321.md).

## What it does not say

That architecture is easy to measure. A's own condition, that the
sensitivity survive control for shared causes, is the hard part, and
[QUESTION-063](../questions.d/QUESTION-063.md) records that directional measures under a one-sided drive need
not follow the coupling.

## Note of 2026-12-08: Slaby, Mühlhoff and Wüschner (2017), read

From [NOTE-2457](../notes.d/NOTE-2457.md) ([LIT-3743](../literature.d/LIT-3743.md)), filed as [THEORY-2570](../theory.d/THEORY-2570.md). **A parallel.**
The paper's affective roles are "the dynamically stabilized product of a
process of relational coconstitution" (p. 7), and arrangements are
"'conservation devices' in which histories of interaction and of collective
habituation have become sedimented" (p. 8): changes of architecture in this
claim's sense, learned by socialization. The paper's own split is another
one, an arrangement's "organizational set-up" against "its intensive
processuality" (p. 6), not configuration against architecture, and it
offers no interventional test. No relation.
