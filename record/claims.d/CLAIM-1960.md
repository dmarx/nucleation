---
number: 1960
status: Active
formerly:
- CLAIM-tmpxt0p1
title: 'A local learning coefficient''s finite-sample underestimate does not tell sloppy
  directions from an unsettled sampler'
short_label: "Low LLC, two causes"
statement: >-
  When a local learning-coefficient estimate at finite sample size falls
  below the true value, two causes predict the same sign: directions too
  sloppy to resolve at that sample size counted as flat, and a sampler
  that has not settled; a calibration that reports underestimation without
  separating them cannot decide between the two readings
version: 1
history:
- version: 1
  date: '2026-12-07'
  note: >-
    Filed Active under ADR-179 and ADR-178 as revised on
    2026-12-07, at the owner's word: a manuscript cited ARG-134, Rejected,
    for its finding, so the finding is held here, in force, and the work's
    citation passes to this entry. The finding is ARG-134's verdict,
    restated as a claim of its own (ADR-136).
role: thesis
warrant: interpretive
defeated_if: >-
  A calibration or derivation showing that sampler non-convergence biases
  a local learning-coefficient estimate upward, or not at all, so that a
  finite-sample underestimate is evidence for the sloppy-direction reading
  alone.
tags:
- learning-theory
- information-geometry
date: '2026-12-07'
line:
- formal-apparatus
- learned-structure
works:
- from-obstruction-to-reorganization
grounds:
- THEORY-2157
undercuts:
- ARG-134
complements:
- CLAIM-812
---

<!-- pattern-ok-file: retired-citations ARG-134 — Rejected, Proposed or otherwise not in force; the route this claim states the finding of, and the entries around it -->

# CLAIM-1960: A local learning coefficient's finite-sample underestimate does not tell sloppy directions from an unsettled sampler

## The claim

When a local learning-coefficient estimate at finite sample size falls below the true value, two causes predict the same sign: directions too sloppy to resolve at that sample size counted as flat, and a sampler that has not settled; a calibration that reports underestimation without separating them cannot decide between the two readings.

## Acknowledgement: [ARG-134](../arguments.d/ARG-134.md)

This claim states the finding of [ARG-134](../arguments.d/ARG-134.md), Rejected, which the record
filed as the reason a route to its conclusion failed. [ARG-134](../arguments.d/ARG-134.md) offered Lau and colleagues' calibration of the local learning coefficient ([THEORY-2157](../theory.d/THEORY-2157.md), read as [NOTE-2239](../notes.d/NOTE-2239.md)) as evidence for [CLAIM-812](CLAIM-812.md)'s reading, that at a finite sample size a direction too sloppy to resolve counts as flat. The verdict, the assistant's, rejected it: the paper neither states nor tests that reading; its calibration underestimates mostly, which would fit it, but the authors attribute underestimation to an unsettled sampler, and its deep linear networks are not sloppy in a known way. This claim holds what that verdict found. [CLAIM-812](CLAIM-812.md)'s standing is its own, Proposed; the estimator's form supports its reading by derivation, not by the paper's data.

The manuscript cited [ARG-134](../arguments.d/ARG-134.md) for that finding: from-obstruction-to-reorganization, in 01-theory §3 ("Lau and colleagues' calibration is not evidence for it"). Under
[ADR-178](../decisions.d/ADR-178.md) as revised on 2026-12-07, at the owner's word, a manuscript's
citation of a Rejected entry for its finding passes to an in-force entry
that holds it, whose body acknowledges the retired entry. This is that
entry, and the manuscript now cites it. [ARG-134](../arguments.d/ARG-134.md) keeps its `works` as
provenance. The wording is the assistant's (Claude, in this session),
restating a verdict the record already held.

## What it does not say

It does not say that [ARG-134](../arguments.d/ARG-134.md)'s conclusion is false: that conclusion's
standing lives where the acknowledgement above says. It says only what the
rejection found.
