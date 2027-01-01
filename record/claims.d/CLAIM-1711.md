---
number: 1711
status: Proposed
formerly:
- CLAIM-tmp3bqph
title: 'A bound on adaptive exposure fixes the finest improvement a benchmark can certify'
short_label: "Reuse limits benchmarks"
statement: >-
  If an adaptively selected statistic, bounded in [0, 1], has at most k
  bits of max-information about an i.i.d. evaluation sample of n points,
  the one-sided error certifiable at confidence 1 − β is √((k ln 2 +
  ln(1/β))/(2n)), so a target resolution τ allows at most (2nτ² −
  ln(1/β))/ln 2 bits of exposure
role: thesis
warrant: demonstrated
defeated_if: >-
  the derivation fails: the max-information bound does not cover the
  event, or Hoeffding's inequality does not apply to the sample as
  stipulated
version: 1
tags:
- mathematical-statistics
- information-theory
date: '2026-12-04'
line:
- gamed-evaluators
- formal-apparatus
grounds:
- THEORY-318
summary: >-
  A's, from the turn on benchmark depreciation of the four turns of A the
  owner pasted on 2026-12-04 with the request to file works for the
  factorization's components. The arithmetic of its illustration was
  checked by the assistant. The wording is A's; adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations THEORY-2470 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1711: A bound on adaptive exposure fixes the finest improvement a benchmark can certify

## The claim

Combining the two results [THEORY-318](../theory.d/THEORY-318.md) holds with Hoeffding's inequality:
if the selected statistic's max-information about an n-point evaluation
sample is at most k bits, and the statistic is bounded in [0, 1] on an
i.i.d. sample, then for the observed mean μ̂ and population mean μ

    Pr[μ̂ − μ > τ] ≤ min{1, exp(k ln 2 − 2nτ²)}.

Setting the right side to β, the smallest one-sided error certified at
confidence 1 − β is

    τ_cert = √((k ln 2 + ln(1/β)) / (2n)),

and a target resolution τ allows at most

    k_max = (2nτ² − ln(1/β)) / ln 2

bits of exposure; R(t) = k_max − k(t) is the remaining budget. A's
illustration, checked by the assistant: n = 10,000, β = 0.05, k = 5 bits
gives τ_cert = 0.0180, 1.80 percentage points, and a target of 2.0 points
allows k_max = 7.22 bits, leaving 2.22. A negative budget means the bound
no longer certifies the resolution, not that the benchmark has become
invalid. The bound is a sufficient condition and a law of certifiable
resolution, not of realized utility; a constant leak per interaction is
A's simplifying hypothesis.

## Where it meets the record

[THEORY-318](../theory.d/THEORY-318.md) holds the max-information bound and the differential-privacy
bound on max-information, re-derived on 2026-10-19. [THEORY-2462](../theory.d/THEORY-2462.md) and
[THEORY-2470](../theory.d/THEORY-2470.md) are the mechanisms that keep k small.

The wording is A's; adopting it is the owner's call.

## Note of 2026-12-08: Dwork et al. (2015), the STOC and NeurIPS companion papers, read

Background, no edge. The max-information bound this claim uses is the
NeurIPS paper's Theorem 13 with β = 0 ([NOTE-2519](../notes.d/NOTE-2519.md)), as stated here. The
paper also gives the approximate form, which adds β to the bad-event
probability, and Theorem 20, which on i.i.d. data bounds the
β-approximate max-information of an ε-private mechanism by about
ε²n/2 + ε√(n ln(2/β)/2) nats, far below the εn·log₂e of the pure bound
this claim's budget would otherwise use.

## Note of 2026-12-08: Roelofs et al. (2019), read

A parallel. Read in [NOTE-2482](../notes.d/NOTE-2482.md), the Kaggle meta-analysis finds the
competitions with large public–private gaps are those with effectively
small test sets (private splits of 100 to 209 examples, a public split of
90), and suggests "at least 10,000 examples is a reasonable minimum test
set size to protect against adaptive overfitting" (p. 7). That is the
empirical face of the claim's bound, in which the certifiable resolution
scales with √(k/n); the paper estimates no max-information, so it is not
evidence for the bound's form.
