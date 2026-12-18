---
status: Read
paper: LIT-tmpji07t
title: "Nelson, Nguyễn and Woodruff, On Deterministic Sketching and Streaming for Sparse Recovery and Norm Estimation, read for whether the linear-readout capacity bound of Garg, Kleinberg and Peng was already known"
version: 2
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Read on 2026-12-18 by the filer, not a delegated reader, at the
    owner's "read and file LIT-tmpji07t". The source is the arXiv PDF,
    1206.5725v1 of 25 June 2012, the only version, 16 pp., read via
    pdftotext. Read in full: §§1–5, every proof followed (Theorem 1,
    Lemma 2, the code constructions, Theorems 5, 7, 8, 10, 12, 13,
    Lemma 14, Corollary 16). Figure 1 read from its text. Checked by
    script: the Reed–Solomon bound against Garg, Kleinberg and Peng's
    bounds at four (m, k, ε), constants ignored. Venue from Crossref
    (title query, no email address sent). Every quotation below
    rechecked by script against the text.
- version: 2
  date: '2026-12-18'
  note: >-
    The owner’s "File both offers": the QUESTION-251 bullet updated from
    offered to filed (THEORY-tmpxpx27); CountMin and CountSketch
    registered Deferred (LIT-tmpojmvx, LIT-tmp9sjo3).
date: '2026-12-18'
summary: >-
  Deterministic linear sketches that work for every input at once. Any
  incoherent matrix solves ℓ∞/ℓ1 point query with the linear readout AᵀAx,
  in O(ε⁻² log n) rows, or explicitly from Reed–Solomon codes in
  O(ε⁻²(log n/(log log n + log(1/ε)))²). With ε/k for ε this is, construction
  and all, the upper bound Garg, Kleinberg and Peng (COLT 2026) proved
  without citing it. Their lower bound is new relative to this paper. Also
  lower bounds for point query and ℓ1/ℓ1 recovery, and a tight Θ(ε⁻²
  log(ε²n)) for ℓ2-norm estimation from Gelfand widths.
---
<!-- inactive-ok-file: THEORY-tmpxpx27 THEORY-tmpn5vn5 THEORY-tmpm2y48 CLAIM-tmpn07if — Proposed and new; this reading's filing and the entries of the same pull request it bears on -->

# NOTE-tmp2jypd: Nelson, Nguyễn and Woodruff, On Deterministic Sketching and Streaming for Sparse Recovery and Norm Estimation, read for whether the linear-readout capacity bound of Garg, Kleinberg and Peng was already known

## Contribution

The paper studies deterministic linear sketches: one matrix A, and one
recovery procedure that works for every input at the same time. It does
this for point query (ℓ∞/ℓ1 recovery), inner-product estimation, ℓ1/ℓ1
sparse recovery and ℓ2-norm estimation. Its new results:

- point query and inner product are equivalent;
- any incoherent matrix solves both;
- an explicit Reed–Solomon construction that beats the earlier
  Chinese-remainder one in every regime;
- lower bounds for ℓ1/ℓ1 recovery;
- a tight bound for norm estimation.

The authors describe the observation "that the more general class of
incoherent matrices suffices" as novel, the code case having been implicit
in earlier work.

## Key insight

For point query the probe is the writer. Reading coordinate i as
⟨Aᵢ, Ax⟩ picks up xᵢ plus each other coordinate times its column's
overlap with column i. If every overlap is at most ε, the error is at
most ε times the ℓ1 mass of the rest. So a good sketch is a good
incoherent matrix, and every source of those serves: JL matrices,
almost-pairwise-independent spaces, error-correcting codes.

## Assumptions

- **Deterministic, for all inputs.** One fixed (A, Out) for every
  x ∈ R^n. The authors contrast it with "the guarantee that the algorithm
  succeeds given Ax with high probability for some fixed input x".
- **Additive error in ℓ1.** The error is ε‖x‖₁, or ε‖x_tail(k)‖₁. A
  relative error is impossible with m < n, since A has a kernel.
