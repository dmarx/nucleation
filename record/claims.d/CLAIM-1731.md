---
number: 1731
status: Proposed
formerly:
- CLAIM-tmp7pqyq
title: 'A thinking span''s continuation advantage toward the final reward differs from its developmental utility under the inquiry it brings about, and outcome-based training rewards only the first'
short_label: "Thinking has two payoffs"
statement: >-
  For a span s costing k(s), the continuation advantage A(s | c, B) =
  V^π(c ⊕ s, B − k(s)) − V^π(c, B) measures its contribution to the
  eventual reward, while if s produces a contextual capability p_s its
  developmental utility is U(p_s | K) = E_(q∼μ_(K∪{p_s}))[Δr_(p_s)(q)],
  the readiness it adds under the questions it brings about; the two
  differ, a span can encode a calculation or build a capability that
  improves many later computations, and training on outcomes rewards the
  first without distinguishing how it arises
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that, for the reasoning tasks at issue, spans of high
  continuation advantage are exactly those of high developmental utility,
  so that outcome-based training rewards developmental utility as well.
version: 1
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
rests_on:
- CLAIM-1575
summary: >-
  A's, from §§3–4 of the turn on thinking tokens and §6 of the turn on
  preconditioning and thinking. The wording is A's; adopting it is the
  owner's call.
---

# CLAIM-1731: A thinking span's continuation advantage toward the final reward differs from its developmental utility under the inquiry it brings about, and outcome-based training rewards only the first

## A's quantities

The continuation value under a fixed policy and budget is
V^π(c, B) = E_π[R(Y) | c, B]. A span s costing k(s) has net continuation
advantage A(s | c, B) = V^π(c ⊕ s, B − k(s)) − V^π(c, B). If s produces a
contextual capability p_s, [CLAIM-1575](CLAIM-1575.md) gives its developmental utility
U(p_s | K) = E_(q∼μ_(K∪{p_s}))[Δr_(p_s)(q)].

A's example is a model that notices a conserved quantity. It may supply a
result, introduce an invariant, suggest a technique, expose an
inconsistency or open subproblems. Its value can lie in questions that
become accessible only once it is generated.

## The cost-based variant

A's fourth turn gives a cost-based variant for a representational
acquisition p: V(p) = E_(q∼μ_p)[C(q | ∅) − C(q | p)] − K(p). A grants it is
not [CLAIM-1575](CLAIM-1575.md)'s utility, and that it needs a counterfactual cost for
questions that may not be formulable without p. The developmental
acquisition function filed in the pull request filing the turns on developmental active learning is the readiness form, with
readiness zero for such questions.

## The assistant's note

Within one problem the two coincide whenever the inquiry ends at that
problem's answer, since then μ is the one question asked. They separate
across a sequence of problems. The lead in the pull request filing the turns on pretraining and self-play on capability before
need, and A's training environment of related problems, undisclosed until
reached (in the curation), are where they can be measured.
