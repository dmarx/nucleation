---
status: Open
title: 'At successive checkpoints, clone the learner across controlled formative experiences and compare acquisition policies by developmental prediction accuracy, acquisition regret and transfer, including learned policies against explicit developmental prediction'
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
urgency: medium
method:
- empirical
tags:
- learning-theory
- cognition
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
advances:
- CLAIM-tmplzgyl
- CLAIM-1580
- QUESTION-558
summary: >-
  A's, from §§5 and 9 of the first turn of the exchange on developmental
  active learning the owner pasted on 2026-12-04, proposed for the
  record's checkpoint studies. At each checkpoint the learner is offered a
  choice of formative experiences. Its predictions are recorded, its state
  is cloned, and each experience is realized independently. Policies are
  compared against a counterfactual oracle. It includes A's comparison of
  a directly learned acquisition policy with explicit developmental
  prediction followed by selection, scored on transfer to unfamiliar
  environments. The wording is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: TERM-tmp8qhth THEORY-tmp7abpp THEORY-tmpbstvu THEORY-tmpd7n35 THEORY-tmpgvloq THEORY-tmpyf4tu — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-tmplzgyl — Proposed, Unfetched or new; entries this one is set against or built from -->

# LEAD-tmp8ekee: At successive checkpoints, clone the learner across controlled formative experiences and compare acquisition policies by developmental prediction accuracy, acquisition regret and transfer, including learned policies against explicit developmental prediction

## Design

At each checkpoint:
1. Give the learner a choice among controlled formative experiences.
2. Record its predictions of their consequences.
3. Clone its state, and realize each experience independently.

Compare these policies:

| Policy | What it values |
|---|---|
| Random | No developmental model |
| Uncertainty sampling | Present uncertainty |
| Information gain | Changes to current beliefs |
| Expected error reduction | Improvement on fixed future tasks |
| Learning progress | Present acquisition efficiency |
| Meta-learning | Transfer to later tasks |
| Developmental acquisition | Effects on subsequent inquiry and acquisitions ([TERM-tmp8qhth](../terms.d/TERM-tmp8qhth.md)) |
| Oracle | The observed counterfactual developmental effects |

Measures:
- prospective developmental prediction accuracy;
- acquisition regret, max_a A_dev(a | z) − A_dev(a_chosen | z);
- transfer to unfamiliar problem structures;
- movement of the inquiry frontier.

Watch whether regret falls over training, especially where myopic criteria
pick the wrong experiences. Run the comparison of [CLAIM-tmplzgyl](../claims.d/CLAIM-tmplzgyl.md) as an arm: a learned
acquisition policy ([THEORY-tmpd7n35](../theory.d/THEORY-tmpd7n35.md) is a precedent) against explicit
prediction followed by selection ([THEORY-tmp7abpp](../theory.d/THEORY-tmp7abpp.md), though that predicts
only an immediate effect), scored on transfer.

## What it needs (the assistant's notes)

- **The oracle needs clones.** One learner cannot realize two acquisitions
  from the same state. The pull request filing "developmental
  identifiability" (dmarx/nucleation#934) holds this as a claim that a
  learner cannot repeat an intervention on its own development. Cloning is
  what makes the oracle observable.
- **Regret needs μ after each clone's acquisition.** That is observable
  only if the clones go on to choose their own questions, as in self-play.
- **Baselines exist.** Learning progress has two read baselines,
  [THEORY-tmpgvloq](../theory.d/THEORY-tmpgvloq.md) and [THEORY-tmpyf4tu](../theory.d/THEORY-tmpyf4tu.md), and EPIG is [THEORY-tmpbstvu](../theory.d/THEORY-tmpbstvu.md).

These notes are the assistant's (Claude, in this session); adopting them
is the owner's call.
