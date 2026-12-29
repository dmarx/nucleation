---
number: 1968
status: Proposed
formerly:
- CLAIM-tmpoc5ie
title: 'Thresholdout''s reuse guarantee holds as proved, on conditions the record''s statement of it leaves out'
short_label: "Thresholdout proof holds"
statement: >-
  Thresholdout's guarantee holds as Theorem 25 of the NeurIPS paper
  proves it: with T = 3τ/4 and σ = τ/(96 ln(4m/β)) fixed in advance, an
  arbitrary adaptive analyst's m statistical queries are each answered
  within τ of their true means, with probability 1 − β jointly, for every
  answer given before B queries have had training estimates more than τ/2
  off, on an i.i.d. holdout of size O(ln(m/β)/τ²)·min{B, √(B ln(m/(τβ)))}.
  The record's statement differs in dropping the budget condition from
  QUESTION-196's title, in not saying that m must be fixed in advance,
  and in writing the second term of the bound as √(B ln(m/β))/τ, a
  looser form that remains sufficient
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the proof of Theorem 25 or of Lemmas 23 and 24 that the
  slack in its noise bounds does not cover, or an adaptive analyst
  interacting with Thresholdout at the stated parameters for whom some
  answer given while Z_i < B misses its true mean by τ with probability
  above β; or a proof that the transfer theorems Lemma 24 uses (Corollary
  7, from Theorem 6, and Nissim and Stemmer's Theorem 8) fail as stated
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-08'
line:
- gamed-evaluators
- formal-apparatus
answers:
- QUESTION-196
grounds:
- THEORY-2462
- THEORY-2463
- CASE-474
- THEORY-2654
summary: >-
  From [LEAD-362](../leads.d/LEAD-362.md)'s reading of the two companion papers on 2026-12-08
  ([NOTE-2519](../notes.d/NOTE-2519.md), [NOTE-2512](../notes.d/NOTE-2512.md)): [QUESTION-196](../questions.d/QUESTION-196.md) answered yes, with the
  guarantee's conditions stated and the record's transcription of the
  bound corrected. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1736 — Proposed; the expected readings of the two companion papers, whose promote_when this reading meets, and a claim named in prose -->
<!-- pattern-ok-file: retired-citations CLAIM-2001, THEORY-2654 — Proposed; the reading and the claim filed by the lead's run of 2026-12-09 -->

# CLAIM-1968: Thresholdout's reuse guarantee holds as proved, on conditions the record's statement of it leaves out

## The claim

[QUESTION-196](../questions.d/QUESTION-196.md) asks whether Thresholdout keeps every one of m adaptively
chosen statistical queries within τ of its true mean, with probability
1 − β, on a holdout whose size grows only logarithmically in m. The
answer is yes, as Theorem 25 of the NeurIPS paper ([NOTE-2519](../notes.d/NOTE-2519.md))
proves it, which is the Supplementary Material's Theorem 11 ([LIT-964](../literature.d/LIT-964.md)).
Its proof was checked step by step: the error splits at 7τ/8 and τ/8;
the Laplace noise is bounded by a union over its draws; each holdout mean
is within τ/8 of its true mean by Lemma 24, which comes from the
privacy of Thresholdout (Lemma 23) through the transfer theorems; and
every unit of budget spent marks a query whose training estimate is at
least τ/2 off, so the budget lasts while Z_i < B.

Three conditions the record's statements leave out or misstate:

1. **The budget.** The guarantee is P[∃i: Z_i < B and |a_i − P[φ_i]| ≥ τ]
   ≤ β. It covers only answers given before B queries have overfit the
   training set by more than τ/2. [QUESTION-196](../questions.d/QUESTION-196.md)'s title omits this;
   [NOTE-848](../notes.d/NOTE-848.md) and [THEORY-318](../theory.d/THEORY-318.md) state it. Z_i counts actual training-set
   errors, not detections: [LIT-964](../literature.d/LIT-964.md)'s summary calls B "the budget of
   detected overfits", which is how the mechanism spends it, not what the
   theorem conditions on.
2. **m in advance.** σ depends on m, so the number of queries must be
   fixed before the first, and m ≥ B.
3. **The bound.** The record writes n = O(ln(m/β)/τ²·min{B,
   √(B ln(m/β))/τ}). The Supplementary Material prints √(B ln(m/β)/τ),
   with τ under the root; the NeurIPS versions print √(B ln(ln(m/β)/τ));
   the paper's own n0 and n1 give √(B ln(m/(τβ))). The record's and the
   SM's forms are looser than the derived one and remain sufficient; the
   NeurIPS printing is smaller than the derivation and does not follow
   from it ([CASE-474](../cases.d/CASE-474.md)). On the first branch the size is about
   1536·B·ln(4m/β)/τ², logarithmic in m for fixed B, so the question's
   "only logarithmically in m" holds for fixed B, and polylogarithmically
   on the second branch.

The transfer theorems the question also names: the Supplementary
Material's Theorem 6 is the STOC paper's Theorem 11, proved soundly by
McDiarmid's inequality, and Corollary 7 follows from it. Lemma 10 is
the NeurIPS Lemma 23, proved soundly. Theorem 8 is the STOC Theorem 10,
whose written proof rests on a false lemma ([CLAIM-1970](CLAIM-1970.md)); Thresholdout
does not use it, going through Nissim and Stemmer's theorem ([LIT-3838](../literature.d/LIT-3838.md)) instead,
which the record has not read and which is taken here as stated.

## What it does not say

- Not that Thresholdout's constants are practical. The proven holdout
  beats a fresh holdout per query only once m passes a few thousand times
  B, and the papers' experiments used parameters "lower than the values
  necessary for the proof".
- Not that it covers more than statistical queries in [0, 1] on i.i.d.
  data, or a holdout drawn from a distribution other than the target.
- Not anything about evaluations other than statistical estimation,
  which [CLAIM-1736](CLAIM-1736.md) concerns.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.

## Note of 2026-12-09: Nissim and Stemmer (2015), read

The transfer theorem this claim took as stated, Nissim and Stemmer's,
which Lemma 24 uses for the second branch, is now read ([NOTE-2556](../notes.d/NOTE-2556.md),
[THEORY-2654](../theory.d/THEORY-2654.md), added to this claim's grounds as the reading it
needs). It holds as Dwork and colleagues use it: Theorem 8 has its
constants, the proof holds and carries over from predicates to functions
into [0, 1], and Lemma 24's parameters give exactly accuracy τ and
confidence β ([CLAIM-2001](CLAIM-2001.md)). One qualification of this claim's
"Lemma 24 with a union bound": Lemma 24's explicit n1 omits Theorem 8's
side condition and its constant 80 is short; inside Theorem 25 this
matters only where n1 < n0, for budgets B of 10⁵ or more, by at most
8.5%, and 87 covers it ([CASE-501](../cases.d/CASE-501.md)). The O-form this claim states is
unaffected, and the clause "taken here as stated" is discharged.
