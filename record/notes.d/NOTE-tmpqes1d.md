---
status: Read
paper: LIT-3479
title: 'Dwork et al. — Generalization in adaptive data analysis and holdout reuse'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read on 2026-12-08 for LEAD-362, from arXiv:1506.02629v2 (25 Sep 2015,
    the full version, 29 pp.), fetched from arxiv.org/pdf, text extracted
    with pdftotext and the bounds of Theorem 25 checked against rendered
    page images. Read in full: sections 1-4 (pp. 1-20), with every proof
    in sections 2-4 checked line by line, and section 5 (the experiment,
    pp. 20-22). Skimmed: Appendix A (randomized description length) and
    Appendix B (the median mechanism). Compared beside it: the NeurIPS
    2015 proceedings PDF (proceedings.neurips.cc, 9 pp.), whose Theorem 9
    is Theorem 25 here with the same bound, and arXiv v1 (8 Jun 2015),
    whose Thresholdout analysis (Theorem 22) is an earlier, different one.
    The Science Supplementary Material (LIT-964) was re-opened at p. 7 to
    compare its Theorem 11. Pages are the arXiv v2 PDF's. No email address
    was sent to any service (ADR-008).
date: '2026-12-08'
summary: >-
  Max-information, the log of the most that seeing an analysis's output
  raises the probability of any one dataset, bounds the chance of any bad
  event by a factor 2^k, composes adaptively, survives post-processing,
  and is bounded both by pure differential privacy and by short output
  description. Thresholdout, a sparse-vector mechanism over a holdout,
  keeps every answer it gives before B training-set overfits occur within
  τ of the true mean with probability 1 − β (Theorem 25), for a holdout
  of size O(ln(m/β)/τ²)·min{B, √(B ln(m/(τβ)))} with m fixed in advance;
  the paper's own printing of the second term differs from what its n0
  and n1 give.
---
<!-- inactive-ok-file: THEORY-2462 CLAIM-1711 CLAIM-1736 — Proposed; the expected reading of this work and claims this reading bears on, named in the bearings -->

# NOTE-tmpqes1d: Dwork et al. — Generalization in adaptive data analysis and holdout reuse

## Contribution

The paper widens the earlier transfer from differential privacy to
generalization ([LIT-3528](../literature.d/LIT-3528.md)) from statistical queries to any output of an
adaptive analysis, adds a second route through the description length
of the outputs, and unifies the two under approximate max-information,
which composes adaptively. It applies them to reusing a holdout: two
mechanisms, Thresholdout and SparseValidate, through which an analyst
with full access to a training set may consult a holdout many times
without overfitting to it.

## Key insight

Overfitting to a dataset requires the analysis to have learned about
that dataset. Max-information measures how much the analysis's output
says about the data in the worst case, and any event that was unlikely
for a fixed analysis stays unlikely, up to a factor 2^k, when the
analysis was chosen from outputs carrying k bits of max-information. A
holdout consulted only through a mechanism that reveals little, as
Thresholdout reveals nothing but a bit while the training estimate
agrees with it, can therefore be reused until the revelations add up.

## Assumptions

- **Data.** The holdout S is n i.i.d. draws from P on a domain X,
  restricted to finite domains "for simplicity" (§2, p. 6). The general
  results (Theorems 13, 15, 17, 19) hold for any distribution over
  datasets; Theorem 20 and Thresholdout's guarantee need i.i.d. data.
- **Queries.** For Thresholdout, statistical queries φ: X → [0, 1]
  (§4.1); low-sensitivity functions need a modified algorithm (footnote
  2, p. 15). SparseValidate takes any Boolean function of the dataset.
- **The analyst.** Arbitrary and adaptive, with full access to the
  training set St, which may be any dataset, and access to S only
  through the mechanism.
- **Parameters fixed in advance.** Theorem 25 sets σ = τ/(96 ln(4m/β))
  and T = 3τ/4, so m, the number of queries, must be known before the
  first query, and m ≥ B.
- **Pure versus approximate privacy.** The max-information bounds from
  differential privacy "apply only to so-called pure differential privacy
  (the δ = 0 case)" (p. 4); the approximate-privacy route to Thresholdout
  goes through Nissim and Stemmer's theorem (Theorem 8), not through
  max-information.

## Key results

- **Theorem 13 (p. 10).** If I∞^β(S; A(S)) = k, then for any event O,
  P[(S, A(S)) ∈ O] ≤ 2^k · max_y P[(S, y) ∈ O] + β. With β = 0 this is
  the Supplementary Material's Theorem 2, which [THEORY-318](../theory.d/THEORY-318.md) re-derived.
