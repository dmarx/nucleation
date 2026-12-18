---
status: Proposed
promote_when: >-
  An independent check of Lemma 2 and of the incoherence of the code
  constructions in §2 (random, Gilbert–Varshamov and Reed–Solomon), or a
  second published statement of the same bounds. Not met by an
  experiment, which could only exhibit a matrix and not the bound.
title: 'Incoherent matrices give a linear point-query readout'
statement: >-
  If the columns of A ∈ R^(m×n) have unit norm and pairwise inner products
  at most ε in absolute value, then the linear readout x′ = AᵀAx gets
  every coordinate of every x ∈ R^n within ε‖x₋ᵢ‖₁. Such matrices exist with
  m = O(ε⁻² min{log n, (log n/(log log n + log(1/ε)))²}), the second
  explicitly from Reed–Solomon codes. Alon's lower bound for incoherent
  matrices, Ω(ε⁻² log n/log(1/ε)), limits this route. With ε/k in place
  of ε it is a linear readout of every k-sparse input in [−1, 1]^n to
  within ε, the upper bound Garg, Kleinberg and Peng proved in 2026
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Proposed from NOTE-tmp2jypd. The filer read the proofs.
    Lemma 2 is one line. The Reed–Solomon incoherence is (t − Δ)/t ≤ d/t
    ≤ ε. The filer is not independent of the filing (ADR-068 step 8). The
    specialization to k-sparse inputs, and the numeric comparison with
    LIT-tmp7ojyl's bounds, are the filer's.
warrant: demonstrated
defeated_if: >-
  A gap in Lemma 2 or in the incoherence of the stated constructions at
  the stated m; or an incoherent matrix with fewer rows than Alon's lower
  bound allows.
tags:
- mathematics
- learning-theory
date: '2026-12-18'
source:
- LIT-tmpji07t
summary: >-
  Nelson, Nguyễn and Woodruff (2012; APPROX 2012, Linear Algebra and its
  Applications 2014), [LIT-tmpji07t](../literature.d/LIT-tmpji07t.md), read in [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md), §2. The
  guarantee holds for every input at once with one fixed matrix. Their
  readout is linear, which the abstract does not say. Specialized by the
  filer, it is [THEORY-tmpm2y48](THEORY-tmpm2y48.md)'s upper bound and construction, six years
  earlier. The Reed–Solomon form beats k² log m when log(k/ε) exceeds
  about √(log m). Up to constants, at m = 2^20, k = 16, ε = 0.1, it sits
  within a factor of about 1.5 of that theory's lower bound, where
  k² log m sits within about 6. The sharp edge: an ε‖x‖₁ guarantee is a
  for-all-inputs guarantee. The paper notes that a guarantee for each
  fixed input, with a random sketch, needs only O(ε⁻¹ log n) rows
  (CountMin).
---

# THEORY-tmpn5vn5: Incoherent matrices give a linear point-query readout

## Source

Nelson, Nguyễn and Woodruff (2012), "On Deterministic Sketching and
Streaming for Sparse Recovery and Norm Estimation", arXiv 1206.5725;
APPROX 2012 and Linear Algebra and its Applications 441 (2014).
[LIT-tmpji07t](../literature.d/LIT-tmpji07t.md), read in [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md).

## What was actually shown

- **Equivalence (Theorem 1), proved, read here.** Point query, with
  ‖x − x′‖∞ ≤ ε‖x‖₁, and inner-product estimation, with error
  ε‖x‖₁‖y‖₁, are equivalent up to a constant factor in ε.
- **Incoherence suffices (Lemma 2), proved, read here.** Out(Ax) =
  AᵀAx gives x′ᵢ = Σⱼ⟨Aᵢ, Aⱼ⟩xⱼ = xᵢ ± ε‖x₋ᵢ‖₁. That is a linear
  readout with the writer as its own probe.
- **Constructions (§2 and Figure 1), proved or cited, read here.** All
  give point query at these sizes:
  - **Random.** Random ±1/√m matrices or Johnson–Lindenstrauss
    matrices, m = O(ε⁻² log n).
  - **Random codes.** By the Gilbert–Varshamov bound, also
    O(ε⁻² log n).
  - **Reed–Solomon codes, explicit and deterministic.** m =
    O(ε⁻²(log n/(log log n + log(1/ε)))²). Degree-d polynomials over F_q
    with q = t agree on at most d points, so cross inner products are at
    most d/t ≤ ε.

  This improves the earlier Chinese-remainder construction of Ganguly
  and Majumder (2007) in every regime.
- **Lower bounds, cited and proved.**
  - **Cited: Alon (2009).** Any incoherent matrix has m =
    Ω(ε⁻² log n/log(1/ε)).
  - **Proved (Theorem 8).** Point query with any decoder and the
    k-tail guarantee needs m = Ω(k log(n/k)/log k + ε⁻² + ε⁻¹ log n). The
    proof is a volume argument plus a result of Gluskin and Ganguly for
    the ε⁻² term.
  - The gap between ε⁻² and ε⁻² log n for point query with any decoder
    was open in 2012.
- **The specialization (the filer's).** For z ∈ [−1, 1]^n with at
  most k nonzeros, ‖z₋ᵢ‖₁ ≤ k − 1. Incoherence ε/k therefore gives
  ‖AᵀAz − z‖∞ < ε, at m = O(k² log n/ε²) or the Reed–Solomon size with
  ε/k. That is Theorem 2 of Garg, Kleinberg and Peng ([LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md),
  [THEORY-tmpm2y48](THEORY-tmpm2y48.md)), including its construction, B = A incoherent.

## What this does not say

- **The 2026 lower bound.** Alon's bound covers B = A with every
  off-diagonal entry small. Garg, Kleinberg and Peng require only that
  sums of k entries be small. That is a weaker hypothesis, with A ≠ B
  allowed, and reaching a contradiction from it takes their Turán step.
  That step is not here.
- **Anything about typical inputs.** The guarantee is for every input
  at once. The paper's contrast is with randomized sketches that succeed
  for each fixed input with high probability, which need O(ε⁻¹ log n)
  rows for point query (CountMin, optimal). That is a factor of ε, or k
  at ε/k, against the deterministic order. It is the same gap as
  [CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md)'s, but the randomness there is in the input's signs,
  with A fixed.
- **That bounded k matters to the sketch.** Point query is stated for
  every x ∈ R^n with error proportional to ‖x‖₁. Sparsity enters only
  through the specialization above, or the tail guarantees of Theorem 5.
