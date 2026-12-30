---
number: 232
status: Proposed
formerly:
- TERM-tmpfw7re
title: 'developmental response surface'
short_label: "Learner response surface"
statement: >-
  For a learner M_t at checkpoint t, the change in readiness each
  candidate formative intervention a brings on each question q under
  resource budget b, D_t(a, q, b) = R_t(q | a, b) − R_t(q | ∅, b),
  measured on separate copies of the learner, whose off-diagonal entries,
  where an intervention aimed at one capability changes readiness on
  others, are evidence of developmental preconditioning rather than direct
  learning
version: 1
tags:
- learning-theory
- representation-learning
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
summary: >-
  A's, from §2 of the turn on measuring developmental intelligence during
  pretraining of the exchange on developmental prediction the owner pasted
  on 2026-12-04, with the matrix the turn draws as an illustration. A
  notes that the surface is something the researchers have learned about
  the model, not evidence that the model has a model of it ([CLAIM-1743](../claims.d/CLAIM-1743.md)). The wording is A's; adopting it is the owner's call.
---

# TERM-232: developmental response surface

## Notes

- Repeated across checkpoints, it shows how the learner's susceptibility
  to formative experience develops. When its cross-capability effects
  become substantial, systematic and transferable would date the emergence
  of reusable abstractions.
- The assistant's notes:
  - It is the measured counterpart of the developmental interaction
    matrix filed in the pull request filing the earlier turns on developmental active learning, indexed by question rather than by a second
    acquisition. Measured one intervention at a time, it misses joint
    enabling, as that matrix does: a pair of interventions can open what
    neither opens alone.
  - Measured on questions the experimenter supplies, it gives readiness
    gain on a fixed set, not coverage under the distribution the
    intervention brings about. A grants this in §4 and supplies the second
    in [LEAD-360](../leads.d/LEAD-360.md).

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A8 §11

A8 §11 restates the surface correctly, D_t(a, q, b) = R_t(q | a, b) −
R_t(q | ∅, b), noting that "The record uses R_t for readiness, rather
than risk", and widens the interventions it takes: "The framework can
accommodate changes in resolution, segmentation, vocabulary, memory
grammar and preconditioning." It separates two uses. "Ordinary adaptive
resolution aims to improve the current representation relative to a
declared objective. Developmental adaptation would additionally evaluate
how an intervention changes the system's susceptibility to subsequent
learning." It also says what the surface would show: "An intervention
can have little immediate utility but substantial off-target
developmental effects." A's plot is labelled "Hypothetical values, not
experimental results." The lead filed in this batch on pricing
representational amendments ([LEAD-406](../leads.d/LEAD-406.md)) would measure on this
surface. The term is unchanged. The wording is A's (ChatGPT, at A8 of the exchange "Universal Memory Schema Argument"), reported by the assistant (Claude, in this session); adopting it is the owner's call. No status change.