- **Lemma 14 and Theorem 15 (pp. 10-11).** Approximate max-information
  composes adaptively: k's and β's add. Lemma 16: post-processing does
  not raise it.
- **Theorem 17 (p. 12).** An output in a finite set Y has
  I∞^β(A, n) ≤ log(|Y|/β), for every distribution over datasets.
- **Theorem 19 (p. 13).** ε-differential privacy gives
  I∞(A, n) ≤ log e · εn (the SM's Lemma 5, same proof by group privacy).
- **Theorem 20 (p. 13).** On i.i.d. data, ε-differential privacy gives
  I∞^β(S; A(S)) ≤ log e (ε²n/2 + ε√(n ln(2/β)/2)). Proof checked:
  McDiarmid on g(S) = ln(P[Y = y | S]/P[Y = y]), whose mean is at most 0
  by Jensen, then a peeling over shells t_i. It is the max-information
  form of the earlier paper's Theorem 11.
- **Theorem 6 and Corollary 7 (p. 7).** Stated from [LIT-3528](../literature.d/LIT-3528.md): for
  ε ≤ √(ln(1/β)/(2n)), P[S ∈ R(Y)] ≤ 3√β; so a τ/(cn)-private algorithm
  outputting a c-sensitive f has P[f(S) − Pⁿ[f] ≥ τ] ≤ 3 exp(−τ²/(c²n)),
  which for f = E_S[φ] is ε = τ and, two-sided, 6e^{−τ²n}.
- **Theorem 8 (p. 8).** Nissim and Stemmer's: for (ε, δ)-private A
  outputting φ: X → [0, 1] and n ≥ 2 ln(8/δ)/ε²,
  P[|P[φ] − E_S[φ]| ≥ 13ε] ≤ (2δ/ε) ln(2/ε). Stated, not proved here;
  the work is registered as [LIT-tmpd4z0u](../literature.d/LIT-tmpd4z0u.md).
- **Lemma 23 (p. 15).** Thresholdout is (2B/(σn), 0)-private and
  (√(32B ln(2/δ))/(σn), δ)-private. Proof checked: sparse vector with
  c = B and noise rate 2σ, plus the Laplace mechanism at σ, each
  sensitivity 1/n, composed.
- **Lemma 24 (p. 17).** Each query's holdout mean is within τ of its
  true mean with probability 1 − β if n ≥ n0 = max{2B/(στ), ln(6/β)/τ²}
  (by Corollary 7) or n ≥ n1 = 80√(B ln(1/(τβ)))/(τσ) "for sufficiently
  small β and τ" (by Theorem 8).
- **Theorem 25 (p. 17), Thresholdout's guarantee.** With T = 3τ/4 and
  σ = τ/(96 ln(4m/β)), and Z_i = |{j ≤ i : |P[φ_j] − E_St[φ_j]| > τ/2}|
  counting the queries so far whose training estimate is off by more
  than τ/2,
  "P [∃i ∈ [m], Z_i < B & |a_i − P[φ_i]| ≥ τ] ≤ β"
  whenever n ≥ min{n0(B, σ, τ/8, β/(2m)), n1(B, σ, τ/8, β/(2m))},
  printed as "O(ln(m/β)/τ²)·min{B, √(B ln(ln(m/β)/τ))}". Proof checked:
  error split at 7τ/8 and τ/8; Laplace tails on η, γ, ξ; Lemma 24 with a
  union bound over the m queries; each spent unit of budget implies a
  training-set error of at least τ/2, so Z_i < B keeps the budget unspent.
- **Theorem 27 (p. 19), SparseValidate.** If each query ψ_i fails on a
  fresh dataset with probability at most β_i, the adaptively chosen i-th
  query fails with probability at most ℓ_i β_i, ℓ_i = Σ_{j ≤ min(i−1, B)}
  C(i, j) ≤ m^B. Proof by Theorem 9's union bound over transcripts.
- **§5 (pp. 20-22), experiment.** With no relation between labels and
  data (n = 10,000, d = 10,000), "reusing a standard holdout results in
  reported accuracy of over 63% for k = 500 on both the training set and
  the holdout set" (p. 21), where no classifier can beat 50%;
  Thresholdout's reported and actual holdout accuracies stay near 50%.
  The implementation used T = 0.04, τ = 0.01 and Gaussian noise, values
  "lower than the values necessary for the proof (and which are not
  intended for direct application)" (p. 21).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Bounded approximate max-information bounds the probability of any bad event, composes and survives post-processing | strong | Theorem 13, Lemma 14, Theorem 15, Lemma 16, with proofs |
