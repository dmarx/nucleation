---
number: 2696
status: Proposed
formerly:
- THEORY-tmpxpx27
promote_when: >-
  An independent check of Theorem 13 of the paper (the equivalence
  between deterministic norm estimation and a subspace of small q-to-p
  norm ratio) and of its use of the cited Gelfand-width bound in
  Corollary 16. Not met by an experiment: no finite search can show that
  no smaller sketch exists.
title: 'Deterministic ℓ2-norm sketches need ε⁻² log(ε²n) rows'
short_label: "Norm-sketch row bound"
statement: >-
  A fixed linear sketch Ax with m rows, from which ‖x‖₂ can be estimated
  to within ε‖x‖₁ for every x ∈ R^n, exists exactly when A's kernel can be
  an (n − m)-dimensional subspace on which ‖v‖₂ ≤ ε‖v‖₁. By the
  Gelfand widths of the ℓ1 ball in ℓ2, for 1/ε² < n/2 that is m =
  Θ(ε⁻² log(ε²n)), both directions from one geometric quantity
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Proposed at the owner's "File both offers" (offer 1 of the
    curation entry of the reading of LIT-4349), from NOTE-2598.
    The filer read Theorem 13's proof (two short arguments and an
    ellipsoid-method decoder) and checked that the cited width bound,
    √((1 + log(n/m))/m) ≤ ε, is consistent at m of order
    ε⁻² log(ε²n). The width bound itself is cited, not proved, in the
    paper. The filer is not independent of the filing (ADR-068 step 8).
warrant: demonstrated
defeated_if: >-
  A gap in Theorem 13; or a fixed sketch with o(ε⁻² log(ε²n)) rows that
  estimates ‖x‖₂ within ε‖x‖₁ for every x, for 1/ε² < n/2; or a
  correction to the cited Gelfand-width bound.
tags:
- mathematics
- learning-theory
date: '2026-12-18'
source:
- LIT-4349
bears_on:
- QUESTION-251
summary: >-
  Nelson, Nguyễn and Woodruff (2012), [LIT-4349](../literature.d/LIT-4349.md), §5, read in
  [NOTE-2598](../notes.d/NOTE-2598.md). Theorem 13 is the equivalence. The kernel must not
  contain a vector whose q-norm exceeds ε times its p-norm, since 0 and
  that vector have the same sketch. Conversely, the decoder returns
  min{‖x‖_q + ε‖x‖_p : Ax = z}, a convex program. Corollary 16 plugs in
  the two-sided width bound of Garnaev–Gluskin and Foucart et al. The
  threshold has the log(ε²n)/ε² form of the record's JL lower bounds
  ([THEORY-395](THEORY-395.md), [THEORY-399](THEORY-399.md)). Here one geometric quantity gives both
  directions. The sharp edges:
  - the error is additive in ‖x‖₁, not multiplicative, and one norm is
    estimated rather than all pairwise distances kept;
  - how the width's upper estimate is proved is not in this paper.
---


# THEORY-2696: Deterministic ℓ2-norm sketches need ε⁻² log(ε²n) rows

## Source

Nelson, Nguyễn and Woodruff (2012), [LIT-4349](../literature.d/LIT-4349.md), §5 (Theorem 13,
Corollary 16), read in [NOTE-2598](../notes.d/NOTE-2598.md).

## What was actually shown

- **Theorem 13, proved, read here.** Take 1 ≤ p < q ≤ ∞, and let m be
  the least number for which some (n − m)-dimensional subspace S has
  sup_{v∈S} ‖v‖_q/‖v‖_p ≤ ε. Then there is an m-row A, with a decoder,
  that estimates ‖x‖_q to within ε‖x‖_p for every x, and no matrix with
  fewer rows can.
  - **Sufficiency.** Take ker A = S. Any two preimages of a sketch
    differ by a kernel vector, so their q-norms differ by at most
    ε(‖x‖_p + ‖y‖_p). The decoder returns the minimum of ‖x‖_q + ε‖x‖_p
    over the preimages, by the ellipsoid method with a stated separation
    oracle.
  - **Necessity.** If the kernel contains v with ‖v‖_q > ε‖v‖_p, then v
    and 0 share the sketch 0 but need different answers.
- **Corollary 16, from cited bounds.** For p = 1, q = 2, the least
  sup over codimension-m subspaces is Θ(√((1 + log(n/m))/m)) (Garnaev and
  Gluskin; Foucart, Pajor, Rauhut and Ullrich). Setting it to ε gives m =
  Θ(ε⁻² log(ε²n)), tight, for 1/ε² < n/2. A randomized A works for all x
  with high probability.

## What this does not say

- **A Johnson–Lindenstrauss lemma.** It estimates one norm per
  sketch, with error ε‖x‖₁. It does not keep pairwise distances, and the
  error is not relative. Its threshold has the same form as Larsen and
  Nelson's Ω(ε⁻² lg(ε²n)) ([THEORY-395](THEORY-395.md)) and Alon and Klartag's
  log(2 + ε²n)/ε² ([THEORY-399](THEORY-399.md)), but no reduction between the problems is
  given here.
- **That the threshold is not concentration.** Both directions go
  through the Gelfand width here. How the width's upper estimate is
  proved, and whether that proof is a random-subspace concentration
  argument, is in the cited papers, which the record has not read.
- **Anything about a randomized guarantee for each fixed x.** For
  that, the AMS sketch gives error ε‖x‖₂ with O(ε⁻² log(1/δ)) rows, as
  the paper notes.
