---
number: 1833
status: Proposed
formerly:
- CLAIM-tmp2bkj0
title: 'Where the declared topic hierarchy and topic co-occurrence disagree, the disagreement is evidence for revising the taxonomy or the tagging'
short_label: "Tag overlap tests topics"
statement: >-
  If the record declares a topical hierarchy, the co-occurrence of
  topics on its entries is an independent signal to evaluate it by:
  strong co-occurrence between distant topics suggests a missing
  relation, clusters within one topic a candidate split, near-identical
  holdings a candidate merge, and persistent mismatch a review of the
  tagging; co-occurrence alone does not establish subsumption, since it
  is symmetric and shaped by tagging conventions and reading interests,
  so candidate relations are derived by computation and adopted by
  review
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A comparison of a declared hierarchy with the record's co-occurrence
  graph in which the disagreements flag no split, merge or missing
  relation a reviewer accepts at a rate above chance; or one in which
  the co-occurrence graph is fixed by the tagging rules (primary topic
  first, a flag last) rather than by the holdings.
tags:
- information-retrieval
- network-science
date: '2026-12-05'
line:
- record-as-apparatus
bears_on:
- QUESTION-579
complements:
- CLAIM-1836
summary: >-
  A's, at A2 §4 of the exchange "Consolidate Luria Config" (ChatGPT,
  shared 2026-12-05): keep the co-occurrence structure the owner points
  to ([CLAIM-1836](CLAIM-1836.md)) "as an independent empirical signal against which
  the explicit taxonomy can be evaluated", with a table reading kinds of
  disagreement, and the caveat that co-occurrence "is symmetric, whereas
  a broader/narrower relation is directional". The wording is A's;
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1836, CASE-344 — Proposed or new; entries this entry cites as open -->

# CLAIM-1833: Where the declared topic hierarchy and topic co-occurrence disagree, the disagreement is evidence for revising the taxonomy or the tagging

## The claim

A2 §4: two graphs, an empirical one "derived from topical co-occurrence in
the holdings" and a declared one, the "curated topical hierarchy, with
explicit semantic commitments". A2's readings of their disagreement:

| Observation | Possible interpretation (A2) |
|---|---|
| Strong co-occurrence between distant topics | Cross-disciplinary connection or missing relation |
| Several clusters within one broad topic | Candidate for differentiation |
| Two topics with nearly identical holdings | Candidate for consolidation |
| A topic spanning otherwise disconnected clusters | Bridging concept |
| Persistent mismatch between hierarchy and holdings | Taxonomy or tagging practice needs review |

The caveat is A2's too: co-occurrence "is symmetric, whereas a
broader/narrower relation is directional. It is also influenced by the
record's historical tagging conventions and reading interests. You could
derive candidate relations computationally, but adopt them through
review."

## Gap

A2 says it has "not computed the actual topical co-occurrence matrix or
reconstructed the full taxonomy's history". The claim has no test; [LEAD-375](../leads.d/LEAD-375.md) is
one. The record holds a related use of co-occurrence elsewhere: [CASE-344](../cases.d/CASE-344.md)
reads PMI along WordNet, a declared hierarchy against co-occurrence
statistics in text, which may supply the method.
