---
status: Read
paper: LIT-3838
title: 'Nissim and Stemmer — On the generalization properties of differential privacy'
version: 1
history:
- version: 1
  date: '2026-12-09'
  note: >-
    Read on 2026-12-09 for LEAD-362, from arXiv:1504.05800v1 (22 Apr 2015,
    11 pp.), fetched from arxiv.org/pdf; v2 (10 Nov 2015) is a withdrawal
    notice, so v1 is the only version with content and the one Dwork and
    colleagues cite. Text extracted with pdftotext; Theorem 3.1 and Remark
    3.2 checked against a rendered page image (p. 4). Read in full: sections
    1-4, with the proofs of Lemma 3.3, Claim 3.4, Lemma 3.5 and Theorem 4.1
    checked line by line. Section 5 (Lemma 5.1, Corollary 5.2, many
    queries) read, its proofs not checked; Lemma 3.6 is stated without
    proof. Compared beside it: arXiv:1506.02629 v1 and v2 (the NeurIPS
    paper, LIT-3479) for Theorem 8, Lemmas 23-24 and Theorem 25, with
    Theorem 8 checked against v2's rendered p. 8; and the abstract page and
    the statement of Theorem 7.2 of arXiv:1511.02513 (LIT-tmpb4p9r), the
    merged successor. Pages are the arXiv v1 PDF's printed numbers. No email
    address was sent to any service (ADR-008).
date: '2026-12-09'
summary: >-
  An (ε, δ)-differentially private algorithm run on n ≥ (2/ε²) ln(8/δ)
  i.i.d. samples cannot output a predicate whose empirical mean differs
  from its true mean by more than 13ε, except with probability
  (2δ/ε) ln(2/ε) (Theorem 3.1), and the δ/ε cannot be improved to O(δ).
  The proof holds and carries over to functions into [0, 1]; this is
  Theorem 8 of Dwork and colleagues' NeurIPS paper, constant for constant,
  and Lemma 24 there uses it within its hypotheses but for one constant.
---
<!-- inactive-ok-file: CLAIM-1968 CLAIM-1970 CLAIM-tmp54sd0 — Proposed; the claims this reading bears on -->

# NOTE-tmpd9zw6: Nissim and Stemmer — On the generalization properties of differential privacy

## Contribution

A transfer theorem from approximate differential privacy to
generalization, for an algorithm that outputs one predicate: privacy
keeps the predicate's empirical mean on the sample close to its mean on
the distribution, with high probability. It improves the confidence of
Dwork and colleagues' STOC result ([LIT-3528](../literature.d/LIT-3528.md), Theorem 10 there) from a
δ-dependence of order δ^ε to δ/ε up to a log factor, holds for every
(ε, δ)-private algorithm, and is shown tight up to log factors. The
paper was withdrawn on arXiv in November 2015 as "merged with another
manuscript and is now subsumed by arXiv:1511.02513" ([LIT-tmpb4p9r](../literature.d/LIT-tmpb4p9r.md)).

## Key insight

First an expectation bound: no private algorithm, given ℓ independent
samples, can pick a sample and a predicate whose empirical mean exceeds
its true mean in expectation by more than ℓδ + 2ε. Then an
amplification: if one private run overfitted with probability p, running
it on about 1/p independent samples and choosing the worst result with
the exponential mechanism, judged against a fresh sample, would be a
private algorithm that overfits almost always, contradicting the
expectation bound.

## Assumptions

- **Data.** S is n i.i.d. draws from a distribution D over X; the
  probability is over S and the algorithm's coins.
- **Output.** A predicate h: X → {0, 1}; h(S) is its mean on S and h(D)
  its mean under D (§2, p. 3). Functions into [0, 1] are not mentioned.
- **Privacy.** (ε, δ)-differential privacy with respect to changing one
  row (Definition 1.1). For ℓ sub-databases, one row of their
  concatenation.
- **Unstated, all harmless.** ℓ = ε/δ is treated as an integer; δ < ε,
  and in the step that uses Claim 3.4 δ < ε/2; e^ε ≤ 1 + 2ε, which needs
  ε ≤ 1.25. Where any of these fails the theorem's bound is at least 1 or
  its accuracy 13ε at least 1, so it says nothing, and with ℓ = ⌈ε/δ⌉ the
  proof's budget still closes ([CASE-tmppc6z4](../cases.d/CASE-tmppc6z4.md)).

