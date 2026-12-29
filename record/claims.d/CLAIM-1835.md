---
number: 1835
status: Proposed
formerly:
- CLAIM-tmp35uii
title: 'A topic''s genealogy is not its place in the hierarchy'
short_label: "Topic origin isn't place"
statement: >-
  Where a topic came from and what it falls under are different
  relations: a topic can be differentiated from earlier classifications
  without being narrower than any of them, so a record that keeps its
  topical structure should hold subsumption (broader), genealogy
  (differentiated from) and affinity (related) apart, as a polyhierarchy
  rather than a tree
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A topic the record split off whose source topics are, in every case,
  exactly its broader topics, so that genealogy and subsumption coincide
  on the record's own history; or a retrieval or review task that the
  three relations serve no better than one.
tags:
- design-rationale
- information-retrieval
date: '2026-12-05'
line:
- record-as-apparatus
bears_on:
- QUESTION-579
complements:
- CLAIM-1836
summary: >-
  A's, at A2 §2 of the exchange "Consolidate Luria Config" (ChatGPT,
  shared 2026-12-05): "A topic can have emerged from a classification
  without being a subtopic of it", with the relations broader,
  differentiated_from and related, and `altruism` as its example (from
  moral psychology, natural sciences and personhood, a subtopic of
  none). The wording is A's; adopting it is the owner's call.
---

# CLAIM-1835: A topic's genealogy is not its place in the hierarchy

## The claim

A2 §2 proposes three relations between topics:

| Relation | Meaning (A2) |
|---|---|
| `broader` | "The subject falls within a more encompassing subject" |
| `differentiated_from` | "This topic emerged from distinctions made within earlier classifications" |
| `related` | "A substantive topical affinity without subsumption" |

"These are importantly different. A topic can have emerged from a
classification without being a subtopic of it." A2's example: `altruism`
"emerged from literature distributed across moral psychology, natural
sciences and personhood. That doesn't necessarily make it a subordinate
topic of all three." A2 calls its figure hypothetical.

## Check

[ADR-062](../decisions.d/ADR-062.md), which added `altruism`, is the place to test the example: which
topics its holdings came from, and whether any of them is a topic
`altruism` falls under. [LEAD-375](../leads.d/LEAD-375.md) tests the claim across the record's splits.
