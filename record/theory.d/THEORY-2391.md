---
number: 2391
status: Proposed
formerly:
- THEORY-tmpamcsa
promote_when: >-
  A reading of the work confirms that Carroll et al. state that
  engagement-optimizing recommenders have an incentive to shift
  preferences, and propose estimating induced shifts against a safe
  baseline and penalizing them, with a simulated demonstration. Whether
  the account is right is not asserted.
title: 'A recommender can be checked and penalized for the preference shifts it induces'
short_label: "Preference-shift penalty"
statement: >-
  Carroll, Dragan, Russell and Hadfield-Menell argue that a recommender
  optimizing engagement has an incentive to shift its users' preferences,
  and propose that its designers estimate before deployment the shifts a
  policy would induce, with a model of preference dynamics learned from
  interaction data, judge them against shifts taken as safe, such as those
  a baseline of natural or non-manipulative recommendation would produce,
  and penalize the rest in training; in simulation they find that
  reinforcement-learning recommenders induce such shifts and that the
  penalty reduces them while keeping much of the engagement
version: 1
tags:
- persuasion-and-influence
- search-and-ranking
date: '2026-12-02'
source:
- LIT-3360
corroborates:
- CLAIM-1430
bears_on:
- QUESTION-070
summary: >-
  Carroll, Dragan, Russell and Hadfield-Menell, Estimating and Penalizing
  Induced Preference Shifts in Recommender Systems (2022). The account the
  record expects to draw from the work, attributed at the owner's
  direction of 2026-12-02 ("and yes, go ahead and write expected readings
  where they're still needed"). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a claim
  resting on it carries its Proposed standing, and is a reason to read the
  work sooner (the owner, 2026-12-02). The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1430 — not in force; the unread source and the entries the expected account is read against, cited as not settled -->

# THEORY-2391: A recommender can be checked and penalized for the preference shifts it induces

Micah Carroll, Anca Dragan, Stuart Russell and Dylan Hadfield-Menell (2022),
Estimating and Penalizing Induced Preference Shifts in Recommender Systems,
ICML 2022, arXiv 2204.11966, [LIT-3360](../literature.d/LIT-3360.md).

## The account, as expected

Carroll, Dragan, Russell and Hadfield-Menell argue that a recommender
optimizing engagement has an incentive to shift its users' preferences, and
propose that its designers estimate before deployment the shifts a policy
would induce, with a model of preference dynamics learned from interaction
data, judge them against shifts taken as safe, such as those a baseline of
natural or non-manipulative recommendation would produce, and penalize the
rest in training; in simulation they find that reinforcement-learning
recommenders induce such shifts and that the penalty reduces them while
keeping much of the engagement.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1430](../claims.d/CLAIM-1430.md): what users choose stops being evidence that the
system serves them once the system can move those choices, which is the
paper's premise; its remedy is [CLAIM-1430](../claims.d/CLAIM-1430.md)'s second reach, engineering
demand, made a quantity to penalize. It bears on [QUESTION-070](../questions.d/QUESTION-070.md): the shift is
induced by a learning system with no one intending it. Beside [THEORY-258](THEORY-258.md),
which finds a feedback-optimized policy targeting the users it can most
easily harm, it is the design-side response to the same incentive.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The results are in simulation with a
stipulated model of user preference change. Which shifts count as safe is
fixed by the designers' choice of baseline, so the paper relocates the
question of warranted change rather than answering it; the later work
([THEORY-2387](THEORY-2387.md)) is known to make that point itself.
