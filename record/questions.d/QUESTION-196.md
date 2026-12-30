---
number: 196
status: Open
formerly:
- QUESTION-tmpemkme
title: "Does Thresholdout keep every one of m adaptively chosen statistical queries within τ of its true mean, with probability 1 − β, on a holdout whose size grows only logarithmically in m, as Dwork and co-authors' Theorem 11 states?"
short_label: "Thresholdout guarantee?"
version: 1
tags:
- mathematical-statistics
- learning-theory
date: '2026-10-19'
line: 'distributed-agency'
refines:
- QUESTION-040
summary: >-
  Filed when the promotion audit (batch 044) narrowed and promoted [THEORY-318](../theory.d/THEORY-318.md) to the two results
  the record has re-derived: max-information bounds the chance of overfitting, and ε-differential
  privacy bounds max-information. The holdout clause, and the former promote_when's request for
  the deferred proofs, are held here.
---
<!-- pattern-ok-file: retired-citations CLAIM-2001, THEORY-2654 — Proposed; the reading and claim filed by the lead's run of 2026-12-09 -->

# QUESTION-196: Does Thresholdout keep every one of m adaptively chosen statistical queries within τ of its true mean, with probability 1 − β, on a holdout whose size grows only logarithmically in m, as Dwork and co-authors' Theorem 11 states?

## Why it is a question

[THEORY-318](../theory.d/THEORY-318.md) now states what the Supplementary Material of [LIT-964](../literature.d/LIT-964.md) proves
and the record has re-derived: a bound k on the max-information between a
dataset and an analyst's chosen statistic multiplies the chance that the
statistic overfits by at most 2^k, and ε-differential privacy keeps k at
most log₂e·εn. That bound alone needs ε of order τ² over the whole
interaction, too strict to reuse a holdout at useful sizes. Reuse rests on
the sharper transfer theorems (Theorems 6 and 8), on Thresholdout's
privacy (Lemma 10), and on its accuracy guarantee (Theorem 11), whose
proofs are in the companion papers (arXiv:1411.2664, arXiv:1506.02629).
[NOTE-848](../notes.d/NOTE-848.md) read their statements, not their proofs, and the Science main
text was not reached.

## What would answer it

A reading of the proofs of Theorems 6, 8 and 11 and Lemma 10 in the
companion papers, confirming the bounds as stated, would answer it yes.
An ε-differentially private mechanism and an adaptive analyst for which
the chosen statistic's empirical mean exceeds its true mean by τ with
probability above the stated bound would answer it no. Simulations in
which a reused holdout does or does not overfit cannot settle it: the
claim is a worst case over all analysts, and the simulated implementation
is not the analysed algorithm.

## Note of 2026-12-04: the turns on the factorization, the re-audit, the reusable holdout and benchmarks

The two companion papers that carry the deferred proofs are now
registered, [LIT-3528](../literature.d/LIT-3528.md) and [LIT-3479](../literature.d/LIT-3479.md), and [LEAD-362](../leads.d/LEAD-362.md) is the
lead to read them and check the bound. The bound A restates matches the
one [NOTE-848](../notes.d/NOTE-848.md) records.

## Note of 2026-12-08: Dwork et al. (2015), the STOC and NeurIPS companion papers, read

Answered yes, with conditions, by [CLAIM-1968](../claims.d/CLAIM-1968.md); the status change is
the owner's. Theorem 11 of the Supplementary Material is Theorem 25 of
the NeurIPS paper ([NOTE-2519](../notes.d/NOTE-2519.md)), and its proof, with Lemma 10 (there
Lemma 23) and Lemma 24, was checked. This question's title leaves out the
budget condition: the guarantee is P[∃i: Z_i < B and |a_i − P[φ_i]| ≥ τ]
≤ β, so it covers only answers given before B queries have overfit the
training set by more than τ/2. The number of queries m must be fixed in
advance. The bound as the record writes it ([NOTE-848](../notes.d/NOTE-848.md), [LIT-964](../literature.d/LIT-964.md), [THEORY-318](../theory.d/THEORY-318.md),
[LEAD-362](../leads.d/LEAD-362.md)) has τ outside the square root; the SM prints
√(B ln(m/β)/τ), and the paper's own n0 and n1 give √(B ln(m/(τβ))). The
record's form is looser and still sufficient ([CASE-474](../cases.d/CASE-474.md)). Of the
transfer theorems, the SM's Theorem 6 is the STOC paper's Theorem 11,
soundly proved ([NOTE-2512](../notes.d/NOTE-2512.md)); Theorem 8 is the STOC Theorem 10, whose
written proof rests on a false lemma ([CLAIM-1970](../claims.d/CLAIM-1970.md)) and which
Thresholdout does not use. The approximate branch of Lemma 24 uses
Nissim and Stemmer's theorem, stated in the NeurIPS paper and not read
here.

## Note of 2026-12-09: Nissim and Stemmer (2015), read

The approximate branch of Lemma 24, the one piece the note of 2026-12-08
left unread, is now checked. Nissim and Stemmer's theorem
([NOTE-2556](../notes.d/NOTE-2556.md), [THEORY-2654](../theory.d/THEORY-2654.md), which bears on this question) is the
NeurIPS paper's Theorem 8 constant for constant, its proof holds, and it
carries over to the functions into [0, 1] that Thresholdout's queries
are. Lemma 24 uses it within its hypotheses except that its explicit n1
constant, 80, is short by up to 8.5% where that branch is the smaller,
which needs a budget of 10⁵ or more; 87 covers it ([CLAIM-2001](../claims.d/CLAIM-2001.md),
[CASE-501](../cases.d/CASE-501.md)). The answer [CLAIM-1968](../claims.d/CLAIM-1968.md) gives stands, in O-form unchanged,
with both branches of the bound now checked. The paper was withdrawn on
arXiv and merged into [LIT-4171](../literature.d/LIT-4171.md). The status change is the owner's.
