---
number: 1745
status: Proposed
formerly:
- CLAIM-tmpc83qr
title: 'Predicting developmental tests to within ε needs at least as many distinguishable representational states as a 2ε-separated packing of the histories'
short_label: "Foresight needs capacity"
statement: >-
  If a learner's predictions of a family of developmental tests are
  functions of its representation and within ε of the truth on every test
  and history, then any histories whose predictions differ pairwise by
  more than 2ε on some test must receive pairwise different
  representations; so the representation takes at least N distinct values
  on N such histories, and a representation with finitely many
  distinguishable values needs at least log₂ N of them in bits, a lower
  bound on effective predictive differentiation and not on parameters,
  units or features
role: thesis
warrant: demonstrated
defeated_if: >-
  A learner meeting the hypotheses that gives the same representation to
  two histories whose true predictions differ by more than 2ε, which
  would contradict CLAIM-1732.
version: 1
tags:
- information-theory
- cognition
date: '2026-12-04'
line:
- learning-and-inquiry
- formal-apparatus
rests_on:
- CLAIM-1732
bears_on:
- QUESTION-575
summary: >-
  A's §7 in the second turn of the exchange whose first turn was filed on
  2026-12-03, pasted by the owner on 2026-12-04: "a necessary capacity
  bound", B ≥ log₂ N_pack(2ε). It follows from the 2ε bound by counting.
  A ties it to the record's account of epistemic richness ([CLAIM-1106](CLAIM-1106.md))
  and to rate–distortion, metric entropy and learned geometry. The
  assistant makes the separation strict (more than 2ε) and says what
  "bits" can mean for a continuous representation. The wording is A's,
  with those precisions; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1732, CLAIM-1106 — Proposed; the bound this counts from and the held claim A ties it to -->

# CLAIM-1745: Predicting developmental tests to within ε needs at least as many distinguishable representational states as a 2ε-separated packing of the histories

## A's argument

"Suppose we construct N inquiry histories whose developmental
consequences differ pairwise by more than 2ε. A representation supporting
developmental prediction with uniform error at most ε cannot map any two
of those histories to the same effective predictive state." Hence at
least N states, and B ≥ log₂ N_pack(2ε) for a representation in B bits.
A's caveat: "This does not imply that the number of neurons or features
must increase monotonically. Improved organization can preserve more
distinctions using the same resources." What it gives is "a lower bound
on effective predictive differentiation".

## Precisions (the assistant's)

- **Strict separation.** At exactly 2ε two histories can share a
  representation ([CLAIM-1732](CLAIM-1732.md)'s tight case). The packing must be of
  histories more than 2ε apart: five points spaced 0.25 for ε = 0.1 need
  log₂ 5 ≈ 2.32 bits; six spaced 0.2 need nothing.
- **Bits of what.** A real-valued representation has infinitely many
  values, so the bound is informative only for the values the
  prediction procedure can tell apart: under noise, finite precision or a
  Lipschitz predictor, it bounds effective precision, not width.

## Where the record has it

Information about a target that a representation must keep is the
record's rate–distortion and coarse-graining material ([QUESTION-105](../questions.d/QUESTION-105.md),
[QUESTION-155](../questions.d/QUESTION-155.md)). The epistemic richness A means is [CLAIM-1106](CLAIM-1106.md)'s. What is
new is the count indexed by developmental prediction error.
