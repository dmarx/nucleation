---
number: 1824
status: Proposed
formerly:
- CLAIM-tmpx0l08
title: 'Histories equated by a finite family of tests need not form a state space'
short_label: "Tests may not fix states"
statement: >-
  The partition of histories by equal predictions on a family of tests is
  a state space, one whose class after a further intervention and outcome
  is fixed by the class before, only if the family is closed under
  prefixing by those interventions and outcomes, as the family of all
  tests is; for a finite or otherwise unclosed family two histories can
  agree on every test and disagree after a common continuation, so the
  quotient by such a family is a sufficient statistic for those
  predictions and not a developmental predictive state
role: thesis
warrant: demonstrated
defeated_if: >-
  A family of tests not closed under prefixing for which agreement on the
  family always survives every common continuation, for every process; a
  single family that happens to be closed for a given process does not
  defeat it.
version: 1
tags:
- information-theory
- cognition
date: '2026-12-03'
line:
- learning-and-inquiry
- formal-apparatus
rests_on:
- CLAIM-1732
uses:
- TERM-062
summary: >-
  Fills a gap in A's §4, in the synthesis the owner pasted on 2026-12-03.
  A calls the quotient H/∼_T "a developmental predictive state space", but
  a state must update: classes must be preserved when both histories are
  extended alike. That needs the test family closed under prefixing (a
  right congruence). Causal states and PSRs have it because they quantify
  over all futures or all tests; a finite declared family, which A's
  approximation and measurement programme use, does not. The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---

# CLAIM-1824: Histories equated by a finite family of tests need not form a state space

## The gap it fills

A's §4 defines h ∼_T h′ by Ψ(h) = Ψ(h′) and calls Z_T = H/∼_T "a
developmental predictive state space". The proposition A proves needs
only that Z_T is sufficient for the predictions in T. For Z_T to be a
state of the learner–world process, the class of h·x must be fixed by the
class of h for every continuation x. That is, ∼_T must be a right
congruence.

## The construction

A hidden variable s takes four values. The action "look" returns 1 with
probability 0.5 in s ∈ {0, 1}, with probability 1 in s = 2, and with
probability 0 in s = 3. The action "flip" sends 0 → 2 and 1 → 3. Histories
h (ending in s = 0) and h′ (ending in s = 1) agree on T = {look}. After
the common continuation "flip" they disagree on "look", 1 against 0. So
∼_T is not preserved and Z_T is not a state. Adding flip·look to T
separates them. In general the family of all tests is closed under
prefixing, so its quotient is a state. This is why [TERM-062](../terms.d/TERM-062.md)'s causal states
and the PSRs of Littman, Sutton and Singh are states ([THEORY-756](../theory.d/THEORY-756.md)).

## What follows

- A learner measured on a declared, finite family of developmental tests
  can meet A's bounds with a representation it cannot update by its own
  further acquisitions. The weak version of A's principle concerns
  prediction, not the dynamics of the learner's state.
- A test family that is to measure a developmental model, and not only a
  snapshot, must contain the continuations of its own tests, up to a
  declared horizon.
