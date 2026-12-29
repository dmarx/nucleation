---
number: 16
status: Proposed
formerly:
- DISTINCTION-tmp9htzc
title: 'An acquisition can answer a question under the learner''s organization or transform the organization through which questions become answerable'
short_label: "Epistemic vs formative"
between:
- TERM-221
- TERM-247
statement: >-
  Epistemic and formative acquisitions are distinct: the first answers a
  question, or reduces uncertainty about one, under the learner's current
  organization; the second changes that organization, its capabilities,
  susceptibility, formulable questions or direction of inquiry, and with
  it which later questions arise and how they can be answered
criterion: >-
  Whether the acquisition's effect on the learner's later learning is
  fully accounted for by the change in what it believes under a fixed
  hypothesis space, representation and update rule (epistemic), or also
  changes one of those (formative).
tells_apart: >-
  Give the learner a fixed probe sequence of later evidence after the
  acquisition, and compare its responses with those of a model that
  updates beliefs only, on the learner's prior organization. An epistemic
  acquisition leaves the residual at zero. A formative one leaves a
  residual, or opens probes the prior organization could not formulate.
  For an ideal Bayesian on a fixed hypothesis space the residual is zero
  by construction.
defeated_if: >-
  A showing that for every learner the record considers, every change in
  later learning is accounted for by belief change under a fixed
  organization, so that no acquisition is formative.
version: 1
tags:
- learning-theory
- epistemology
date: '2026-12-04'
line:
- learning-and-inquiry
summary: >-
  A's distinction, from §1 of the second turn of the exchange on
  developmental active learning the owner pasted on 2026-12-04. A states
  it by consequences and grants that the categories overlap. The
  observable side is the assistant's: §1 gives none. It rests on [CLAIM-1775](../claims.d/CLAIM-1775.md), that for a fixed Bayesian learner the posterior is the whole
  developmental state. The wording is A's; adopting it is the owner's
  call. The tells_apart and criterion wording is the assistant's (Claude,
  in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations TERM-221, TERM-247, THEORY-1359, THEORY-2428, THEORY-2436, THEORY-2439, THEORY-2447, THEORY-2452 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-1775 — Proposed, Unfetched or new; entries this one is set against or built from -->

# DISTINCTION-016: An acquisition can answer a question under the learner's organization or transform the organization through which questions become answerable

## Each side, as the record holds it

- Epistemic: [TERM-221](../terms.d/TERM-221.md). The record's readings of active learning work here.
  Expected information gain, EPIG ([THEORY-2436](../theory.d/THEORY-2436.md)) and the learned rules
  of [THEORY-2428](../theory.d/THEORY-2428.md) and [THEORY-2439](../theory.d/THEORY-2439.md) value acquisitions by what they
  tell a learner whose model is fixed.
- Formative: [TERM-247](../terms.d/TERM-247.md). [CLAIM-756](../claims.d/CLAIM-756.md) and [CLAIM-1575](../claims.d/CLAIM-1575.md) value acquisitions by what
  they do to later acquisition and to the questions reached.

## Where they come apart

For a learner that is Bayesian on a fixed hypothesis space, nothing is
formative beyond belief change ([CLAIM-1775](../claims.d/CLAIM-1775.md)). Deep Adaptive Design's optimal
policy depends on the history only through the posterior
([THEORY-2447](../theory.d/THEORY-2447.md)). In linear-Gaussian models even the change in later
susceptibility is fixed by the design alone ([THEORY-2452](../theory.d/THEORY-2452.md)). The sides
come apart for learners whose representation, hypothesis space or update
rule changes, such as a network whose features change or a learner that
acquires a notation. Jiang and Lucas's learners ([THEORY-1359](../theory.d/THEORY-1359.md)), whose
overhypothesis space is itself fixed, stay on the epistemic side however
much they transfer.
