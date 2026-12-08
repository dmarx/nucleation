---
status: Read
paper: LIT-3528
title: 'Dwork et al. — Preserving statistical validity in adaptive data analysis'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read on 2026-12-08 for LEAD-362, from arXiv:1411.2664v3 (2 Mar 2016,
    29 pp.), fetched from arxiv.org/pdf, text extracted with pdftotext.
    The STOC 2015 proceedings text was not sought; this is the authors'
    later arXiv version, which may differ from it in wording and
    constants. Read in full: sections 1-5 (pp. 1-21), with the proofs of
    Lemma 8, Theorems 9, 10 and 11 and Corollary 12 checked line by line,
    and Appendices B and C (pp. 25-29), with Lemmas 29-31 checked.
    Skimmed: Appendix A (the naive method's failure) and the references.
    Lemma 30 was tested numerically against exact binomial moments
    (CASE-tmp0g74f). No email address was sent to any service (ADR-008).
date: '2026-12-08'
summary: >-
  An analyst who reaches the data only through a differentially private
  mechanism produces queries whose empirical means stay close to their
  true means with high probability, whatever her strategy. Hence m
  adaptive statistical queries can be answered with n growing as √m (and
  polylogarithmic factors) by adding noise, and polylogarithmically in m
  by an inefficient mechanism, where exact empirical answers can fail
  after a number of queries linear in n. The moment lemma (Lemma 30)
  under two of the transfer theorems' written proofs is false as stated;
  the McDiarmid route (Theorem 11), which the reusable holdout uses, is
  sound.
---
<!-- inactive-ok-file: THEORY-2463 CLAIM-1736 — Proposed; the expected reading of this work and a claim this reading bears on, named in the bearings -->

# NOTE-tmpojvg0: Dwork et al. — Preserving statistical validity in adaptive data analysis

## Contribution

The paper poses the problem of answering statistical queries chosen
adaptively from earlier answers on the same sample, and solves it with a
transfer theorem: a function output by a differentially private
algorithm on a random dataset generalizes, its empirical mean close to
its true mean with high probability. Since post-processing keeps
privacy, an arbitrary analyst who sees only private answers is such an
algorithm, so known private query-answering mechanisms become valid
mechanisms for adaptive analysis.

## Key insight

What makes adaptivity dangerous is that later queries depend on the
sample through earlier answers. Differential privacy caps how much any
answer depends on any single sample point, and post-processing cannot
undo the cap, so the analyst's whole strategy inherits it, and a query
so chosen behaves almost as if it had been fixed before the data were
drawn.

## Assumptions

- **Data.** n i.i.d. draws from P on a **discrete** universe X (§2, p. 8).
- **Queries.** Statistical queries ψ: X → [0, 1] with tolerance τ
  (Definition 4); Theorem 11 alone allows any output space.
- **The analyst.** Arbitrary, adaptive, possibly adversarial, with access
  to S only through the oracle.
- **Failure probability per query.** The bounds of §5 are per query; the
  informal theorems of §1.2 take β = β′/m by a union bound (p. 16).

## Key results

- **§1.1 (p. 3), the naive method fails.** "We observe that such a bad
  dependence is inherent in the standard approach of estimating
  expectations by the exact empirical average on the samples": by the
  reconstruction attack of Dinur and Nissim, linearly many non-adaptive
  queries reconstruct nearly all of the sample, after which one query
  can be far off. "Note that this requires only a single round of
  adaptivity!"
- **Theorem 9 (p. 11).** ε-private A outputting φ: X → [0, 1]; for
  n ≥ 12 ln(4/β)/τ² and ε ≤ τ/2, P[|P[φ] − E_S[φ]| > τ] ≤ β. Proof by
  Lemma 8 (the k-th moment of E_S[φ] given φ = ψ is at most e^{kε} that
  of a fresh sample) and Lemma 31.
- **Theorem 10 (p. 12).** (ε, δ)-private A: for n ≥ 48 ln(4/β)/τ²,
  ε ≤ τ/4 and δ = exp(−4 ln(8/β)/τ), P[|P[φ] − E_S[φ]| > τ] ≤ β. This is
  the Supplementary Material's Theorem 8 ([LIT-964](../literature.d/LIT-964.md)), which gives
  n ≥ 48 ln(8/β)/τ²; the proof's final rescaling of τ and β by 2 gives
  ln(8/β), so the SM's form is the one the proof supports. The proof
  conditions on P[φ] lying in a bucket of width τ, not on φ = ψ, so that
  events of tiny probability can be ignored.
- **Theorem 11 (p. 14).** ε-private A with any range Z; if
  max_y P[S ∈ R(y)] ≤ β and ε ≤ √(ln(1/β)/(2n)), then
  P[S ∈ R(Y)] ≤ 3√β. Proof checked: McDiarmid on
  g(S) = ln(P[Y = y | S]/P[Y = y]), whose mean is at most 0 by Jensen,
  then shells B_i and a geometric sum. This is the Supplementary
  Material's Theorem 6 and the NeurIPS paper's Theorem 6.
- **Corollary 12 (p. 16).** ε ≤ √(τ² − ln 2/(2n)) gives
  P[|P[φ] − E_S[φ]| > τ] ≤ 3√2 e^{−τ²n}. The SM's Corollary 7 (ε ≤ τ,
  6e^{−τ²n}) is the NeurIPS paper's two-sided form of the same route.
