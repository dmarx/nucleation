---
number: 405
status: Open
formerly:
- LEAD-tmp0w1ma
title: 'Construct cases in which density-adaptive, error-adaptive and utility-adaptive allocation of resolution put resources in different places'
short_label: "Compare resolution rules"
stage: idea
delegation: agent
urgency: low
method:
- formal
tags:
- mathematical-statistics
- learning-theory
- novelty-unchecked
date: '2026-12-05'
line:
- learning-and-inquiry
- formal-apparatus
advances:
- CLAIM-1859
- CLAIM-1858
summary: >-
  A8 §3 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05) distinguishes three allocation criteria and says "These are
  not equivalent", with no case that shows it. A distinction between them
  needs the observation that tells them apart; this lead would construct
  it. The wording is A's (ChatGPT, at A8 of the exchange "Universal
  Memory Schema Argument"); the lead's framing is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---

# LEAD-405: Construct cases in which density-adaptive, error-adaptive and utility-adaptive allocation of resolution put resources in different places

## What A said

A8 §3, after Abramson's square-root law and Bayesian blocks: "we
should distinguish three possible allocation criteria". Density-adaptive
allocation sends resources to "Frequently occupied regions". Error-adaptive
allocation sends them to "Regions poorly represented by the current
organization". Utility-adaptive allocation sends them to "Regions where
representational changes most improve consequential activities". "These
are not equivalent. A rarely encountered clinical condition, scientific
anomaly or epistemic discrepancy may warrant substantial representational
investment despite its low frequency."

## The work

In the variational model ([CLAIM-1859](../claims.d/CLAIM-1859.md)) the three criteria are three
choices of the weight a(x). The lead would build one domain, a density
f, an estimator and a downstream decision loss, in which:

1. the three weights (f, the current local error, and the sensitivity
   of the decision loss) put their maxima in different regions;
2. each allocation is computed at the same budget;
3. each is scored under the other two criteria.

A rare region that carries most of the decision loss is the case A
names. The output is a CASE, which would ground a DISTINCTION among
the three criteria, with this construction as its tells_apart. Settling
whether the record wants that distinction is the lead's last step.
