---
status: Skimmed
paper: LIT-4126
title: 'Kane, Lovett, Moran and Zhang — inference dimension, defined relative to the permitted queries, gives labels of n points in logarithmically many queries when finite and needs linearly many when not'
version: 1
history:
- version: 1
  date: '2026-12-11'
  note: >-
    Read in part by the lead worker of the lead to read Hopkins, Kane,
    Lovett and Moshkovitz on bounded-memory active learning, in arXiv
    1704.03564v2 (2017-06-02), https://arxiv.org/pdf/1704.03564, fetched
    2026-12-11 with no obstacle. Read: the abstract, §1.2 (results,
    §1.2.2 on inference dimension and the general framework with
    Theorems 1.7 and 1.9), §1.4.3 (streaming with bounded memory), §2.2
    and §3's Definition 3.1 and the statements of Theorem 3.2 and Lemma
    3.3. Skipped: the proofs, §4 on halfspaces, related work. The FOCS
    version was not consulted. No email address was sent to any service.
date: '2026-12-11'
summary: >-
  Inference dimension is the least k such that in every k-point sample,
  under every concept, some point's label is determined by label and
  additional queries on the rest. It is defined for a prescribed query
  set Q(S) (§2.2, Definition 3.1): with labels alone it is the star
  dimension, and planar halfspaces have it finite only with
  comparisons. Finite inference dimension gives O(k log k log n) queries
  for n points; t-local queries need Ω(k/t) when it exceeds k. Bounded
  memory beyond thresholds and planar halfspaces is left open.
---

# NOTE-tmpv5poy: Kane, Lovett, Moran and Zhang — inference dimension, defined relative to the permitted queries, gives labels of n points in logarithmically many queries when finite and needs linearly many when not

## Contribution

A combinatorial parameter, inference dimension, that characterizes when
a learner allowed label queries and additional queries can reveal the
labels of an n-point realizable sample in O(log n) queries, with
halfspaces under comparison queries as the worked case (bounded bit
complexity or margin in higher dimensions).

## Key results

- **Relative to the queries** (§2.2). "Consider an extension of the
  active learning setting, by allowing the learning algorithm to use
  additional queries from a prescribed set of queries Q." The definition
  (§3): "Let (X, H) be a hypothesis class ... and let Q be a set of
  additional queries", S ⟹_f x when "there exists a sequence Q̄ of
  answered label queries of S and/or additional queries from Q(S) that
  determine the label of x". Definition 3.1: "the minimal number k such
  that for every S ⊆ X of size k, and every c ∈ H there exists x ∈ S
  such that S \ {x} ⟹_f x."
- **Labels alone are a special case** (§1.2.2): "when only label queries
  are allowed, the inference dimension specializes to the the star
  dimension (Hanneke and Yang, 2015)". Thresholds have inference
  dimension 3 with labels alone; half-planes have it at most 7 (5, in a
  footnote) with comparisons, where "comparison queries are not
  required" for thresholds but are for half-planes.
- **Theorem 1.5**: O(k log k log n) queries for any realizable sample of
  size n; Ω(k) for samples of size k when it is k. The general framework
  (Theorems 1.7 and 1.9) takes any Q(S); the lower bound needs t-local
  queries, "its answer is determined by f(x1), ..., f(xt)", and gives
  Ω(k/t).
- **A dichotomy** (§1.2.2): "if the inference dimension is finite then
  the query complexity is logarithmic in 1/ε, and if it is infinite then
  the query complexity is Ω(1/ε)".
- **Bounded memory** (§1.4.3). For thresholds an online algorithm "with
  memory M = 2 saves the 2 examples x, y where the sign-change occurs";
  "a slightly more complicated algorithm, which uses comparison queries
  and memory M ≤ 10, has a similar behaviour for half-planes in R2. We
  leave as an open question whether similar algorithms exist for
  arbitrarty classes (X, H) with low inference dimension."

## Assumptions

Realizable samples; exact answers; each concept the sign of a real
function, which the comparison query reads.

## Concepts

Inference dimension; S ⟹ x; confident (RPU) learner and coverage;
t-local query; star dimension.

## Bearing on the record

- **[QUESTION-110](../questions.d/QUESTION-110.md).** Inference dimension is defined for a prescribed query
  set and changes with it, which supports the note of 2026-12-09 that it
  is relative to the questions permitted, and gives [LEAD-466](../leads.d/LEAD-466.md) its query
  family as a parameter.
- **[QUESTION-611](../questions.d/QUESTION-611.md).** Background: the open question of §1.4.3 is the one
  Hopkins et al. partly answer ([NOTE-tmp3hao7](NOTE-tmp3hao7.md)).

## Limitations

Proofs and the halfspace section not read; the theorems are taken as
stated. The notation writes the parameter as "of (X, H)" while the
definition depends on Q, so a reader who skips §3's preamble could take
it for a property of the class alone.