- **Theorem 2 (informal, p. 4) and Corollary 16 (p. 17).** Adding
  Laplace noise answers m adaptive queries for n = O(√m log^{1.5}(1/β)/
  τ^{2.5}), efficiently. Theorem 1 (p. 4), by private multiplicative
  weights (Corollaries 18-19), needs only polylogarithmic dependence on m
  but time linear in |X|; under cryptographic assumptions no efficient
  algorithm answers more than about n² adversarial queries (p. 4).
- **Theorem 21 (p. 20).** Exponentially many queries with r rounds of
  adaptivity for n = O(r ln(1/β)/τ²), paying only for rounds in which a
  guess actually overfits (Remark 22), the idea Thresholdout develops.
- **Lemma 30 (p. 27), false as stated.** "M_k[B(n, p)] ≤ p^k +
  (k ln n + 1)·(k/n)^k". For k = 2, n = 10,000, p = 0.5 the left side is
  p² + p(1 − p)/n = 0.250025 and the right side 0.2500008. The proof's
  step "ln(1 + γ0) ≤ ln(k/(np))" fails when k/(np) is below about e,
  which is the regime the theorems use. Lemma 31, and so the written
  proofs of Theorems 9 and 10, rest on it ([CLAIM-tmprq7ni](../claims.d/CLAIM-tmprq7ni.md)).
  Lemma 31's statement also requires k ≥ 4p ln(2/β)/τ while its proof
  uses k ≥ 4 ln(2/β)/τ, without the p.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Exact empirical answers can fail after linearly many adaptive queries | strong | the Dinur-Nissim reconstruction, cited; Appendix A |
| C2 | Pure privacy transfers to generalization for any output (Theorem 11) | strong | proof, checked |
| C3 | Pure and approximate privacy transfer for statistical queries by moments (Theorems 9, 10) | moderate | the conclusions hold at the values tested; the written proofs use a false lemma |
| C4 | About n² adaptive queries can be answered efficiently, exponentially many inefficiently | moderate | the transfer theorems applied to known private mechanisms, which rest on C3 for the (ε, δ) bounds |

## Concepts

- **Transfer theorem.** A statement that privacy of the mechanism implies
  generalization of what is computed from its outputs.
- **Rounds of adaptivity.** Blocks of queries each fixed by the answers to
  earlier blocks (§5.3).
- **The naive method.** Answering each query with its exact empirical
  mean.

## Connections

Builds on differential privacy (Dwork, McSherry, Nissim and Smith 2006)
and its composition and post-processing theorems (Dwork and Roth 2014).
Bassily, Nissim, Smith, Steinke, Stemmer and Ullman (2015) and Nissim and
Stemmer (2015) give a sharper analysis of the δ > 0 case, which the
NeurIPS companion ([LIT-3479](../literature.d/LIT-3479.md)) uses for Thresholdout instead of
Theorem 10. Hardt and Ullman (2014) and Steinke and Ullman (2015) give
the computational lower bounds. Russo and Zou (2015), the mutual
information route ([THEORY-028](../theory.d/THEORY-028.md)), is said not to give high-probability
bounds (p. 8).

## Bearing on the record

- **[QUESTION-196](../questions.d/QUESTION-196.md).** The question asks for the proofs of the SM's
  Theorems 6 and 8. Theorem 6 is Theorem 11 here, and its proof holds.
  Theorem 8 is Theorem 10 here; its conclusion survives the numeric check
  of [CASE-tmp0g74f](../cases.d/CASE-tmp0g74f.md), but its written proof rests on Lemma 30, which is
  false as stated. Thresholdout's guarantee does not use Theorem 10.
- **[THEORY-2463](../theory.d/THEORY-2463.md)**, the expected reading of this work: confirmed. The
  efficient mechanism's √m dependence is Theorem 2 and Corollary 16, the
  linear failure of exact answers §1.1. Its promote_when is met.
- **[THEORY-318](../theory.d/THEORY-318.md)** holds the max-information route, from the NeurIPS
  companion; this paper's own proofs go by moments and by McDiarmid.
- **[CLAIM-1736](../claims.d/CLAIM-1736.md).** §1.1 is a proof-level case of its thesis: an
  unaltered sample answered exactly can be exhausted by adaptive
  questioning, with one round of adaptivity enough.

## Limitations

- Statistical queries on a discrete universe for Theorems 9 and 10;
  Theorem 11 is general but needs pure privacy.
- Constants are loose and some statements carry small slips (Theorem
  10's ln(4/β) where its proof gives ln(8/β)).
- The arXiv v3 text was read, not the STOC proceedings.

## Open questions

- Whether Lemma 30 can be repaired to the form Lemma 31 needs, or
  Theorems 9 and 10 reproved without it. Later work (Bassily et al.)
  proves stronger approximate-privacy transfers by another route; the
  record has not read it.
