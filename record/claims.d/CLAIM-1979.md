---
number: 1979
status: Active
formerly:
- CLAIM-tmpdcgjv
title: 'Correcting a present judgment does not require being able to reconstruct the corrected history'
short_label: "Fixes need no history"
statement: >-
  A system can keep exactly what it needs to give the right present answer
  after any correction in a declared family while being unable to say how
  its earlier judgments would have gone had the correction held from the
  start; correcting the present and revising the history are separate
  capabilities, and the second needs memory the first does not
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the construction below, that is, two histories that the
  kept state merges but that agree on every corrected past query; or a
  showing that how its earlier judgments would have gone is not a query the
  record's notion of correction can ask, so that the separation concerns
  nothing the record means by correcting.
tags:
- databases
- learning-theory
- epistemology
date: '2026-12-09'
line:
- self-correction
- records-of-inquiry
bears_on:
- QUESTION-105
uses:
- TERM-085
complements:
- CLAIM-1978
summary: >-
  A10 §2 of the exchange "Paper Neighborhood Overview" (ChatGPT,
  2026-12-09), from the retroactive data-structure literature's split
  between partial retroactivity (revise a past operation, query the
  present) and full retroactivity (revise it, query the past). The
  wording of the claim is A's (ChatGPT, at A10 of the exchange "Paper
  Neighborhood Overview"); the construction and its check are the
  assistant's (Claude, in this session).
---

# CLAIM-1979: Correcting a present judgment does not require being able to reconstruct the corrected history

## The claim

A10 §2 separates "Three different strengths of revisability": dynamic
maintenance, "Update the present state as new evidence arrives"; partial
retroactivity, "Revise a past operation and query its consequences in the
present"; full retroactivity, "Revise a past operation and interrogate the
resulting historical trajectory". It says the literature "demonstrates
that these capabilities can have substantially different computational
costs", and draws: "**a system may be able to correct its present judgment
without being able to reconstruct how its development would have proceeded
under the corrected judgment.**"

## The construction (the assistant's)

A did not show the separation; it attributes it to the literature
(Demaine, Iacono and Langerman, "Retroactive Data Structures", 2007, and
its successors, unread here). A minimal instance:

- **Setting.** A learner of a threshold h(x) = 1[x ≤ θ] sees positive
  observations one at a time and infers that everything up to the largest
  is positive. Corrections are retractions of named observations, at most
  r = 1 of them.
- **The kept state.** The two largest observations. It is correction-safe
  for the present query: after one retraction the largest survivor is
  among them. This is [CLAIM-1427](CLAIM-1427.md)'s least state for this family.
- **Two histories.** H1 = (5, 8) and H2 = (8, 5). Both keep {5, 8}.
- **Present query after retracting 8.** Both answer 5: correct, and the
  same, as the kept state requires.
- **Corrected past query.** Had 8 never been observed, what would the
  inference have been after the first observation? H1: 5. H2: nothing
  inferred. The kept state merges H1 and H2, so it cannot answer.

Checked with `python3 -I` (the script prints: same kept state (5, 8);
present after retracting 8: 5 and 5; corrected step-1 inference: 5 and
None). Any state that answers the corrected past query must keep some of the
order of arrival, which the present query never needs.

## What it does not say

It does not say the history query is always dearer by much; how much is
the literature's question. Nor does it say a system ought to keep its
history: whether the corrected trajectory matters, for blame, for
learning from the episode or for counterfactual inquiry, is a separate
question from whether it can be had.
