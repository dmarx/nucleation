---
number: 503
status: Open
formerly:
- LEAD-tmp11ol4
title: 'Specify and test a conflictualization diagnostic on panel data of members'' evaluations'
short_label: "Test conflictualization"
version: 1
stage: idea
method:
- formal
- operationalization
tags:
- mathematical-statistics
- social-science
- complex-systems
date: '2026-12-14'
line:
- distributed-agency
- formal-apparatus
advances:
- CLAIM-2015
- CLAIM-2017
summary: >-
  A12 §5 of the exchange "Wars of the Roses" (ChatGPT, 2026-12-14)
  proposes reading conflictualization as dimensional collapse of a
  population's evaluations, with the participation ratio D_eff and a
  share C_F of variance along "a unit direction associated with the
  antagonistic distinction", and says "A dominant statistical direction
  could result from common external influences rather than a
  self-maintaining organization." Fixing the direction in advance, the
  null, the panel design and the common-cause control are the
  assistant's (Claude, in this session). The diagnostic is A's (ChatGPT,
  at A12 of the exchange "Wars of the Roses").
---

<!-- pattern-ok-file: retired-citations CLAIM-847 — Proposed; the record's statement of the participation ratio, cited for the formula -->

# LEAD-503: Specify and test a conflictualization diagnostic on panel data of members' evaluations

## Why

A12 §5, "which goes beyond the paper itself": "Before the feud,
participants occupy a high-dimensional social world. They have numerous
partially independent concerns. After conflictualization, a growing
proportion of those concerns become organized along a common antagonistic
axis." For a covariance Σ of a population's evaluations of p issues, A
proposes D_eff = (tr Σ)² / tr(Σ²), which is the participation ratio the
record holds for representations ([TERM-136](../terms.d/TERM-136.md), [CLAIM-847](../claims.d/CLAIM-847.md)), and

C_F = v_Fᵀ Σ v_F / tr Σ,

"where v_F is a unit direction associated with the antagonistic
distinction. An increase in C_F would indicate that more of the measured
variance in evaluations lies along the conflict-associated axis." A adds:
"This is only a proposed diagnostic."

## The gaps (the assistant's)

- **Where v_F comes from.** If v_F is taken as the leading eigenvector of
  Σ, C_F is λ₁ / tr Σ, the top eigenvalue's share, which any common
  factor raises; it then says nothing about the conflict. v_F has to be
  fixed from the conflict's line and from data not used to estimate Σ:
  the direction of the difference between the two sides' mean
  evaluations, estimated on an earlier wave or a held-out half.
- **The null.** For v uniform on the unit sphere in p dimensions,
  E[vᵀΣv] = tr Σ / p, so a direction unrelated to the structure has
  expected C_F = 1/p. The baseline for a fixed v_F is a permutation of
  side labels, re-estimating v_F each time.
- **Design.** A single cross-section cannot show a change. It needs a
  panel: the same members' evaluations over waves before and after
  conflict events, so that C_F's rise can be dated against them.
- **Common cause.** An outside shock that moves both sides' evaluations
  (a price collapse, an epidemic) can raise a dominant axis too. The
  conflict reading predicts that the axis's rise follows conflict events
  (killings, broken truces) at a lag and loads on the side line; the
  common-cause reading predicts that it follows the outside shock and
  loads alike on members of both sides. The lagged comparison is the
  control.
- **The individual-level form.** [CLAIM-2015](../claims.d/CLAIM-2015.md)'s test (does an
  evaluation such as friendship predict trust differently across the
  line than within it) is the same change seen in one member's judgements.
  Both should be run on one panel.

## The plan

1. Write the estimator for v_F and C_F with sampling error, and the
   permutation null, and check them on simulated panels: one with a
   conflict factor whose loading grows after events, one with an outside
   common factor of the same size.
2. Find a panel with evaluations across several domains and a dated
   inter-group conflict (a survey of communities through a period of
   communal violence is the likely kind).
3. Report C_F and D_eff by wave against the conflict's event history and
   against the outside shocks in the same period.

## Done when

The simulated check shows the lagged comparison separates the two
generating models at stated sample sizes, and one real panel has been
run or found unavailable, with the result filed as a CASE.
