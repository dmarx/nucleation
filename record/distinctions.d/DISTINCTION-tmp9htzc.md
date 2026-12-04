---
status: Proposed
title: 'An acquisition can answer a question under the learner''s organization or transform the organization through which questions become answerable'
between:
- TERM-tmp1c6sd
- TERM-tmpylrr9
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
  observable side is the assistant's: §1 gives none. It rests on CLAIM-
  tmpl4xlj, that for a fixed Bayesian learner the posterior is the whole
  developmental state. The wording is A's; adopting it is the owner's
  call. The tells_apart and criterion wording is the assistant's (Claude,
  in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-756 TERM-tmp1c6sd TERM-tmpylrr9 THEORY-1359 THEORY-tmp7abpp THEORY-tmpbstvu THEORY-tmpd7n35 THEORY-tmpigkf5 THEORY-tmpnepsm — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CLAIM-tmpl4xlj — Proposed, Unfetched or new; entries this one is set against or built from -->

# DISTINCTION-tmp9htzc: An acquisition can answer a question under the learner's organization or transform the organization through which questions become answerable

## Each side, as the record holds it

- Epistemic: [TERM-tmp1c6sd](../terms.d/TERM-tmp1c6sd.md). The record's readings of active learning work here.
  Expected information gain, EPIG ([THEORY-tmpbstvu](../theory.d/THEORY-tmpbstvu.md)) and the learned rules
  of [THEORY-tmp7abpp](../theory.d/THEORY-tmp7abpp.md) and [THEORY-tmpd7n35](../theory.d/THEORY-tmpd7n35.md) value acquisitions by what they
  tell a learner whose model is fixed.
- Formative: [TERM-tmpylrr9](../terms.d/TERM-tmpylrr9.md). [CLAIM-756](../claims.d/CLAIM-756.md) and [CLAIM-1575](../claims.d/CLAIM-1575.md) value acquisitions by what
  they do to later acquisition and to the questions reached.

## Where they come apart

For a learner that is Bayesian on a fixed hypothesis space, nothing is
formative beyond belief change ([CLAIM-tmpl4xlj](../claims.d/CLAIM-tmpl4xlj.md)). Deep Adaptive Design's optimal
policy depends on the history only through the posterior
([THEORY-tmpigkf5](../theory.d/THEORY-tmpigkf5.md)). In linear-Gaussian models even the change in later
susceptibility is fixed by the design alone ([THEORY-tmpnepsm](../theory.d/THEORY-tmpnepsm.md)). The sides
come apart for learners whose representation, hypothesis space or update
rule changes, such as a network whose features change or a learner that
acquires a notation. Jiang and Lucas's learners ([THEORY-1359](../theory.d/THEORY-1359.md)), whose
overhypothesis space is itself fixed, stay on the epistemic side however
much they transfer.
