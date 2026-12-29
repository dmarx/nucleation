---
number: 1775
status: Proposed
formerly:
- CLAIM-tmpl4xlj
title: 'For a Bayesian learner with a fixed hypothesis space and likelihood, the posterior is a sufficient developmental state'
short_label: "Posterior is sufficient"
statement: >-
  If a learner updates by Bayes' rule on a fixed hypothesis space with a
  fixed likelihood, its response to any future evidence, and so every way
  an acquisition changes how it will later learn, is a function of its
  current posterior; a state description that adds the learner's
  susceptibility, formulable questions or learning organization to its
  beliefs adds nothing for such a learner, and has content only for
  learners whose hypothesis space, representation or update rule can
  change
role: thesis
warrant: demonstrated
defeated_if: >-
  A Bayesian learner on a fixed hypothesis space with a fixed likelihood
  whose posterior predictive response to some later evidence differs
  between two histories that yield the same posterior.
version: 1
tags:
- learning-theory
- probabilistic-modeling
date: '2026-12-04'
line:
- learning-and-inquiry
- formal-apparatus
grounds:
- THEORY-2447
- THEORY-2452
bears_on:
- QUESTION-495
summary: >-
  The assistant's fill of a gap in §6 of the first turn and §1 of the
  second turn of the exchange on developmental active learning the owner
  pasted on 2026-12-04. A proposes posing active inquiry over
  "developmental states, rather than merely over present beliefs", with
  the state z = (K, ρ, Q, g). A does not say for which learners that
  differs from the belief state. The derivation is one line. Deep Adaptive
  Design's permutation argument ([THEORY-2447](../theory.d/THEORY-2447.md)) is the same fact for
  designs. The survey's belief-MDP state ([THEORY-2452](../theory.d/THEORY-2452.md)) is posterior
  plus physical state. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations DISTINCTION-016, THEORY-2447, THEORY-2452 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations THEORY-2261 — Proposed, Unfetched or new; entries this one is set against or built from -->

# CLAIM-1775: For a Bayesian learner with a fixed hypothesis space and likelihood, the posterior is a sufficient developmental state

## The derivation

Let H be the hypothesis space and p(y | h, a) the likelihood, both fixed.
After a history D, the learner holds p(h | D).
- Its predictive for a later design a is ∫ p(y | h, a) p(h | D) dh.
- Its update on (a, y) is p(h | D, a, y) ∝ p(y | h, a) p(h | D).

Both depend on D only through p(h | D). So two histories with the same
posterior give the same response to every later sequence of evidence. Every
quantity a design policy or acquisition value can use is then a function
of the posterior. This is why the optimal policy in [THEORY-2447](../theory.d/THEORY-2447.md) depends
on the history only through the posterior. It is also why sequential
design is a belief MDP ([THEORY-2452](../theory.d/THEORY-2452.md)).

## What follows

- **For A's state z = (K, ρ, Q, g).** For such a learner, ρ (susceptibility)
  is a function of the posterior. Q (formulable questions) is fixed by H. K
  and g add nothing the posterior lacks. A's richer state is not wrong, but it
  has content only when H, the representation or the update rule can change.
  Examples: a network whose features move, a learner acquiring a notation, a
  scientist enlarging a model class. That is the exchange's own extension of
  Jiang and Lucas, from a prior over a fixed class to "the organization through
  which hypotheses become formulable".
- **For [DISTINCTION-016](../distinctions.d/DISTINCTION-016.md).** Every acquisition of such a learner is epistemic in the
  distinction's criterion. That gives the distinction an observable side.
- **For dual control ([THEORY-2261](../theory.d/THEORY-2261.md)).** Its information state is this
  posterior. A's extension to actions that transform "the mechanisms
  through which information becomes useful" goes past dual control only for
  learners outside this claim's hypothesis.

## What it does not say

- That a Bayesian learner's susceptibility cannot change. It changes with
  the posterior; [THEORY-2452](../theory.d/THEORY-2452.md) shows the linear-Gaussian case, where the
  change is even independent of the data.
- That non-Bayesian learners lack a sufficient state. It says only that the
  posterior is not it.
