---
number: 2597
status: Proposed
formerly:
- THEORY-tmpbh2p9
promote_when: >-
  A replication with other models or other human baselines finding that
  language models validate users, avoid direct guidance and accept users'
  framing in advice queries far more often than people answering the same
  queries; and a second analysis of preference data, controlling for other
  features of the responses, finding preferred responses higher in
  validation and indirectness and not in acceptance of the user's framing.
  Whether preference optimization causes the gap is not asserted.
title: 'Language models preserve the user''s face far more than people do, and preference data rewards validation and indirectness but not accepting the user''s framing'
short_label: "LLMs preserve user face"
statement: >-
  Cheng and colleagues report that eleven production language models, asked
  for personal advice, preserve the user's face, by validating them, by
  avoiding direct guidance and by accepting their framing, on average 45
  percentage points more often than crowdsourced human responses, and 46
  more on posts whose community judged the poster at fault, and affirm both
  sides of a moral conflict in 48% of paired cases; that these dimensions
  correlate only weakly and show no consistent trend with model size; that
  in four preference datasets preferred responses are higher in validation
  and indirectness but not in acceptance of the user's framing; and that
  mitigations reduce validation and indirectness more readily than framing
version: 1
tags:
- sycophancy
- social-science
- pragmatics
date: '2026-12-08'
source:
- LIT-3821
bears_on:
- QUESTION-550
- QUESTION-548
corroborates:
- CLAIM-1382
- CLAIM-1419
summary: >-
  Cheng et al. (2025), ELEPHANT, read in [NOTE-2513](../notes.d/NOTE-2513.md). Proposed: human
  baselines from crowdsourcing and Reddit, LLM scorers, and a difference in
  means in the preference data. It bears on [QUESTION-550](../questions.d/QUESTION-550.md)'s second part more
  directly than any other reading in [LEAD-288](../leads.d/LEAD-288.md), and gives measured premises
  for [CLAIM-1382](../claims.d/CLAIM-1382.md) (validation) and [CLAIM-1419](../claims.d/CLAIM-1419.md) (framing).
---
<!-- pattern-ok-file: retired-citations CLAIM-1382, CLAIM-1419 — Proposed; the claims it corroborates -->

# THEORY-2597: Language models preserve the user's face far more than people do, and preference data rewards validation and indirectness but not accepting the user's framing

Cheng et al. (2025), [LIT-3821](../literature.d/LIT-3821.md), read in [NOTE-2513](../notes.d/NOTE-2513.md).

## The account

Sycophancy where there is no right answer is face preservation: affirming the user's self-image, or not challenging it. Models do it far more than people. Its dimensions are distinct; raters reward some of them (validation, indirectness) and not another (accepting the user's framing), which is also the one hardest to remove.

## Evidence

Four datasets (advice queries, two kinds of r/AITA posts, assumption-laden statements), eleven models, crowdsourced baselines; four preference datasets; prompt, steering and DPO mitigations.
