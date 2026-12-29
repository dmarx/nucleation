---
number: 2002
status: Proposed
formerly:
- CLAIM-tmprfmk0
title: 'A lossless compression under label queries alone keeps the version space and so answers exactly after any insertions; with comparisons the definition does not ensure it, since the queries joining dropped points to new ones are lost'
short_label: "Labels compress safely"
statement: >-
  For a class whose only queries are labels, a subset W of a
  monochromatic sample S whose labels infer everything S's labels infer
  has the same version space as S, so W together with any later inserted
  labelled points infers exactly what S together with them infers, and
  the compression of Hopkins, Kane, Lovett and Moshkovitz is a
  condensation safe for every sequence of insertions under label-inference
  queries; when the queries include comparisons, a subset meeting the
  same definition can infer strictly less than S after a single
  insertion, because the comparisons between the dropped points and the
  new one are no longer available, so the definition alone does not make
  the memory insertion-safe and the paper's proof does not need it to be
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: a label-only class, a monochromatic sample
  S, a subset W inferring what S infers, and inserted labelled points T
  for which W with T and S with T infer different labels; or an error in
  the stated counterexample with comparisons, so that W with point 2 and
  S with point 2 infer the same labels there.
tags:
- learning-theory
- mathematics
date: '2026-12-11'
line:
- records-of-inquiry
- formal-apparatus
- learning-and-inquiry
rests_on:
- CLAIM-1427
grounds:
- THEORY-2660
bears_on:
- QUESTION-611
summary: >-
  The assistant's fill for the step [LEAD-472](../leads.d/LEAD-472.md) asked of the reading: whether
  the lossless compression of Hopkins et al. (COLT 2021, [LIT-4007](../literature.d/LIT-4007.md)) keeps
  the inference region "for every insertion sequence" or only for the
  stream seen. Definition 11 holds for every sample and response but is a
  property of one set; the paper composes it only through a union
  containment. With labels alone it is exact under insertions (a
  three-line derivation); with comparisons it is not, by a brute-force
  counterexample on a ten-function class, run with python3 -I in
  scratch/studies/lead-472/insertion_check.py. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

<!-- pattern-ok-file: retired-citations THEORY-2660 — Proposed; filed by the lead's run of 2026-12-11 -->
<!-- pattern-ok-file: retired-citations CLAIM-1978 — Proposed; the insertion-only end this claim meets -->

# CLAIM-2002: A lossless compression under label queries alone keeps the version space and so answers exactly after any insertions; with comparisons the definition does not ensure it, since the queries joining dropped points to new ones are lost

## The gap

[LEAD-472](../leads.d/LEAD-472.md) asked whether Hopkins et al.'s lossless compression keeps the
inference region for every insertion sequence, which would make it
[CLAIM-1427](CLAIM-1427.md)'s condensation safe for insertions under label queries, the
insertion-only end of [CLAIM-1978](CLAIM-1978.md), or only for the stream the learner
sees. The paper's Definition 11 ([LIT-4007](../literature.d/LIT-4007.md), Appendix A) quantifies over
every hypothesis h, every monochromatic S and every valid response q(S):
some W ⊆ S with |W| ≤ k has IR(q(S)) = IR(q(S)|W). That is not
stream-relative; but it is a condition on one set, and the paper never
states what happens when points are added to W. Its proof of Theorem 15
uses only IR(q(S)) ∪ IR(q(S′)) ⊆ IR(q(S ∪ S′)), so the memory is proved
to keep the union of what each round inferred, not what the whole
history infers jointly ([THEORY-2660](../theory.d/THEORY-2660.md)).

## Labels alone: exact under every insertion

Take the trivial inference rule and let V(A) be the hypotheses
consistent with the labels on A. Let S be monochromatic and W ⊆ S with
I(W) = I(S). Since S ⊆ I(S) = I(W), every hypothesis in V(W) gives each
point of S the label S has, so V(W) ⊆ V(S); and V(S) ⊆ V(W) because
W ⊆ S. So V(W) = V(S). For any inserted labelled set T,
V(W ∪ T) = V(W) ∩ V(T) = V(S) ∩ V(T) = V(S ∪ T), and the inferred labels
agree. By induction this holds after any sequence of insertions, and for
a mixed sample kept as a positive and a negative compression, since
V(W₊ ∪ W₋) = V(W₊) ∩ V(W₋) = V(S₊) ∩ V(S₋). In [CLAIM-1427](CLAIM-1427.md)'s terms, with
records the labelled samples, corrections the insertions and queries
"which label is inferred at x", S and W are indistinguishable under
every correction sequence, so keeping W is safe. This is the
insertion-only end of [CLAIM-1978](CLAIM-1978.md) for every label-only class with a
lossless scheme, not only thresholds.

## Comparisons: not ensured

With comparisons the version space of W can be strictly larger than
S's (comparisons among dropped points are lost), and an insertion brings
comparisons between the new point and the dropped ones that W ∪ T never
has. A random search over finite classes (a hypothesis a vector of
nonzero integers on five points, label f(x) > 0, comparison
f(x) ≥ f(y)) found, on its second seed, the ten-function class
H = {(1,1,3,2,−1), (2,−1,−1,1,−2), (1,3,3,1,3), (2,−2,1,−1,1),
(2,2,−1,3,1), (1,−1,2,3,2), (3,1,1,3,−2), (−1,3,−2,2,−1),
(1,−1,−1,3,2), (2,2,2,3,2)}, with target the last. S = {0, 1, 3} and
W = {1, 3} both infer exactly {0, 1, 3}. After inserting point 2, S ∪ {2}
leaves only the target and infers all five points; W ∪ {2} also admits
(3,1,1,3,−2), which differs at point 4. The comparison f(2) ≥ f(0) that
excludes it is the one W has lost. With labels alone the same search
checked 1,982 triples (S, W, T) and found none, as the derivation
requires. Script and tests: scratch/studies/lead-472/insertion_check.py
(python3 -I; pytest passes both tests).

## What it does not say

- Not that the paper's three schemes fail under insertions. The
  argument above needs only that W's answers infer all of S's answers
  and that every query is on one point; the rectangle scheme has both
  (its odd-one-out query is on one point, and Proposition 16's proof
  says W recovers "all query information for the original sample"), so
  it is insertion-safe too. The same-leaf and comparison queries are on
  pairs, and for trees and planar halfspaces the question is open; the
  example is a class built to show what the definition alone permits.
- Not that the paper is wrong: its coverage argument needs only the
  union containment, which holds.
- Nothing about deletions or withdrawn answers, which no part of the
  paper admits ([QUESTION-611](../questions.d/QUESTION-611.md)).
