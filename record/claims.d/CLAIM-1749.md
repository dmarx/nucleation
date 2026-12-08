---
number: 1749
status: Proposed
formerly:
- CLAIM-tmpex1br
title: 'A benchmark''s depreciation tracks the community''s adaptive exposure to it better than its calendar age'
statement: >-
  The loss of a benchmark's evaluative utility to adaptive overfitting is
  better predicted by the community's adaptive exposure to it than by its
  calendar age
role: thesis
warrant: empirical
defeated_if: >-
  across benchmarks, calendar age predicts depreciation at least as well
  as measures of adaptive exposure, or no exposure measure predicts
  divergence between reused and fresh evaluations
version: 1
tags:
- philosophy-of-science
- mathematical-statistics
date: '2026-12-04'
line:
- gamed-evaluators
rests_on:
- CLAIM-1801
grounds:
- THEORY-2420
- THEORY-2449
summary: >-
  A's, from the turn on benchmark depreciation of the four turns of A the
  owner pasted on 2026-12-04 with the request to file works for the
  factorization's components. The wording is A's; adopting it is the
  owner's call.
---
<!-- inactive-ok-file: THEORY-tmpqeje5 ARG-tmp3l87d ARG-tmpm8jzh — Proposed, Rejected or new; entries the readings run of 2026-12-08 cites -->
<!-- inactive-ok-file: THEORY-2420 THEORY-2449 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1749: A benchmark's depreciation tracks the community's adaptive exposure to it better than its calendar age

## The claim

A benchmark does not depreciate, in the sense of adaptive overfitting,
because time passes; it depreciates because the community acquires and
uses information about it. A distinguishes three clocks: calendar time;
adaptive exposure (evaluations, disclosures, searches and how their
results propagate); and organizational development (the acquisition,
retention, transmission and integration of reusable capabilities). A
candidate exposure model is E_b(t) = ∫ a_b(s) ℓ_b(s) ds, research intensity
times an effective information-exposure factor, with the hypothesis that
max-information or another measure of adaptive dependence is a function
of it, k_b(t) ≈ h_b(E_b(t)). If depreciation curves are more predictable
by exposure than by age, and collapse onto one family across communities
after normalization, that is evidence that useful lifetimes are set by the
organization of research. No functional form is privileged yet.

Two findings constrain it. Rebuilt ImageNet and CIFAR-10 test sets showed
accuracy drops but transferred improvements; Kaggle's public leaderboards
showed little overfitting. Counting evaluations alone may overestimate
adaptive dependence, and a theory must explain resilience as well as
decay.

## Where it meets the record

[THEORY-2420](../theory.d/THEORY-2420.md) and [THEORY-2449](../theory.d/THEORY-2449.md) are the two findings. A reports that Akhtar and
colleagues associate saturation with age, and find expert curation
consequential and public test data not; their results are a rival to
compare. [LEAD-361](../leads.d/LEAD-361.md) is the test.

The wording is A's; adopting it is the owner's call.

## Note of 2026-12-08: the five works [LEAD-361](../leads.d/LEAD-361.md) names, read

- **The two findings it keeps ([THEORY-2420](../theory.d/THEORY-2420.md), [THEORY-2449](../theory.d/THEORY-2449.md)).** Both hold as
  constraints. Recht and colleagues ([NOTE-tmpw98xc](../notes.d/NOTE-tmpw98xc.md)): a decade of reuse
  produced no growing adaptivity gap on ImageNet or CIFAR-10. Roelofs and
  colleagues ([NOTE-tmp87qpn](../notes.d/NOTE-tmp87qpn.md)): up to 35,000 adaptive submissions per Kaggle
  competition left public–private gaps of about a point or less, often
  detectable at large n. [THEORY-2449](../theory.d/THEORY-2449.md) overstates the Kaggle result
  ("within sampling noise in most"); [THEORY-tmpqeje5](../theory.d/THEORY-tmpqeje5.md) states it as read,
  and replacing the ground is the owner's call. Both readings fit the
  claim's own caution that counting evaluations overestimates adaptive
  dependence; neither tells exposure from age.
- **The rival (Akhtar and colleagues).** Read in [NOTE-tmpk9lo8](../notes.d/NOTE-tmpk9lo8.md), it is not
  the rival the claim expected. Its outcome is score compression among
  top models, lost resolution whatever its cause; its age effect is "not
  statistically significant at conventional thresholds" on its own; and
  what it compares with age is adoption (citations, report appearances),
  not exposure in the claim's sense. It neither supports nor tells
  against the claim ([ARG-tmp3l87d](../arguments.d/ARG-tmp3l87d.md), Rejected).
- **What a test needs.** Roelofs and colleagues' data source, MetaKaggle,
  has per competition both an exposure count (submissions, by team and
  time) and a depreciation measure (private minus public scores), so a
  first test of exposure against age is feasible on it; the fresh-set
  evaluations of the ImageNet line anchor depreciation only in its
  growth, not its level ([ARG-tmpm8jzh](../arguments.d/ARG-tmpm8jzh.md)).
