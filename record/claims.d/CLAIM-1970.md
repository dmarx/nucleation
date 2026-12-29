---
number: 1970
status: Proposed
formerly:
- CLAIM-tmprq7ni
title: 'The moment lemma in the written proofs of the STOC paper''s moment-method transfer theorems is false as stated'
short_label: "STOC moment lemma false"
statement: >-
  Lemma 30 of Dwork and colleagues' STOC paper (arXiv:1411.2664v3), that
  the k-th moment of a binomial proportion satisfies M_k[B(n, p)] ≤ p^k +
  (k ln n + 1)(k/n)^k, is false: at k = 2, n = 10,000, p = 0.5 the moment
  is 0.250025 and the bound 0.2500008, and its proof's step ln(1 + γ0) ≤
  ln(k/(np)) fails whenever k/(np) is below about e, the regime the
  paper's Theorems 9 and 10 use through Lemma 31. Their written proofs
  therefore have a gap, though their conclusions hold at the values the
  record tested; the pure-privacy transfer by McDiarmid's inequality
  (Theorem 11), which carries Thresholdout's guarantee, does not use the
  lemma
role: thesis
warrant: demonstrated
defeated_if: >-
  A misreading of Lemma 30's statement, such that the lemma as the paper
  states it does not assert the inequality computed here; the exact
  binomial moment at the stated values is a calculation, not an estimate
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-08'
line:
- formal-apparatus
- gamed-evaluators
bears_on:
- QUESTION-196
grounds:
- THEORY-2463
- CASE-474
summary: >-
  Found in [LEAD-362](../leads.d/LEAD-362.md)'s reading of the STOC paper on 2026-12-08
  ([NOTE-2512](../notes.d/NOTE-2512.md)) and checked in [CASE-474](../cases.d/CASE-474.md). The record has not read
  later work that may have noted or repaired it. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

# CLAIM-1970: The moment lemma in the written proofs of the STOC paper's moment-method transfer theorems is false as stated

## The claim

The STOC paper ([NOTE-2512](../notes.d/NOTE-2512.md)) proves its statistical-query transfer
theorems, Theorem 9 for pure privacy and Theorem 10 for approximate
privacy, by moments: privacy keeps the k-th moment of a chosen query's
empirical mean within e^{kε} of a fresh sample's (Lemma 8), a fresh
sample's moment is at most the binomial moment M_k[B(n, p)] (Lemma 29),
and Lemma 31 turns that into a tail bound using Lemma 30's estimate of
M_k. Lemma 30 is false.

For k = 2 the binomial moment is exactly p² + p(1 − p)/n. Lemma 30
bounds it by p² + (2 ln n + 1)·4/n², which is smaller once n is in the
thousands: at n = 10,000, p = 0.5, 0.250025 against 0.2500008. The
proof goes wrong where it bounds the maximizer: from (1 + γ0) ln(1 + γ0)
= k/(np) it infers ln(1 + γ0) ≤ ln(k/(np)), which holds only when k/(np)
is at least about e. Theorems 9 and 10 take k of order ln(1/β)/τ and n of
order ln(1/β)/τ², so k/(np) is small, and there the exact moment
exceeds the lemma's bound by 10 to 44% at the values tested.

The theorems' conclusions are not shown false. With exact moments in
place of Lemma 30, the step of Theorem 10 that needs Lemma 31 holds with
much room at the three (τ, β) pairs tested ([CASE-474](../cases.d/CASE-474.md)). What
fails is the written proof.

## Where it meets the record

- The Supplementary Material's Theorem 8 ([LIT-964](../literature.d/LIT-964.md), [THEORY-318](../theory.d/THEORY-318.md)) is this
  Theorem 10; [QUESTION-196](../questions.d/QUESTION-196.md) asked for its proof. Its standing is now:
  stated, conclusion plausible, proof with a gap.
- Thresholdout's guarantee ([CLAIM-1968](CLAIM-1968.md)) does not depend on it: its
  pure branch uses Theorem 11, by McDiarmid, and its approximate branch
  uses Nissim and Stemmer's theorem.

## What it does not say

- Not that Theorems 9 or 10 are false.
- Not that later work has left the gap open; the record has not read the
  sharper approximate-privacy transfers of Bassily and colleagues or of
  Nissim and Stemmer, which take another route.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.

## Note of 2026-12-09: Nissim and Stemmer (2015), read

A contrast, not evidence for or against this claim. Nissim and
Stemmer's approximate-privacy transfer ([NOTE-2556](../notes.d/NOTE-2556.md)) takes the other
route this claim mentions: an expectation bound amplified by repeated
runs and private selection, with no moment estimate, so Lemma 30 plays
no part in it, and its proof holds. It does not repair the STOC
paper's Theorem 10: at that theorem's ε = τ/4 it gives accuracy 13τ/4,
not τ. The gap this claim records in the written proof of the
Supplementary Material's Theorem 8 therefore remains, and Thresholdout's
guarantee, which goes through Nissim and Stemmer, does not depend on it.
