---
status: Read
paper: LIT-4007
title: 'Hopkins, Kane, Lovett and Moshkovitz — a constant-size subset that keeps every label its sample infers gives zero-error active learning in constant memory with logarithmic queries, for a realizable target and valid answers'
version: 1
history:
- version: 1
  date: '2026-12-11'
  note: >-
    Read by the lead worker of the lead to read Hopkins, Kane, Lovett and
    Moshkovitz on bounded-memory active learning. Copies: the COLT 2021
    proceedings PDF, PMLR 134,
    https://proceedings.mlr.press/v134/hopkins21a/hopkins21a.pdf, and
    arXiv 2102.05047v1, both fetched 2026-12-11 with no obstacle (the
    arXiv copy is CC BY). Theorem and section numbers here are the PMLR
    version's, the one the exchange cited; the arXiv v1 numbers its
    formal results 3.1 to 4.7 and has no appendices. Read in full in
    arXiv v1: §§1-5, with every proof. Read in PMLR: §§2-3, Appendix A
    (Definitions 11 and 12, Theorems 13-15 and their proofs), Appendix B's
    statements and Appendix C. Skipped: the related work beyond §4.1's
    first paragraph and the references. No email address was sent to any
    service.
date: '2026-12-11'
summary: >-
  A lossless compression scheme of size k keeps, for every hypothesis,
  every monochromatic sample S and every valid response to all queries on
  S, a subset W of S, |W| ≤ k, whose queries infer exactly the labels S's
  queries infer (Definition 11). Theorem 15: a class with one is actively
  RPU-learnable with O(b(6k) log(1/(εδ))) queries and O(B(7k)) memory,
  the same query bound Theorem 14 gives without a memory bound. The
  setting is realizable, with the adversary choosing among valid answers;
  nothing kept lets an answer be withdrawn. Rectangles, decision trees and
  planar halfspaces have small schemes under natural enriched queries.
---

<!-- inactive-ok-file: THEORY-tmpt4h53 CLAIM-tmprfmk0 ARG-tmptehwg CLAIM-1977 CLAIM-1978 — Proposed, Rejected or new; filed by the lead's run of 2026-12-11, or named as what the reading checks -->

# NOTE-tmp3hao7: Hopkins, Kane, Lovett and Moshkovitz — a constant-size subset that keeps every label its sample infers gives zero-error active learning in constant memory with logarithmic queries, for a realizable target and valid answers

## Contribution

A streaming model of active learning with enriched queries in which the
learner may query only the points it has stored, and a combinatorial
parameter, lossless sample compression, sufficient for zero-error
(RPU) active learning with query complexity logarithmic in 1/ε and
memory independent of ε and δ. Three classes get small, efficiently
computable schemes: axis-aligned rectangles with an "odd-one-out" query,
decision trees with a "same-leaf" query, and planar halfspaces with
comparisons.

## Key results

- **The model** (§2.5). Two tapes, a query tape of stored points and a
  work tape of bits (mostly query answers), and two counters; "we do not
  measure the memory usage of the counter". The learner may sample a
  point onto the query tape, remove one, query stored points, or write
  and erase bits. Bounded memory means the tapes "never exceed some
  constant M(X, H) length independent of the learning parameters ε and
  δ".
- **Answers are always valid** (§2.3). Each query is an oracle
  O : H × X^k → P([r]) \ {∅}, the set of valid answers under h; "when the
  learner queries T the adversary sends back a valid response from
  O(h, T)". The adversary chooses among correct answers; it never gives a
  wrong one.
- **Lossless compression** (Definition 11, Appendix A): "for all
  classifiers h ∈ H, monochromatic subsets S ⊂ X, and any q(S) ∈ Qh(S)
  there exists W = W(q(S)) ⊆ S of size at most k such that:
  IR(q(S)) = IR(q(S)|W)." W is any subset of size at most k, not the
  least one. The informal Definition 2 (§3.1) omits "monochromatic"; the
  formal one "weakens the parameter to hold only over monochromatic
  subsets". The perfect compression scheme (Definition 12) asks only that
  T's queries infer the labels of S itself.
- **The algorithm** (Algorithm 1, §3.1). Each round samples 6k
  uninferred points by rejection, makes "all queries on Si ∪ Ci",
  compresses to Ci+1 = W(q(Si ∪ Ci)), and "Remove[s] all points in (and
  queries on) (Si ∪ Ci) \ Ci+1 from memory". The uninferred region need
  not be stored; membership is checked online.