| C2 | Pure differential privacy and short description length each bound max-information | strong | Theorems 17, 19, 20, with proofs |
| C3 | Thresholdout's answers stay within τ before B training-set overfits, with probability 1 − β, on a holdout logarithmic in m for fixed B | strong | Theorem 25 with proof; the printed O-form of the bound is mistyped |
| C4 | Reusing a standard holdout overfits in practice, and Thresholdout prevents it | moderate | one synthetic experiment, with an implementation other than the analysed one |

## Concepts

- **Max-information.** I∞(X; Y) = D∞((X, Y) ‖ X × Y), the least k with
  P[X = x | Y = y] ≤ 2^k P[X = x] for all x, y (Definition 10).
- **β-approximate max-information.** The same with β of probability
  mass set aside (Definition 10); of an algorithm, its worst case over
  distributions on datasets (Definition 11).
- **Overfitting counter Z_i.** Not the number of times Thresholdout
  detected overfitting but the number of queries whose training estimate
  is in fact more than τ/2 from the true mean; the proof shows that each
  detection is such a query.

## Connections

It extends [LIT-3528](../literature.d/LIT-3528.md), whose transfer theorems for pure privacy (Theorem
6 here) and, through Nissim and Stemmer (2015), approximate privacy
(Theorem 8) carry Thresholdout's guarantee. Thresholdout is the sparse
vector algorithm of Dwork and Roth (2014), Algorithm 2. Blum and Hardt's
leaderboard (2015) is cited as built on the description-length route.
The Science paper ([LIT-964](../literature.d/LIT-964.md)) restates sections 2-5 for a general
audience; its Supplementary Material's Lemma 10 and Theorem 11 are Lemma
23 and Theorem 25 here, and it gives these proofs as "(19)".

## Bearing on the record

- **[QUESTION-196](../questions.d/QUESTION-196.md).** Theorem 25 is the theorem the question asks about,
  and its proof holds. The record's statement of it differs in three
  ways, filed as [CLAIM-tmpoc5ie](../claims.d/CLAIM-tmpoc5ie.md): the condition Z_i < B, which the
  question's title drops; m fixed in advance; and the bound's second
  term, which the record writes √(B ln(m/β))/τ, the Supplementary
  Material prints √(B ln(m/β)/τ), this paper prints √(B ln(ln(m/β)/τ)),
  and the paper's own n0 and n1 give √(B ln(m/(τβ))).
- **[THEORY-2462](../theory.d/THEORY-2462.md)**, the expected reading of this work: confirmed in
  every clause. Its promote_when is met.
- **[THEORY-318](../theory.d/THEORY-318.md).** Theorem 13 and Theorem 19 restate the two results it
  holds, with the same proofs; Theorem 20 is the sharper i.i.d. bound it
  does not hold.
- **[CLAIM-1736](../claims.d/CLAIM-1736.md).** The experiment in §5 is a direct instance of its
  thesis for statistical estimation: an unchanged, protected holdout,
  reused with exact answers, reports 63% accuracy for a classifier whose
  true accuracy is 50%. The step from there to evaluation channels in
  general is [ARG-tmpbkk2e](../arguments.d/ARG-tmpbkk2e.md).
- **[CLAIM-1711](../claims.d/CLAIM-1711.md)** uses Theorem 13 with β = 0; the approximate form adds
  β to the bad-event probability.
- Thresholdout as advice for tuning models is an instruction for
  machine-learning practice and belongs in the anthology; the theorems
  stay here.

## Limitations

- Constants are large and untuned: Theorem 25 needs about 1536·B·
  ln(4m/β)/τ² holdout points on its first branch. At τ = β = 0.05 that is more than
  a fresh holdout for every query would need until m passes about 10⁴
  for B = 1, 10⁵ for B = 10 and 10⁶ for B = 100
  ([CASE-tmp0g74f](../cases.d/CASE-tmp0g74f.md)).
- Lemma 24's constant 80 holds only for very small τβ (below about
  10⁻¹⁴); the O-form survives, the explicit constant does not for
  moderate m.
- The proof of Theorem 25 bounds the noise term by a maximum where a
  union is needed; the Laplace tails are far smaller than the proof
  uses, so the conclusion stands ([CASE-tmp0g74f](../cases.d/CASE-tmp0g74f.md)).
- The experiment ran an implementation other than the analysed one.
- Statistical queries in [0, 1] for Thresholdout; the guarantee is about
  the distribution the holdout was drawn from, so a holdout that
  misrepresents the target certifies the wrong distribution.

## Open questions

- Whether the B-dependence can be improved: the paper notes (§1.3) that
  efficient mechanisms cannot answer more than about n² adversarial
  queries, so the min{B, √B …} form may be near the limit for efficient
  algorithms.
