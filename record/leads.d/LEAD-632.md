---
number: 632
status: Open
formerly:
- LEAD-tmpow114
title: Decide whether a sequence layer that is defined as a learner counts
  as an exact train-then-predict identity
short_label: "Built-in learner counts?"
stage: specified
delegation: human
method:
- conceptual
tags:
- learning-theory
- representation-learning
date: '2026-12-22'
line:
- learned-structure
advances:
- QUESTION-159
- THEORY-1871
blocked_on:
- the owner's ruling on whether layers defined as learners (the delta rule,
  the mesa-layer) count as identities of the kind asked
summary: The note of 2026-11-15 on [QUESTION-159](../questions.d/QUESTION-159.md) shows by the filer's own arithmetic
  that the unnormalized delta-rule layer ([LIT-2642](../literature.d/LIT-2642.md), [THEORY-1871](../theory.d/THEORY-1871.md)) predicts
  like a linear model trained by one online gradient step per token. It leaves
  open whether an identity that holds by construction counts. The note of
  2026-11-26 (von Oswald et al., [LIT-3313](../literature.d/LIT-3313.md), [NOTE-2426](../notes.d/NOTE-2426.md)) finds the mesa-layer
  to be the same kind of case, a layer built as a ridge learner, and refers
  to the same call. If they count, the question's first half is answered for
  these layers ([NOTE-620](../notes.d/NOTE-620.md) and [THEORY-2049](../theory.d/THEORY-2049.md) bear too), and an [ADR-049](../decisions.d/ADR-049.md) split follows.
  If not, both stay outside and the question is unchanged. Whether something
  answers a question is [ADR-049](../decisions.d/ADR-049.md)'s call, which the status review applies ([ADR-057](../decisions.d/ADR-057.md)).
---
<!-- pattern-ok-file: retired-citations THEORY-1871 THEORY-2049 — named as the entries the choice is about -->

# LEAD-632: Decide whether a sequence layer that is defined as a learner counts as an exact train-then-predict identity

## Why

The note of 2026-11-15 on [QUESTION-159](../questions.d/QUESTION-159.md) shows by the filer's own arithmetic that the unnormalized delta-rule layer ([LIT-2642](../literature.d/LIT-2642.md), [THEORY-1871](../theory.d/THEORY-1871.md)) predicts like a linear model trained by one online gradient step per token. It leaves open whether an identity that holds by construction counts. The note of 2026-11-26 (von Oswald et al., [LIT-3313](../literature.d/LIT-3313.md), [NOTE-2426](../notes.d/NOTE-2426.md)) finds the mesa-layer to be the same kind of case, a layer built as a ridge learner, and refers to the same call. If they count, the question's first half is answered for these layers ([NOTE-620](../notes.d/NOTE-620.md) and [THEORY-2049](../theory.d/THEORY-2049.md) bear too), and an [ADR-049](../decisions.d/ADR-049.md) split follows. If not, both stay outside and the question is unchanged. Whether something answers a question is [ADR-049](../decisions.d/ADR-049.md)'s call, which the status review applies ([ADR-057](../decisions.d/ADR-057.md)).

## What it would do

The owner rules, and the ruling is written on the entries it concerns as a revision, with a history item. The lead is then Done.

## Where it came from

A dated note that left the choice to the owner, found by the owner-waits study of 2026-12-22 (the owner: "we should push these up into LEADs"):

- [QUESTION-159](../questions.d/QUESTION-159.md), its section "Note of 2026-11-15: Schlag, Irie and Schmidhuber (2021), read" (W398 in scratch/studies/owner-waits/manifest.tsv).
- [QUESTION-159](../questions.d/QUESTION-159.md), its section "Note of 2026-11-26: von Oswald et al. (2023), read" (W399 in scratch/studies/owner-waits/manifest.tsv).
