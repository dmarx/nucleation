---
status: Read
paper: LIT-tmp7ojyl
title: "Garg, Kleinberg and Peng, How Many Features Can a Language Model Store Under the Linear Representation Hypothesis?, read for what a linear readout costs in superposition and what it fixes of a feature's direction"
version: 2
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Read on 2026-12-18 by the filer, not a delegated reader, at the
    owner's "read and file LIT-tmp7ojyl". The source is the PDF the PMLR
    page links (raw.githubusercontent.com/mlresearch/v336, garg26a.pdf,
    19 pp.; the proceedings.mlr.press PDF address returned 404), read
    via pdftotext. Read in full: §§1–5, Appendix A (the proofs of Lemma
    5 and Propositions 9 and 11) and Appendix B (Theorem 12, Corollary
    13), every proof followed step by step. Figure 1 read from its text.
    Checked by script: Proposition 9's construction at m = 3000,
    d = 4000. Also checked: the ε-dependence hidden in Theorem 3's Ω_ε,
    and the hypothesis Theorem 12 needs for Alon's lemma. One related
    abstract fetched from arXiv (1206.5725, registered as LIT-tmpji07t).
    Every quotation below rechecked by script against the text. No email
    address sent to any service.
- version: 2
  date: '2026-12-18'
  note: >-
    Nelson, Nguyễn and Woodruff read the same day (LIT-tmpji07t,
    NOTE-tmp2jypd): the upper bound is theirs, from 2012, as their Lemma 2
    at incoherence ε/k; the lower bound is not in their paper.
date: '2026-12-18'
summary: >-
  Under both linear representation and linear readout, m features with
  k active need about k² log m dimensions: O_ε(k² log m) suffices,
  Ω_ε((k²/log k) log(m/k)) is necessary, against k log(m/k) for a
  nonlinear decoder. A ReLU-and-bias readout does no better on binary
  features. A feature's write and read vectors can differ as far as near
  orthogonality unless norms are bounded. The proofs hold, with two gaps
  in Theorem 12 that constants repair. The k² prices worst-case
  same-sign interference, which the paper does not separate from typical
  inputs.
---
<!-- inactive-ok-file: THEORY-tmpm2y48 THEORY-tmp4xfbc THEORY-tmpks2o4 — this reading's own filings and its sibling, filed Proposed or Deferred in the same pull request -->

# NOTE-tmp85pqj: Garg, Kleinberg and Peng, How Many Features Can a Language Model Store Under the Linear Representation Hypothesis?, read for what a linear readout costs in superposition and what it fixes of a feature's direction

## Contribution

The paper separates two claims usually run together as the linear
representation hypothesis. One is that features are represented linearly,
f = Az. The other is that each feature can be read back by a linear probe.
It then shows the two have different capacities: "we show a quantitative
gap in the answer to (*) depending on if the LRH states that features are
represented linearly or are also accessible linearly". With a linear
readout, k active features out of m need about k² log m dimensions. With
a nonlinear decoder, compressed sensing needs k log(m/k). Before it,
Toy Models of Superposition ([NOTE-278](NOTE-278.md)) had a lower bound of the second
kind, under a restricted isometry hypothesis, and no bound tied to the
readout.

## Key insight

A linear probe for feature i reads ⟨bᵢ, Σ zⱼaⱼ⟩. Every other active
feature adds its interference ⟨bᵢ, aⱼ⟩. The worst input lines up k of
those with one sign, so each must be below ε/k. Making m(m − 1) cross
pairings that small while every ⟨bᵢ, aᵢ⟩ stays near 1 is a question
about the rank of a near-identity matrix, and it costs about (k/ε)² log m
dimensions. What reading needs is that probes are nearly orthogonal to
the other features' writers, a pairing between vectors and covectors. It
does not need writers to be orthogonal to each other.

## Assumptions

- **Linear representation.** f(ℓ) = Σᵢ zᵢ(ℓ)aᵢ exactly, for a
  feature map z determined by the input alone. In the authors' words,
  features "can exist independently of any language model".
- **Sparsity and range.** Every input's z is k-sparse with entries
  in [−1, 1]. Features are signed, not nonnegative.
- **Uniform, worst-case recovery.** ‖BᵀAz − z‖∞ < ε for every
  k-sparse z in the box, with no distribution over inputs.