## Key results

- **Theorem 1.2 = Theorem 3.1 (pp. 2, 4).** For an (ε, δ)-private A
  "that operates on a database of size n ≥ 2/ǫ² ln(8/δ) and outputs a
  predicate h : X → {0, 1}", "Pr [|h(S) − h(D)| > 13ǫ] ≤ 2δ/ǫ ln(2/ǫ)".
- **Lemma 3.3 (p. 4), the expectation bound.** For A on ℓ sub-databases
  outputting (h, i): E[h(S_i)] ≤ ℓδ + 2ε + E[h(D)]. Proof checked: the
  ghost-sample swap of x_i for a fresh z, privacy applied once per index
  to the set of outputs (h, i) with h(x_i) = 1 (so ℓ δ-terms), the
  swapped sample again i.i.d. and independent of x_i, and e^ε ≤ 1 + 2ε.
- **Claim 3.4 (p. 5).** Pr[h(S_i) ≤ h(D) + ℓδ + 4ε] ≥ ε. Proof checked;
  its last inequality needs ℓδ + 4ε ≤ 1, unstated, and when that fails
  the event holds with probability 1.
- **Lemma 3.5 (pp. 5-6), one tail.** Pr[h(S) ≤ 13ε + h(D)] ≥
  1 − (δ/ε) ln(2/ε). Proof checked: algorithm B runs A on ℓ = ε/δ
  samples S_1 … S_ℓ, then picks (h_i, i) by the exponential mechanism on
  n·h_i(S_i) − n·h_i(T) for a fresh sample T; B is (2ε, δ)-private by
  composition, the quality having sensitivity 1. If A overfitted with
  probability above (δ/ε) ln(2/ε), some copy overfits by 13ε except with
  probability ε/2; Hoeffding on T, independent of the h_i, costs ε/4 at
  |T| ≥ ln(8/δ)/(2ε²); the exponential mechanism loses at most εn except
  with probability ε/4 at n ≥ (2/ε²) ln(4/δ), which is where the
  theorem's sample size comes from. So with probability above 1 − ε,
  B outputs h_i(S_i) > 11ε + h_i(T) > 10ε + h_i(D), contradicting Claim
  3.4 for B, which needs (ℓ + 1)δ + 8ε. The paper writes the threshold
  as "2ℓδ + 8ǫ"; either is below 10ε.
- **Theorem 3.1 from Lemma 3.5.** The other tail is left to "similar
  arguments" (p. 6). It follows at once: the algorithm that outputs 1 − h
  is private by post-processing, and a union of the two tails gives the
  factor 2.
- **Remark 3.2 (p. 4).** For accuracy α and confidence β it sets
  ε ≤ α/13, δ ≤ αβ/(26 ln(12/α)) and n ≥ (676/α²) ln(74/(αβ)). The δ
  should have ln(26/α): as printed, Theorem 3.1 gives confidence
  β·ln(26/α)/ln(12/α), 7 to 24% above β for α from 10⁻⁴ to 0.5. The n
  condition is sufficient. Dwork and colleagues do not use the remark.
- **Theorem 4.1 (p. 8), tightness.** For every α > δ there is a
  (0, δ)-private A with Pr[h(S) ≥ h(U) + α] ≥ δ/(2α). Proof checked:
  release each of 1/α disjoint blocks with probability δ, output the
  indicator of the released points.
- **Lemma 5.1 (p. 8), k predicates.** Pr[∃j: |h_j(S) − h_j(D)| > 55ε] ≤
  (4δ/ε) ln(2/ε) for n ≥ (2/ε²) ln(2k/δ), through Lemma 3.6 (two
  databases, 26ε), stated without proof. Not checked; its proof has at
  least one slip ("except with probability (1 − δ)" where δ is meant).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | An (ε, δ)-private algorithm's output predicate generalizes to 13ε except with probability (2δ/ε) ln(2/ε) | strong | Theorem 3.1, proof checked |
| C2 | O(δ) confidence is impossible in general | strong | Theorem 4.1, proof checked |
| C3 | The bound holds simultaneously for k adaptively output predicates at 55ε, so PMW answers k queries with n growing as log k | moderate | Lemma 5.1, Corollary 5.2, proofs not checked here |