- **How compression composes** (proof of Theorem 15). Only through "since
  restrictions have strictly less information (that is for all
  S, S′ ⊆ X ..., IR(q(S)) ∪ IR(q(S′)) ⊆ IR(q(S ∪ S′))", giving by
  induction that ⋃_{j ≤ i} IR(q(Sj)) ⊆ IR(q(Ci)). "the coverage
  guarantees of Theorem 14 at a given step i rely only on this left-hand
  union". The proof needs the memory to keep the union of what each
  round inferred alone, not what all rounds' points would infer jointly.
- **Theorem 15**: queries q(ε, δ) ≤ O(b(6k) log(1/(εδ))), memory
  M(X, H) ≤ O(B(7k)), time
  O((t(7k) + TC(7k) + k TIR(k) log(k/(εδ))/ε) log(1/(εδ))), where b(n)
  is the queries needed to infer all answers on n points, B(n) the bits
  to write them down, and TC the compression time. The unlabelled sample
  count is Algorithm 1's cap T2, of order k/ε up to logarithmic factors
  (the extracted text garbles its exponent); Theorem 14's proof stops at
  O(k log(k/(εδ)) log(1/(εδ))/ε) points.
- **Bounded memory costs no queries.** Theorem 14 (perfect compression,
  memory unbounded) gives the same query bound, O(b(6k) log(1/(εδ)));
  without compression its strategy "would require O(B(6k) log(1/(εδ)))
  memory from the buildup across rounds" (proof of Theorem 15). The price
  of the memory bound is the compression time TC(7k); inference time
  falls, from TIR(60k log(1/(εδ))) to TIR(k). The query bound is
  "information-theoretically optimal for most non-trivial concept
  classes" (§3.1): Ω(log(1/ε)) for poly(1/ε) Ω(ε)-separated concepts.
- **Examples** (Appendix B): rectangles, a scheme of size 2d under the
  odd-one-out query (Proposition 16; the informal Proposition 4 in §3.2
  says 4d); size-s decision trees, 2ds under same-leaf queries and a
  restricted inference rule (Proposition 18); planar halfspaces, size 5
  under comparisons (Proposition 21).
- **Open** (Appendix C.1). Kane et al. (2017) show inference dimension
  necessary; "Closing the gap between these two conditions remains an
  open problem—it is currently unknown whether inference dimension is
  sufficient or lossless sample compression is necessary." Over finite X
  the two "are equivalent up to a factor of log(|X|)".
- **Noise** (Appendix C.2): "In this work we study only realizable case
  learning." Bounded-memory learners "even for simple noise and query
  regimes such as random classification noise with comparisons" are
  left open.

## Assumptions

Realizability; answers valid under the true hypothesis, chosen
adversarially among the valid ones; samples i.i.d. from an adversarial
distribution; memory counted in stored points and bits, the counters
free; a non-uniform transition function that may read the counters.

## Concepts

Lossless compression scheme (LCS); perfect compression scheme (PCS);
inference region I(q(S)) and coverage; inference rule R; RPU learning;
query tape and work tape; odd-one-out, same-leaf and comparison queries.

## Bearing on the record

- **[QUESTION-611](../questions.d/QUESTION-611.md).** A2's two assumptions are the paper's: realizability
  (Appendix C.2) and valid answers (§2.3). Nothing kept lets a
  conclusion be withdrawn: dropped points go with their answers, and the
  reliability guarantee is conditional on every answer being valid. The
  question's gap stands.
- **[CLAIM-1427](../claims.d/CLAIM-1427.md).** Definition 11 quantifies over every hypothesis, sample
  and valid response, not only the stream the learner sees; but it is a
  property of one set, not of insertion sequences, and the paper
  composes it only through the union containment above. With label
  queries alone it does imply exactness under insertions; with enriched
  queries it does not ([CLAIM-tmprfmk0](../claims.d/CLAIM-tmprfmk0.md), the assistant's derivation and
  check).
- **[CLAIM-1977](../claims.d/CLAIM-1977.md).** Theorem 15 is a corner point for queries and memory:
  the memory bound costs nothing in queries ([ARG-tmptehwg](../arguments.d/ARG-tmptehwg.md)).
- **[CLAIM-1978](../claims.d/CLAIM-1978.md).** The paper considers insertions only, never a deletion;
  its rectangle scheme for positives keeps the extreme point in each
  coordinate direction, the d-dimensional form of the insertion-only end
  of [CLAIM-1978](../claims.d/CLAIM-1978.md)'s hierarchy (one extreme point per direction, here the
  "maximum and minimal value at every coordinate"). Background, no
  relation.
- **[QUESTION-110](../questions.d/QUESTION-110.md).** The query set Q is a parameter of every notion here,
  as of inference dimension ([THEORY-tmpt4h53](../theory.d/THEORY-tmpt4h53.md)).

## Limitations

- No lower bound on memory, samples or time; the only optimality claim
  is for queries.
- The proof of Theorem 15 uses only the union containment, so the scheme
  as used is weaker than "keeps the whole history's inference region",
  which A2 reads it as; the paper does not claim the stronger property.
- PMLR's informal Proposition 4 (4d) and formal Proposition 16 (2d)
  disagree on the rectangle scheme's size; the arXiv v1 has 2d
  throughout.
- The informal Definition 2 drops "monochromatic"; the theorems use the
  formal one.
