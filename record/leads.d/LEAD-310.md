---
number: 310
status: Open
formerly:
- LEAD-tmprek0f
title: 'Intervene on the decoded in-context training set to test mesa-optimization'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): untried, since the record's reading finds no one
    has done this study: NOTE-2426 (and THEORY-2313): "No
    intervention on the decoded training set or preconditioned
    inputs is reported." The 2026-12-04 reasoning-token extension is
    unchecked. No other change.
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- representation-learning
- untried
date: '2026-11-26'
line:
- pragmatic-transport
advances:
- THEORY-2313
- CLAIM-118
summary: >-
  Offered on 2026-11-26 from the von Oswald et al. reading ([NOTE-2426](../notes.d/NOTE-2426.md)): [THEORY-2313](../theory.d/THEORY-2313.md)'s promote_when asks for an intervention, not only probes or loss matching. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-tmpb3bx1 THEORY-tmpx9wm5 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: THEORY-2313 — new or Proposed; the entries this lead would advance and the works it names -->

# LEAD-310: Intervene on the decoded in-context training set to test mesa-optimization

## What it would do

In a small Transformer trained as in [LIT-3313](../literature.d/LIT-3313.md), edit the representations
that probes decode as the bound in-context training set, or as the
preconditioned inputs. Then check whether the model's predictions move as
the identified optimizer would predict from the edited data.

- **For mesa-optimization:** predictions follow the optimizer on the
  edited data.
- **Against it:** the edits leave predictions unchanged, or move them in
  ways no optimizer over the edited set predicts.

The fixed-teacher control (Appendix E.2) gives a baseline for [CLAIM-118](../claims.d/CLAIM-118.md),
in which the information sits in the weights.

## Note of 2026-12-04: the turns on susceptibility, in-context learning and thinking tokens

A proposes extending this lead to reasoning tokens. On tasks invariant
under a transformation that makes them easier, compare five conditions at
equal computation:
- solving directly;
- matched filler ([THEORY-tmpx9wm5](../theory.d/THEORY-tmpx9wm5.md));
- a supplied representation;
- a self-generated representation;
- a representation generated after predicting its effects.

The tests are whether a self-generated representation acts as a
preconditioner ([CLAIM-tmpb3bx1](../claims.d/CLAIM-tmpb3bx1.md)), and whether the model anticipates its
benefit.
