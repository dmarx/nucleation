---
status: Skimmed
paper: LIT-4019
title: 'Hopkins, Kane, Lovett and Mahajan — under bounded or low noise, comparisons let a learner make no errors with high probability by keeping only answers that noisy sorting has made reliable, never withdrawing any'
version: 1
history:
- version: 1
  date: '2026-12-11'
  note: >-
    Read in part by the lead worker of the lead to read Hopkins, Kane,
    Lovett and Moshkovitz on bounded-memory active learning, in arXiv
    2001.05497v1 (2020-01-15), https://arxiv.org/pdf/2001.05497, fetched
    2026-12-11 with no obstacle. Read: the abstract, §1 (introduction,
    preliminaries including the noise models and Definition 1.3, the main
    results' statements, and the techniques §§1.3.1-1.3.3) and §2.1's
    Algorithm 1. Skipped: the proofs, the Tsybakov algorithm (§3) beyond
    its statement, the appendices. The PMLR version was not consulted.
    No email address was sent to any service.
date: '2026-12-11'
summary: >-
  Almost Reliable and Probably Useful learning: with probability 1 − δr
  the learner labels nothing wrongly with respect to the Bayes optimal
  classifier. Noise is persistent (the same query always gets the same
  answer). Under Massart noise, finite inference dimension with
  comparisons gives ARPU learning: noisy sorting (Braverman and Mossel)
  orders a sample, and only labels and comparisons of well-separated
  points enter an inference LP that only grows. Wrong answers are kept
  out by aggregation, not withdrawn; memory is not bounded.
---

<!-- inactive-ok-file: THEORY-tmpt4h53 — Proposed; filed by the lead's run of 2026-12-11 -->

# NOTE-tmpxq9g4: Hopkins, Kane, Lovett and Mahajan — under bounded or low noise, comparisons let a learner make no errors with high probability by keeping only answers that noisy sorting has made reliable, never withdrawing any

## Contribution

Extends the inference-based learners of Kane et al. ([LIT-4126](../literature.d/LIT-4126.md)) to
Massart and a generalized Tsybakov noise, keeping a reliability
guarantee: Almost Reliable and Probably Useful (ARPU) learning.

## Key results

- **Why inference breaks under noise** (§1): "While Kane et al.'s
  RPU-learner is computationally efficient, it is not tolerant to noise
  – the linear program is sensitive to errors in both labels and
  comparisons."
- **Persistent noise** (§1.1.6): "querying QL on the same point again
  (and similarly querying QC with the same pair of points again) would
  generate the same answer. This is a realistic model for the case where
  the oracle is a human expert who may err with some probability across
  different inputs, but will always return the same answer on the same
  input." Massart: each answer correct with probability at least
  1/2 + λ.
- **ARPU** (Definition 1.3): probably useful, and reliable,
  "Pr[∀x ∈ X, A(S)(x) ∈ {h⋆(x), ⊥}] ≥ 1 − δr", with h⋆ the Bayes optimal
  classifier; "setting δr = 0 reduces exactly to RPU learning".
- **How errors are kept out** (§1.3.2). Noisy sorting finds a maximum
  likelihood order in which no point moves more than O_λ(log n) from its
  true place, so comparisons between well-separated points are right
  with high probability. "By using only such separated points to build
  our inference LP, our algorithms are almost reliable – a point can
  only be mislabeled if some well-separated comparison is wrong, a low
  probability event."
- **What is kept** (Algorithm 1, §2.1). The LP starts empty; each round
  sorts a fresh sample and "Update[s] LP constraints using comparisons
  and labels of elements in S′ separated by Oλ(log(n)) from each other";
  nothing is removed. Theorem 1.4 requires "inference dimension k with
  respect to comparison queries".
- **Tsybakov** (§§1.2, 1.3.3): near the boundary comparisons "look
  random"; equitable sets detect clusters, and a structural lemma infers
  a point of any large enough cluster from the rest.

## Assumptions

Bayes optimal classifier in the class; persistent Massart or generalized
Tsybakov noise; comparison queries; continuous distributions (Massart)
or margin and concentration conditions (Tsybakov).

## Concepts

ARPU learning; Massart and generalized Tsybakov noise; noisy sorting and
pointwise movement; equitability; inference LP.

## Bearing on the record

- **[QUESTION-611](../questions.d/QUESTION-611.md).** A wrong answer is never withdrawn. It is excluded
  before it enters, by keeping only the answers that aggregation over a
  sorted sample makes reliable; once a constraint is in the LP it stays,
  and if it is wrong (probability at most δr) the learner can mislabel.
  The LP grows with the rounds, so this is not bounded memory either.
  Nothing here narrows the question to a case where bounded memory keeps
  what withdrawal needs.
- **[QUESTION-110](../questions.d/QUESTION-110.md).** Theorem 1.4's hypothesis, inference dimension "with
  respect to comparison queries", is the query-relative parameter of
  [THEORY-tmpt4h53](../theory.d/THEORY-tmpt4h53.md).

## Limitations

Proofs not read, and the query bounds' exact exponents are garbled in
the extracted text, so none is quoted. The PMLR version may differ in
numbering.