- **Point query error ε < 1/2.** There are no sparsity assumptions;
  sparsity enters through tail guarantees.

## Key results

- **Theorem 1.** Point query and inner product are equivalent up to
  ε → 12ε.
- **Lemma 2.** "We define Out(Ax) = AT Ax", which gives
  |x′ᵢ − xᵢ| ≤ ε‖x₋ᵢ‖₁ for any incoherent A.
- **Constructions (Figure 1).** Each gives point query at the stated
  m:
  - random ±1/√m matrices, O(ε⁻² log n), found in poly(n) time;
  - sparse JL or a GV code, O(ε⁻² log n);
  - Reed–Solomon, O(ε⁻²(log n/(log log n + log(1/ε)))²), explicit;
  - FFT-based JL, O(ε⁻² log n) with fast multiplication.
- **Theorem 5 and Corollary 6.** Stacking a k-RIP matrix with an
  incoherent one gives the tail guarantee ε‖x_tail(1/ε²)‖₁ at
  m = O(ε⁻² log n). The decoder is then nonlinear (ℓ₁ minimization).
- **Theorem 8.** Point query with the k-tail guarantee and any
  decoder needs Ω(k log(n/k)/log k + ε⁻² + ε⁻¹ log n).
- **Theorems 10 and 12.** ℓ1/ℓ1 recovery with the k-tail guarantee
  needs m ≥ min{n/2, k/(16ε²)} and Ω((k/ε) log(εn/k)). The first is by a
  random vector in the kernel. The second is by deterministic one-way
  communication complexity of equality.
- **Theorem 13 and Corollary 16.** Estimating ‖x‖_q to within ε‖x‖_p
  needs exactly the codimension at which a subspace has ‖v‖_q ≤ ε‖v‖_p.
  For p = 1, q = 2 that is Θ(ε⁻² log(ε²n)), from the Gelfand widths of
  Garnaev–Gluskin and Foucart et al.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Incoherent matrices solve point query with a linear readout | strong | Lemma 2, one line |
| C2 | Explicit point-query sketches with O(ε⁻²(log n/(log log n + log(1/ε)))²) rows | strong | Reed–Solomon construction |
| C3 | Point query and inner product are equivalent | strong | Theorem 1 |
| C4 | ℓ1/ℓ1 recovery needs Ω(k/ε² + (k/ε) log(εn/k)) deterministically | strong | Theorems 10 and 12 |
| C5 | Deterministic ℓ2-norm estimation needs Θ(ε⁻² log(ε²n)) | strong | Theorem 13 with cited Gelfand widths |

## Concepts

- **Point query (ℓ∞/ℓ1 recovery).** Recover every coordinate within
  ε‖x‖₁ from Ax.
- **Incoherent matrix.** Unit columns with every pairwise inner
  product at most ε in size. This is the paper's ε, not ε/k.
- **k-tail guarantee.** The error is measured against ‖x_tail(k)‖₁,
  the mass outside the k largest coordinates.
- **Deterministic sketch.** Correct for every x. The authors motivate
  it by adaptive queries, where later inputs can depend on A.

## Connections

- **Garg, Kleinberg and Peng ([LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md), [NOTE-tmp85pqj](NOTE-tmp85pqj.md),
  [THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md)).** Restricting to k-sparse z ∈ [−1, 1]^n gives
  ‖z₋ᵢ‖₁ ≤ k − 1. Lemma 2 at incoherence ε/k is then their Theorem 2,
  including the choice B = A, and the Reed–Solomon row of Figure 1 is a
  better explicit bound when log(k/ε) is large. They do not cite this
  paper, and they introduce "what could be called linear compressed
  sensing" as a new regime. Their lower bound is not here. Alon's bound
  for incoherent matrices, which this paper cites, needs every entry of
  AᵀA small. Their theorem needs only sums of k entries small, and allows
  B ≠ A.