- **Range of the lower bound.** ε > √5·k^(3/2)/√m, which the authors
  call "not very consequential, since we are generally interested in the
  regime where k = O(log m)".

The title asks how many features a language model can store. The theorems
bound how many a d-dimensional linear code can carry under a linear
readout. Nothing in the paper measures a model.

## Key results

- **Theorem 1 (compressed sensing, cited).** d = O(k log(m/k))
  suffices with ℓ₁ minimization as the decoder.
- **Theorem 2 (upper bound).** d(m, k, ε) = O_ε(k² log m). The
  construction takes B = A, a random ±1/√d matrix that is ε/k-incoherent
  at d = O(k² log m/ε²). Proved in §2 with Lemma 5 (Appendix A).
- **Theorem 3 (lower bound).** For ε > √5·k^(3/2)/√m, d(m, k, ε) =
  Ω_ε((k²/log k) log(m/k)). Tracking ε through (15) gives order
  (k/ε)² log(m/k)/log(k/ε) (the filer's working). The proof has three
  steps:
  - Alon's lemma (2003, Theorem 9.3) bounds the rank of a matrix with
    unit diagonal and off-diagonal entries below ε′ by
    c log n/(ε′² log(1/ε′)).
  - Applied to every principal submatrix of BᵀA of size
    r = m/(4k + 1), it gives an interfering pair among any r features.
  - Turán's theorem turns that into a probe with 2k interferences above
    ε/k, k of them of one sign.
- **Proposition 9.** In the same O_ε,δ(k² log m), a feature's
  writer aᵢ and probe bᵢ can have |cos| < δ, while all writers, and all
  probes, are pairwise at cos > 1 − δ.
- **Proposition 11.** With every norm at most γ, cos(aᵢ, bᵢ) ≥
  (1 − ε)/γ², and the cross cosines are at most εγ²/(1 − ε) +
  √(1 − (1 − ε)²/γ⁴). As ε → 0 at γ = 1, one direction per feature,
  mutually orthogonal.
- **Theorem 12 and Corollary 13 (Appendix B).** For binary
  features, separating zᵢ = 1 from zᵢ = 0 by a threshold on BᵀAz needs
  Ω((k²/log k) log(m/k)) dimensions. A bias and any monotone activation
  reduce to a threshold, so they do not help asymptotically.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | A linear readout of k-sparse features needs d of order k² log m, up to log k | strong | Theorems 2 and 3, proofs read |
| C2 | A bias and a monotone activation do not lower it for binary features | strong, with two repairable gaps | Theorem 12, Corollary 13 |
| C3 | Representation and probe directions can differ almost arbitrarily | strong | Proposition 9, proof read, checked numerically |
| C4 | Bounded norms restore one direction per feature, orthogonal across features | strong | Proposition 11, proof read |
| C5 | "Linear representation does not imply linear accessibility" in a meaningful sense | moderate | C1 against Theorem 1; the gap is a factor near k, in the worst case only |
| C6 | Under the LRH a layer can store exponentially many features | strong as stated | Theorem 2 with k = O(log m) |

## Method

Two parts, an upper bound by construction and a lower bound by rank and
counting.

- **Upper bound.** An incoherent matrix serves as both writer and
  reader.
- **Lower bound, three steps.**
  1. **Diagonal near 1.** From z = eᵢ, each ⟨bᵢ, aᵢ⟩ ∈ 1 ± ε. From z =
     Σ_{j∈T} eⱼ with i ∉ T, each |⟨bᵢ, Σ_{j∈T} aⱼ⟩| < ε (eqs. 9, 10).
  2. **Rank to pairs.** rank(BᵀA) ≤ d. Corollary 8 rescales the rows
     of a matrix whose diagonal is at least γ, then applies Alon's lemma.
     Applied to submatrices, it says there is no independent set of size
     r in the graph of interfering pairs.
  3. **Pairs to a row.** Turán bounds that graph's edges from below,
     and pigeonhole puts 2k of them in one row.

## Concepts

- **Feature.** A function zᵢ from inputs to R, defined by the
  input, not by a model.
- **Representation vector aᵢ, probe vector bᵢ.** The columns of A
  and B. Feature i is "(ε, S)-linearly recovered" when
  |⟨bᵢ, f(ℓ)⟩ − zᵢ(ℓ)| < ε on S.
- **Interference.** ⟨bᵢ, aⱼ⟩ for i ≠ j: how much feature j's
  presence moves feature i's probe. It is positive or negative by its
  sign.
- **Linear compressed sensing.** The authors' name for recovery of
  sparse vectors from linear measurements by a linear decoder.
- **μ-incoherence.** Unit columns with every cross inner product
  below μ in absolute value.

## Connections

- **The sketching literature.** It holds the upper bound. Nelson,
  Nguyễn and Woodruff (2012), [LIT-tmpji07t](../literature.d/LIT-tmpji07t.md), read in [NOTE-tmp2jypd](NOTE-tmp2jypd.md),
  decode point query by the linear readout AᵀAx from any incoherent
  matrix. With incoherence ε/k that is Theorem 2, including B = A, and
  their Reed–Solomon matrices are explicit and smaller when log(k/ε) is
  large ([THEORY-tmpn5vn5](../theory.d/THEORY-tmpn5vn5.md)). The paper does not cite this line, and Lemma 5
  is presented as a standard result, for completeness. The lower bound
  is not in that paper.
- **Where the lower-bound tool comes from.** Alon's rank lemma is
  the one behind the Johnson–Lindenstrauss lower bound, as the paper
  says. In the record it sits behind Larsen and Nelson ([NOTE-925](NOTE-925.md),
  [THEORY-395](../theory.d/THEORY-395.md)) and Alon and Klartag ([NOTE-929](NOTE-929.md), [THEORY-393](../theory.d/THEORY-393.md), [THEORY-399](../theory.d/THEORY-399.md)).
- **The atomic-features paper.** It builds on this one.
  [LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md) cites it as [14] for f = Az and where it writes "We should
  also expect features to be accessible from a representation". Its
  Postulate 1 keeps
  the nonlinear (compressed-sensing) readout, adds nonnegativity and a
  lower restricted isometry property, and drops the linear readout that
  is this paper's subject.

## Bearing on the record

- **[QUESTION-120](../questions.d/QUESTION-120.md), the superposition thread.** It asks whether the
  toy model is limited by recovery or by incoherence. This paper's answer
  depends on the readout:
  - With a nonlinear decoder, recovery: k log(m/k).
  - With a linear readout, incoherence between probes and writers:
    about k² log m.
  - The proofs repeat the pattern [QUESTION-251](../questions.d/QUESTION-251.md) found for distances and
    sparse recovery. Sufficiency is concentration with a union bound over
    pairs (Lemma 5). Necessity is a different argument, rank and an
    extremal graph count.

  Filed as [THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md), bears_on [QUESTION-120](../questions.d/QUESTION-120.md), with a dated note on
  the question.
- **The toy model's own bound ([NOTE-278](NOTE-278.md)).** The filer's inference,
  not the paper's. Toy Models of Superposition proves Ω(k log(n/k)) for
  its ReLU(WᵀWx + b) readout, assuming the restricted isometry property.
  Its readout is linear, then a bias, then a monotone activation. If
  every k-sparse input in [0, 1]^n must be recovered to within ε < 1/2,
  its binary inputs are classified by the threshold 1/2. Corollary 13
  then gives Ω((k²/log k) log(n/k)), stronger by about a factor of k and
  with no RIP hypothesis, where m is above about 4k³. The bound covers
  the toy model's uniform-recovery regime only. Its trained models are
  judged by expected loss, which is the typical case.
- **[THEORY-393](../theory.d/THEORY-393.md), Alon and Klartag's bipartite embedding.** The
  filer's observation. d(m, k, ε) is at most the least rank of a matrix
  within ε/k of the m × m identity in every entry. Theorem 3's proof shows
  it is at least that rank's lower bound for the identity of size about
  m/4k, so the two agree up to about a log(k/ε) factor. That is Alon's
  quantity, and Alon and Klartag's Theorem 1.2 applied to the
  identity with tolerance ε/k gives O((k/ε)² log(2 + ε²m/k²)). That
  matches Theorem 2, with log m replaced by the smaller
  log(2 + ε²m/k²). Their write and read vectors are this paper's aᵢ and
  bᵢ. Their open Conjecture 2.4, bounded norms, is the regime where
  Proposition 11 forces the two together. Dated note on [THEORY-393](../theory.d/THEORY-393.md).
- **[THEORY-018](../theory.d/THEORY-018.md) and [CLAIM-148](../claims.d/CLAIM-148.md), the gauge.** The readout condition
  depends only on BᵀA, so A ↦ GA, B ↦ G⁻ᵀB for invertible G leaves the
  readout and its error unchanged. That is [THEORY-018](../theory.d/THEORY-018.md)'s γ ↦ Aγ,
  λ ↦ A⁻ᵀλ, read here with writers for embeddings and probes for
  unembeddings, and [CLAIM-148](../claims.d/CLAIM-148.md)'s gauge of a factorization. Proposition
  9's odd geometry is what that freedom permits. Proposition 11's
  alignment comes from a Euclidean norm bound. Like weight decay in
  [CLAIM-148](../claims.d/CLAIM-148.md), the bound narrows the freedom, and it picks the inner
  product in which the features count as orthogonal. Filed as
  [THEORY-tmp4xfbc](../theory.d/THEORY-tmp4xfbc.md), corroborates [CLAIM-148](../claims.d/CLAIM-148.md), with dated notes on [THEORY-018](../theory.d/THEORY-018.md)
  and [CLAIM-148](../claims.d/CLAIM-148.md).
- **[THEORY-tmpks2o4](../theory.d/THEORY-tmpks2o4.md) and [NOTE-tmpxv14p](NOTE-tmpxv14p.md).** They called Postulate 1
  this paper's formalization. That is corrected there: Postulate 1 shares
  this paper's linear representation but not its linear readout.

The paper carries no instruction for machine-learning practice.

## Assessment

The formal contribution is sound and cleanly argued, and the
representation/accessibility split is a useful vocabulary. Theorem 3's
proof is the paper's real work. Using Alon's lemma on every principal
submatrix, then Turán, is what keeps the dependence on k, and I found no
gap in it.

Three things keep it from being as large as its framing:

- **The gap is worst case.** The k² prices an adversary who lines up
  k same-sign interferences. With random supports and signs,
  interference adds like a random walk and a linear readout needs about
  k log m/ε². That is the filer's estimate, the same order as compressed
  sensing up to log(m/k) against log m. The paper does not say that its
  quantitative gap between linear and nonlinear accessibility is a gap
  in the worst case only.
- **The upper bound is not new.** It is Nelson, Nguyễn and
  Woodruff's Lemma 2 (2012), specialized ([NOTE-tmp2jypd](NOTE-tmp2jypd.md)). The lower
  bound is new.
- **The constructions are not models.** Proposition 9 shows what the
  hypothesis permits. Whether SAEs' differing encoder and decoder
  directions arise this way is not addressed.

## Limitations

- **No experiments.** Nothing in the paper places a trained model
  in this regime.
- **Worst-case inputs, exactly linear and exactly sparse codes.**
- **Theorem 12, two gaps:**
  - Its stated k < √m does not give Alon's precondition, which needs
    m above about 4k³.
  - Its contradiction is drawn for interference that raises the
    readout. Interference that lowers it needs a threshold of 2/k in
    place of 1/k.

  Both change constants only.
- **Typos in the proofs.** Eq. (32)'s first line reads cᵢ for cⱼ.
  Proposition 11's proof writes λ for γ and drops the sign of αⱼ. None
  of them changes a result.
- **A one-layer readout.** The authors say that "the next layer
  of a neural network (say with" d₂ neurons) has only d₂ probes, so more
  happens per layer than reading features. They also say that "it is
  unclear how linearly represented features emerge in non-linear neural
  networks".

## Open questions

- **Average-case capacity.** The linear-readout capacity for random
  k-sparse inputs. If it is k log m, the linear/nonlinear gap is a
  worst-case artefact.
- **Nonnegative features.** Same-sign interference is then the rule
  rather than the adversary's choice, but a bias can cancel its mean, as
  the toy model's does.
- **The k² log m form and prior bounds.** It is in the sketching
  literature ([NOTE-tmp2jypd](NOTE-tmp2jypd.md)). Whether log m can be brought down to the
  lower bound's log(m/k)/log(k/ε) is open. The Reed–Solomon form and
  Alon and Klartag's log(2 + ε²m/k²) each improve it in some regimes.
- **Richer readouts and nonlinear representations.** The authors
  name nonlinear representation with linear access, and two-layer
  readouts.
