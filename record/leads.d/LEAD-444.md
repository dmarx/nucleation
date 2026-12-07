---
number: 444
status: Open
formerly:
- LEAD-tmplnh63
title: 'Compute the lazy-regime Gauss–Newton spectrum of wide ReLU networks on the sphere and test whether thresholds are stable only at gaps between harmonic blocks'
version: 1
stage: specified
delegation: agent
method:
- empirical
- formal
- reading
tags:
- information-geometry
- learning-theory
- mathematics
date: '2026-12-07'
line:
- formal-apparatus
advances:
- THEORY-084
summary: >-
  [THEORY-084](../theory.d/THEORY-084.md)'s promote_when, moved into a lead at the owner's word of
  2026-12-07 ("promote them and move the untested defeaters into LEADs"):
  the numerical check of the Gauss–Newton spectrum of wide fully connected
  ReLU networks under squared loss on uniform data on the sphere, looking
  for plateaus of N(d, k) near-equal eigenvalues and testing whether
  thresholds inside a plateau keep sample-dependent subspaces and
  thresholds at gaps keep stable ones; and a held source for the
  Davis–Kahan-type step.
---
<!-- inactive-ok-file: ADR-187 — Proposed; the promotion rule and the account this lead advances -->

# LEAD-444: Compute the lazy-regime Gauss–Newton spectrum of wide ReLU networks on the sphere and test whether thresholds are stable only at gaps between harmonic blocks

## What it would do

The check [THEORY-084](../theory.d/THEORY-084.md)'s promote_when names, in its own terms:

1. **The spectrum.** Compute the Gauss–Newton spectrum of wide fully
   connected ReLU networks, with two layers and with at least three, under
   squared loss on uniform data on S^(d−1), at initialisation and after
   training in the lazy regime. By [CLAIM-377](../claims.d/CLAIM-377.md) its non-zero part is the
   empirical NTK Gram spectrum, so the n × n Gram matrix JJᵀ suffices.
   Look for plateaus of N(d, k) near-equal eigenvalues at heights
   proportional to µ_k, ordered by height.
2. **The thresholds.** Resample the data and measure the principal angles
   between the subspaces kept by thresholds placed at several positions,
   inside plateaus and at the gaps between them.
3. **The reading.** Find and read a held statement of a Davis–Kahan-type
   bound, to replace the filer's appeal to it in Step 3.

Rough cost: a script in scratch/ with small d (3 to 5) and n in the low
thousands, run on a CPU in hours; the reading is one textbook or paper.

## What would count

From [THEORY-084](../theory.d/THEORY-084.md)'s promote_when:

- **For the account:** thresholds inside a plateau keep subspaces that
  change from sample to sample, while thresholds at gaps keep stable
  ones, with stability tracking the gap as Cao et al.'s eigengap condition
  ([LIT-624](../literature.d/LIT-624.md)) suggests.
- **Against it:** no plateaus appear at widths where the lazy
  approximation otherwise holds; or thresholds inside a plateau keep
  stable subspaces, which would mean the splitting within a block is
  systematic rather than sampling noise.

Spectra of classifiers trained with cross-entropy ([LIT-613](../literature.d/LIT-613.md)) cannot settle
it, since that is a different matrix in a different regime.

## Where it came from

The promotion review of 2026-12-07 (curation entry of 2026-12-07, section
10) found this test carried by no LEAD; the owner ruled untested tests go
to LEADs. The account was held back on it; under that ruling it can be
promoted on its manuscript use ([ADR-187](../decisions.d/ADR-187.md)), and the test is kept here,
as [ADR-109](../decisions.d/ADR-109.md) files a proposed test: a lead that advances the entry it bears
on.
