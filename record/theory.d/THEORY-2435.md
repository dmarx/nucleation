---
number: 2435
status: Active
formerly:
- THEORY-tmpbmzfu
title: 'A finite-POMDP environment has a linear predictive state of at most as many tests as states'
short_label: "Linear predictive states"
statement: >-
  Littman, Sutton and Singh define a predictive state representation as a
  vector of predictions for a set of action–observation tests from which
  every test's prediction is a function, and show that any environment
  with a finite POMDP model has a linear one whose number of tests is at
  most the POMDP's number of states, updatable recursively from each new
  action and observation
version: 1
warrant: demonstrated
defeated_if: >-
  A finite POMDP for which the paper's search returns tests whose linear
  projections fail to reproduce some test's probability, or more tests
  than states.
tags:
- probabilistic-modeling
- learning-theory
date: '2026-12-03'
source:
- LIT-3471
corroborates:
- CLAIM-152
bears_on:
- QUESTION-517
summary: >-
  Littman, Sutton & Singh (2001), [LIT-3471](../literature.d/LIT-3471.md), read in [NOTE-2440](../notes.d/NOTE-2440.md).
  Active: a constructive proof read in full, Lemma 1 and the projection
  step followed. It supplies the action-conditional, finite-dimensional
  side of the predictive-state construction; minimality is the
  causal-state results' ([THEORY-756](THEORY-756.md), [THEORY-2433](THEORY-2433.md)).
---
<!-- pattern-ok-file: retired-citations THEORY-2433 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# THEORY-2435: A finite-POMDP environment has a linear predictive state of at most as many tests as states

## Source

Littman, Sutton and Singh (2001), [LIT-3471](../literature.d/LIT-3471.md), §§1–3, Theorem 1 and its
proof (pp. 1557–1559); read in [NOTE-2440](../notes.d/NOTE-2440.md).

## What was actually shown

A definition, PSR as sufficient statistic for all tests, and a
construction: from a known n-state POMDP, at most n tests whose
predictions determine every test's linearly, with a recursive update.

## What it does not show

- That any PSR is minimal, or that the partition of histories by equal
  predictions is the coarsest sufficient one: neither is stated.
- How to learn a PSR from data, which the authors leave open.
- Anything causal: tests condition on actions taken; the paper does not
  ask what follows when the actions are chosen by the system observed.