- **Alon.** This paper cites Alon (2009), "Perturbed identity
  matrices have high rank". Garg, Kleinberg and Peng cite Alon (2003),
  Theorem 9.3, for what is used as the same rank bound.
- **The record's JL and sparse-recovery line ([QUESTION-120](../questions.d/QUESTION-120.md),
  [QUESTION-251](../questions.d/QUESTION-251.md)).** Corollary 16's Θ(ε⁻² log(ε²n)) for norm estimation
  has the form of Larsen and Nelson's JL lower bound ([THEORY-395](../theory.d/THEORY-395.md)) and of
  Alon and Klartag's log(2 + ε²n)/ε² ([THEORY-399](../theory.d/THEORY-399.md), [THEORY-393](../theory.d/THEORY-393.md)). Here both
  directions come from Gelfand widths, the tool [THEORY-390](../theory.d/THEORY-390.md) records for
  the necessity of k log(N/k). Nelson is a coauthor of both this paper
  and Larsen and Nelson.

## Bearing on the record

- **[THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md).** Its upper bound and construction are this
  paper's Lemma 2, specialized. Dated note there, and filed as
  [THEORY-tmpn5vn5](../theory.d/THEORY-tmpn5vn5.md).
- **[NOTE-tmp85pqj](NOTE-tmp85pqj.md).** Its Assessment called the upper bound "probably
  not new". It is not new. Updated there.
- **[CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md).** Sketching already holds the analogous split.
  For each fixed input, a random sketch does point query in O(ε⁻¹ log n)
  rows (CountMin, optimal). For every input at once, the order is ε⁻²
  up to logs. At ε/k that is k against k², the gap the claim describes.
  The randomness differs: in the sketch, not in the input's signs. So
  this is an analogue, not evidence. Dated note on the claim.
- **[LEAD-tmppd6yi](../leads.d/LEAD-tmppd6yi.md).** The randomized point-query literature (CountMin,
  CountSketch) is where a typical-case readout bound may already be.
  Added to the lead's plan.
- **[QUESTION-251](../questions.d/QUESTION-251.md).** Corollary 16 is a further threshold of the
  log(ε²n)/ε² form, with both directions from Gelfand widths. Filed at the
  owner's go-ahead as [THEORY-tmpxpx27](../theory.d/THEORY-tmpxpx27.md), bears_on [QUESTION-251](../questions.d/QUESTION-251.md), with a
  dated note there.

No instruction for machine-learning practice.

## Assessment

This paper settles the question it was registered for. The 2026 upper
bound was known in 2012 in a stronger form: for every input, with an
explicit and sometimes smaller construction. Garg, Kleinberg and Peng's
genuine contribution is the lower bound. Two features of it go beyond
Alon's bound for incoherent matrices:

- it allows separate writers and probes;
- it asks only that k-sparse inputs be read, which needs the
  submatrix-and-Turán argument.

So their framing, a new regime of "linear compressed sensing", overstates
the novelty of half their result. The other half stands.

## Limitations

- **Gaps in its own bounds.** Point query has a gap between ε⁻²
  (lower, any decoder) and ε⁻² log n (upper). ℓ1/ℓ1 recovery has a gap
  between k/ε² + (k/ε) log(εn/k) and k log(n/k)/ε².
- **Randomized constructions.** The k-RIP constructions used for the
  tail guarantees are Monte Carlo. Only the incoherent-matrix route is
  fully explicit.
- **Nothing about learned representations.** The paper is about
  streaming and sketching; the connection to features in models is the
  filer's.

## Open questions

- **Point query with any decoder.** Whether Θ(ε⁻²) or Θ(ε⁻² log n)
  rows, deterministically.
- **The k-sparse box with a linear readout.** Whether the Reed–Solomon
  form, with log(k/ε) in the denominator, can be brought down to the
  Garg–Kleinberg–Peng lower bound (k/ε)² log(m/k)/log(k/ε).
