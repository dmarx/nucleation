---
number: 2660
status: Proposed
formerly:
- THEORY-tmpuj54i
promote_when: >-
  A second reading of the proofs of Theorems 14 and 15 and of Definition
  11 (the COLT version), by a reader other than this one, confirming that
  a lossless compression scheme of size k gives zero-error active learning
  with O(b(6k) log(1/(εδ))) queries and memory independent of ε and δ, for
  a realizable class whose queries are answered validly; or a later paper
  restating the theorem with those conditions.
title: 'Lossless sample compression gives zero-error active learning with queries logarithmic in the inverse error and memory independent of it, in a realizable setting with valid answers and no withdrawal'
short_label: "Lossless query memory"
statement: >-
  Hopkins, Kane, Lovett and Moshkovitz show that if every monochromatic
  sample, under every hypothesis and every valid response to all queries
  on it, contains a subset of size at most k whose queries infer exactly
  the labels the whole sample's queries infer, then a learner that keeps
  only such a subset, merging each round's sample into it, learns with no
  errors and coverage 1 − ε using O(b(6k) log(1/(εδ))) queries, the same
  as without a memory bound, and O(B(7k)) memory, independent of ε and δ;
  the setting is realizable, the oracle returns only valid answers, and
  the merge keeps at least what each round inferred, which is all the
  proof needs
version: 1
warrant: demonstrated
defeated_if: >-
  An error in the proof of Theorem 15 or Theorem 14: a class with a
  lossless compression scheme of size k that no learner keeping O(B(7k))
  bits learns reliably with the stated queries; or a reading of the text
  showing that Definition 11 or Theorem 15 is stated for a non-realizable
  setting or for answers that may be wrong.
tags:
- learning-theory
- information-theory
date: '2026-12-11'
source:
- LIT-4007
bears_on:
- QUESTION-611
summary: >-
  Hopkins, Kane, Lovett and Moshkovitz (COLT 2021), [LIT-4007](../literature.d/LIT-4007.md), read in
  [NOTE-2561](../notes.d/NOTE-2561.md): Definition 11, Algorithm 1 and Theorems 14 and 15 with
  their proofs, and Appendix C. It confirms A2's account of the paper
  in the exchange "Paper Neighborhood Overview" on the definition, the
  assumptions and the open problem, and corrects it on one point: the
  compressed memory is proved to keep the union of what each round
  inferred, not the inference region of the whole history.
---

<!-- pattern-ok-file: retired-citations CLAIM-1977, CLAIM-2002, ARG-329 — Proposed, Rejected or new; filed by the lead's run of 2026-12-11, or named as what the reading checks -->

# THEORY-2660: Lossless sample compression gives zero-error active learning with queries logarithmic in the inverse error and memory independent of it, in a realizable setting with valid answers and no withdrawal

## Source

Hopkins, Kane, Lovett and Moshkovitz (COLT 2021), [LIT-4007](../literature.d/LIT-4007.md), read in
[NOTE-2561](../notes.d/NOTE-2561.md) in the PMLR and arXiv v1 copies.

## What was actually shown

Definition 11 asks, for every h, every monochromatic S and every valid
q(S), for some W ⊆ S with |W| ≤ k and IR(q(S)) = IR(q(S)|W). Algorithm 1
samples 6k uninferred points a round, queries them with the stored set,
compresses, and drops the rest with their answers. Theorem 14 (perfect
compression, no memory bound) and Theorem 15 (lossless compression)
give the same query bound, O(b(6k) log(1/(εδ))); Theorem 15 adds memory
O(B(7k)) and compression time. The proof composes compression through
IR(q(S)) ∪ IR(q(S′)) ⊆ IR(q(S ∪ S′)), so the memory after round i infers
at least every label any single round's sample inferred, which is what
the coverage argument needs. Reliability is the RPU condition: wherever
the learner answers, it answers h(x). It holds because every answer the
adversary returns is valid under h (§2.3), in the realizable setting
(Appendix C.2).

The paper could have come out otherwise at the compression step: a
monochromatic sample whose inferences need more than k of its points
would have no scheme of size k, and the examples show that for
rectangles, trees and planar halfspaces the needed size does not grow.

## What this does not say

- Not that the memory keeps the inference region of everything the
  learner has seen: the proof keeps the union of each round's own
  inferences, and with enriched queries the definition does not give
  more ([CLAIM-2002](../claims.d/CLAIM-2002.md)).
- Not that any answer can be withdrawn: dropped points go with their
  answers, and a wrong answer is outside the model.
- Not that memory and queries trade: the bounded-memory query bound is
  the unbounded one ([ARG-329](../arguments.d/ARG-329.md), on [CLAIM-1977](../claims.d/CLAIM-1977.md)).
- Not that finite inference dimension suffices for bounded memory: open
  (Appendix C.1).
- No lower bound on memory, samples or time.
