---
status: Rejected
title: 'Akhtar and colleagues'' association of benchmark saturation with age, as evidence, decides whether adaptive depreciation tracks exposure or calendar age'
statement: >-
  Akhtar and colleagues find language-model benchmark saturation rising
  with age, and adoption proxies adding nothing once age is controlled;
  read as evidence, this would tell against CLAIM-1749's thesis that
  adaptive exposure predicts depreciation better than calendar age. It
  does not: their outcome is score compression among top models, which
  measures lost resolution whatever its cause, not loss to adaptive
  overfitting; their age effect is cross-sectional and not significant
  alone; and their exposure proxies are citations and report appearances,
  not evaluations or disclosures
form: evidence
grounds:
- THEORY-tmpy9u7j
- CASE-tmp5in95
concludes:
- CLAIM-1749
tags:
- philosophy-of-science
- mathematical-statistics
date: '2026-12-08'
line:
- gamed-evaluators
summary: >-
  A support judgement made in [LEAD-361](../leads.d/LEAD-361.md)'s reading of Akhtar et al. on
  2026-12-08 ([NOTE-tmpk9lo8](../notes.d/NOTE-tmpk9lo8.md)). [CLAIM-1749](../claims.d/CLAIM-1749.md) names the work as a rival to
  compare; read, it bears on neither side of the claim. Rejected as an
  inference, which leaves [CLAIM-1749](../claims.d/CLAIM-1749.md) where it stood: Proposed, with
  [LEAD-361](../leads.d/LEAD-361.md) as its test, and [THEORY-2420](../theory.d/THEORY-2420.md) and [THEORY-tmpqeje5](../theory.d/THEORY-tmpqeje5.md) as the
  constraints it keeps. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1801 — Proposed; the claim whose third process the work measures -->
<!-- inactive-ok-file: THEORY-tmpy9u7j CLAIM-1749 THEORY-2420 THEORY-tmpqeje5 — Proposed; the reading argued from, the claim argued to, and the claim's constraints -->

# ARG-tmp3l87d: Akhtar and colleagues' association of benchmark saturation with age, as evidence, decides whether adaptive depreciation tracks exposure or calendar age

## The inference

Premise: [THEORY-tmpy9u7j](../theory.d/THEORY-tmpy9u7j.md), read in [NOTE-tmpk9lo8](../notes.d/NOTE-tmpk9lo8.md): across 60 text benchmarks,
a saturation index from one leaderboard snapshot rises with age
(directionally; significant only in a joint model), and citation counts,
citation growth and appearances in technical reports do not predict it once
age is controlled.

Proposed conclusion: that calendar age, not adaptive exposure, drives
depreciation, against [CLAIM-1749](../claims.d/CLAIM-1749.md).

## Critical questions

- **Does the measure measure what it is said to?** No, for this
  conclusion. [CLAIM-1749](../claims.d/CLAIM-1749.md)'s depreciation is the loss of a benchmark's
  ability to certify generalizable improvement under adaptive use. The
  index measures how tightly the top five scores cluster relative to a
  noise term; compression arises equally from adaptive overfitting,
  contamination, a capability ceiling or a small test set, and its
  dependence on test size is partly built in ([CASE-tmp5in95](../cases.d/CASE-tmp5in95.md)). No fresh or
  hidden evaluation of the same models enters, so adaptive depreciation is
  not observed.
- **Would the evidence be expected if the claim were true?** Yes. If
  exposure drives depreciation, exposure accumulates with age, and the
  index rises with age whichever clock is causal; the study has no measure
  of exposure in the claim's sense (evaluations, disclosures, searches),
  only adoption proxies.
- **Does it tell the claim from its rival?** No. That adoption proxies
  add nothing beyond age is a comparison of two proxies for exposure, not
  of exposure with age; and the age effect alone is "modest and not
  statistically significant at conventional thresholds".

The inference fails at the first question, so it is Rejected. The work
remains useful to [LEAD-361](../leads.d/LEAD-361.md) as an operationalization of resolution
exhaustion, the third of [CLAIM-1801](../claims.d/CLAIM-1801.md)'s processes, not of depreciation.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.
