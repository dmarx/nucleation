---
number: 1762
status: Proposed
formerly:
- CLAIM-tmpix6ba
title: 'Acquisitions an inquirer chooses are confounded with where its inquiry was already going'
short_label: "Learner choice confounds"
statement: >-
  Where acquisitions are chosen by the inquirer, the questions reached
  after an acquisition reflect both its effect and the trajectory that led
  the inquirer to choose it, so the observed conditional of later
  questions on an acquisition differs in general from its interventional
  effect; a model fitted to such histories overprices capabilities that
  inquiries acquire when they are already heading where those capabilities
  pay, and the difference vanishes only under controlled acquisitions or
  an assumption, such as no unobserved common cause of choice and outcome,
  that identifies the effect
role: thesis
warrant: demonstrated
defeated_if: >-
  A showing that in inquiry an acquisition's choice is independent of the
  inquirer's prior direction given what the model observes, so that the
  observed and interventional conditionals coincide; it is not defeated by
  cases where they happen to coincide, which the claim allows.
version: 1
tags:
- causality
- cognition
- epistemology
date: '2026-12-03'
line:
- learning-and-inquiry
- readiness
rests_on:
- CLAIM-1755
bears_on:
- QUESTION-575
summary: >-
  Fills a gap in A's §1 (the synthesis the owner pasted on 2026-12-03):
  A says the conditional and counterfactual tiers "demand something
  stronger" than trajectory regularities but does not say why. The reason
  is the standard one of confounding by indication, here by direction: an
  inquirer acquires what its inquiry was going to need. The check is
  below. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1823 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CLAIM-1762: Acquisitions an inquirer chooses are confounded with where its inquiry was already going

## The gap it fills

A's §1 says the second and third tiers, "when tested against actual
controlled interventions, demand something stronger". The paste does not
say what makes observed trajectories insufficient. Without that, the
claim that the learner must model causal organization rests on the
phrase "controlled interventions" alone.

## The argument

Let D be the inquiry's direction before an acquisition, a whether the
capability is acquired, and Q the questions reached later. If the
inquirer chooses a, then D causes a; and D causes Q whether or not a is
acquired. Then P(Q | a) mixes the effect of a with the dependence of Q on
D, and P(Q | a) ≠ P(Q | do(a)) in general. This is the textbook back-door
case: a common cause of treatment and outcome. In a two-direction example,
an inquiry heading toward questions a capability serves acquires it with
probability 0.9, and one heading elsewhere with 0.1. The capability then
looks valuable under observation even if its effect on Q is nil. Its
observed lift equals the difference between the directions, weighted by
the choice probabilities. Computed with `python3 -I`: with Q depending
only on D (P(Q=1|D=1)=0.8, P(Q=1|D=0)=0.2, equal priors), P(Q=1|a=1) =
0.74 and P(Q=1|a=0) = 0.26, against an interventional effect of 0.

## What follows

- A predictor of acquisition utility trained on inquiries' own choices
  learns, in part, which inquiries choose what. That is [CLAIM-1580](CLAIM-1580.md)'s
  first tier, momentum, mislabelled as the second.
- An artificial learner's checkpoints can be copied and given different
  acquisitions. That is a controlled intervention, which a human inquiry
  cannot have ([CLAIM-1823](CLAIM-1823.md)).
