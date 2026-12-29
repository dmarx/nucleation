---
number: 2659
status: Proposed
formerly:
- THEORY-tmpt4h53
promote_when: >-
  A second reading of Definition 3.1 and its preamble in the FOCS 2017
  version, or a later paper restating it, confirming that inference
  dimension is defined for a prescribed set of additional queries and
  that its finiteness governs logarithmic against linear query
  complexity for realizable samples.
title: 'Inference dimension is defined relative to the permitted queries, and finite inference dimension is what makes logarithmic query complexity possible'
short_label: "Query-relative dimension"
statement: >-
  Kane, Lovett, Moran and Zhang define the inference dimension of a class
  with a prescribed set of additional queries as the least k such that in
  every k-point sample, under every concept, some point's label is
  determined by the label and additional queries on the others; it
  specializes to the star dimension when only labels are allowed and can
  be finite with comparisons where it is infinite with labels; when it is
  k, the labels of any realizable n-point sample can be revealed in
  O(k log k log n) queries, and when it exceeds k and the queries are
  t-local, Ω(k/t) queries are needed for some k-point sample
version: 1
warrant: demonstrated
defeated_if: >-
  A reading of the published text showing that the definition does not
  depend on the query set, or an error in the proof of Theorem 3.2 or
  Theorem 3.5.
tags:
- learning-theory
- mathematics
date: '2026-12-11'
source:
- LIT-4126
bears_on:
- QUESTION-110
summary: >-
  Kane, Lovett, Moran and Zhang (FOCS 2017), [LIT-4126](../literature.d/LIT-4126.md), read in part in
  [NOTE-2564](../notes.d/NOTE-2564.md): §2.2, Definition 3.1 and the statements of Theorems 1.5,
  1.7 and 1.9. It confirms A8 §2 of the exchange "Paper Neighborhood
  Overview": the parameter "depends on the relations the learner can
  interrogate". Proofs not read.
---


# THEORY-2659: Inference dimension is defined relative to the permitted queries, and finite inference dimension is what makes logarithmic query complexity possible

## Source

Kane, Lovett, Moran and Zhang (FOCS 2017), [LIT-4126](../literature.d/LIT-4126.md), read in part in
[NOTE-2564](../notes.d/NOTE-2564.md) (arXiv v2).

## What was actually shown

The definition is parameterized by "a prescribed set of queries Q", the
queries Q(S) allowed on a sample S. Change Q and the parameter changes:
with labels alone it is the star dimension; thresholds have it 3 with
labels alone, half-planes have it finite (at most 7, exactly 5) only
with comparisons, and higher-dimensional halfspaces have it infinite
even with comparisons unless margin or bit complexity is bounded. The
upper bound needs an algorithm that infers all answers in Q(S) cheaply;
the lower bound needs the queries to be t-local. Both could have failed:
a class with finite inference dimension needing linearly many queries
would have broken the characterization.

## What this does not say

- Nothing about memory: the algorithm is pool-based, and bounded memory
  for low inference dimension is left open (§1.4.3).
- Nothing about noise: answers are exact.
- Not that the query family is the only parameter: the result also
  depends on the cost of inferring all of Q(S), q(n), which is a cost of
  the query family too.