## Concepts

- **Expectation to high probability.** The amplification by many
  independent runs and a private selection of the worst; the merged
  successor calls the selecting algorithm a "monitor".

## Connections

It improves the approximate-privacy transfer of the STOC paper
([LIT-3528](../literature.d/LIT-3528.md), Theorem 10; [NOTE-2512](NOTE-2512.md)), and compares itself with Bassily,
Smith, Steinke and Ullman (arXiv:1503.04843), with which it was merged
into [LIT-tmpb4p9r](../literature.d/LIT-tmpb4p9r.md). The NeurIPS paper ([LIT-3479](../literature.d/LIT-3479.md), [NOTE-2519](NOTE-2519.md)) states its
theorem as Theorem 8 and uses it in Lemma 24 for the second branch of
Thresholdout's guarantee.

## Bearing on the record

- **Theorem 8 of the NeurIPS paper** ([NOTE-2519](NOTE-2519.md)) is Theorem 3.1 here,
  constant for constant: 13ε, n ≥ 2 ln(8/δ)/ε², and (2δ/ε) ln(2/ε), in
  both arXiv versions of the NeurIPS paper. It differs in two
  transcriptions, both covered. It states the result for functions into
  [0, 1], where this paper proves it for predicates; every step carries
  over (privacy bounds the expectation of any [0, 1]-valued function of
  the output, by integrating over thresholds; Claim 3.4 uses only values
  in [0, 1]; Hoeffding and the sensitivity of n·h(S) hold for them), and
  the merged successor states its version for low-sensitivity queries
  (Theorem 7.2, statement only read). And the NeurIPS v2 prints "≥ 13ε"
  where this paper and the NeurIPS v1 print "> 13ε"; the proof reaches
  its contradiction with room, so the weak inequality holds too.
- **Lemma 24 of the NeurIPS paper**, the second branch of Thresholdout's
  guarantee, uses it within its hypotheses but for one constant
  ([CLAIM-tmp54sd0](../claims.d/CLAIM-tmp54sd0.md), [CASE-tmppc6z4](../cases.d/CASE-tmppc6z4.md)). Its ε = τ/13 and δ = βτ/(26 ln(26/τ))
  give exactly 13ε = τ and (2δ/ε) ln(2/ε) = β. Each query φ_i is a
  post-processing of Thresholdout's transcript, which Lemma 23 makes
  (√(32B ln(2/δ))/(σn), δ)-private in the holdout, and maps into [0, 1].
  Lemma 24 omits Theorem 8's side condition n ≥ 2 ln(8/δ)/ε², which never
  decides Theorem 25's condition, and its constant 80 is short where the
  n1 branch is the smaller one.
- **[QUESTION-196](../questions.d/QUESTION-196.md) and [CLAIM-1968](../claims.d/CLAIM-1968.md).** The transfer theorem [CLAIM-1968](../claims.d/CLAIM-1968.md)
  took as stated is now read and checked; the second branch stands,
  in O-form unchanged.
- **[CLAIM-1970](../claims.d/CLAIM-1970.md).** This paper's route does not use moments, but it does
  not repair the STOC Theorem 10 the claim concerns: at that theorem's
  ε = τ/4 it gives accuracy 13τ/4, not τ. The bearing on [THEORY-2463](../theory.d/THEORY-2463.md), the
  STOC paper's expected reading, is the same contrast and is carried by
  the dated note on [CLAIM-1970](../claims.d/CLAIM-1970.md).
- The theorems are mathematics of statistical validity; no instruction
  for machine-learning practice is drawn from them here.

## Limitations

- Withdrawn on arXiv and subsumed by [LIT-tmpb4p9r](../literature.d/LIT-tmpb4p9r.md); the record holds the
  version Dwork and colleagues cite.
- Stated for predicates only; the [0, 1] form the NeurIPS paper uses is
  the reader's extension, checked step by step, not the authors'.
- Constants are loose (13ε accuracy); the successor's are different
  (18ε, δ/ε).
- Remark 3.2's δ is misprinted, and Lemma 3.6 and the many-query results
  of section 5 were not checked.
