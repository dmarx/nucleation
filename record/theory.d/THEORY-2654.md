---
number: 2654
status: Proposed
formerly:
- THEORY-tmp56jtl
promote_when: >-
  A reading of the work, or of its merged successor, confirms that an
  (ε, δ)-differentially private algorithm run on n ≥ (2/ε²) ln(8/δ)
  i.i.d. samples outputs a predicate whose empirical and true means
  differ by more than 13ε with probability at most (2δ/ε) ln(2/ε), and
  that no bound of order δ holds in general. Whether the bound extends
  to functions into [0, 1] is not asked.
title: 'An approximately differentially private algorithm cannot output a predicate that overfits its sample, except with probability of order δ/ε up to a log factor'
short_label: "Approx. DP generalizes"
statement: >-
  Nissim and Stemmer show that if an (ε, δ)-differentially private
  algorithm runs on n ≥ (2/ε²) ln(8/δ) i.i.d. samples from a distribution
  and outputs a predicate h, then the probability that h's mean on the
  sample and its mean on the distribution differ by more than 13ε is at
  most (2δ/ε) ln(2/ε). They prove it by an expectation bound over many
  independent samples, amplified by an algorithm that runs the private
  algorithm on about ε/δ samples and selects the worst result with the
  exponential mechanism against a fresh sample; and they show by a
  (0, δ)-private construction that a confidence of order δ is impossible
version: 1
history:
- version: 1
  date: '2026-12-09'
  note: >-
    Filed from the reading of 2026-12-09 for LEAD-362 (NOTE-2556),
    which checked the proofs of Lemma 3.3, Claim 3.4, Lemma 3.5 and
    Theorem 4.1.
warrant: demonstrated
defeated_if: >-
  An error in the proof of Lemma 3.3, Claim 3.4 or Lemma 3.5 that the
  stated constants do not absorb, or an (ε, δ)-private algorithm and a
  distribution, with n ≥ (2/ε²) ln(8/δ), for which the output predicate's
  empirical and true means differ by more than 13ε with probability above
  (2δ/ε) ln(2/ε)
tags:
- mathematical-statistics
- learning-theory
- privacy
date: '2026-12-09'
source:
- LIT-3838
bears_on:
- QUESTION-196
summary: >-
  Nissim and Stemmer (2015), the approximate-privacy transfer theorem
  that Dwork and colleagues state as their Theorem 8 and use for the
  second branch of Thresholdout's guarantee. Filed from a reading that
  checked its proofs. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---

# THEORY-2654: An approximately differentially private algorithm cannot output a predicate that overfits its sample, except with probability of order δ/ε up to a log factor

Nissim and Stemmer (2015), [LIT-3838](../literature.d/LIT-3838.md), read in [NOTE-2556](../notes.d/NOTE-2556.md).

## The account

Differential privacy limits how much an algorithm's output depends on
any one row of its input. Nissim and Stemmer turn that limit into
generalization for a single output predicate: with (ε, δ)-privacy and
n ≥ (2/ε²) ln(8/δ) i.i.d. samples, P[|h(S) − h(D)| > 13ε] ≤
(2δ/ε) ln(2/ε) (Theorem 3.1). The route is an expectation bound for an
algorithm that sees ℓ samples and names one (Lemma 3.3), a weak
"low probability" form of it (Claim 3.4), and an amplification: an
algorithm that overfitted with probability p, run on about 1/p
independent samples with the worst result chosen privately, would
overfit almost surely, which the expectation bound forbids (Lemma 3.5).
A (0, δ)-private algorithm that releases blocks of its sample shows that
confidence O(δ) is out of reach (Theorem 4.1).

## Evidence

The proofs, checked step by step in [NOTE-2556](../notes.d/NOTE-2556.md); the probability
budget of Lemma 3.5 checked numerically, with ℓ rounded up, over a grid
of ε and δ ([CASE-501](../cases.d/CASE-501.md)).

## Scope

Predicates on i.i.d. data, as stated. The extension to functions into
[0, 1], which Dwork and colleagues state, holds step by step ([NOTE-2556](../notes.d/NOTE-2556.md))
but is not the authors' statement. The paper was withdrawn on arXiv and
subsumed by [LIT-4171](../literature.d/LIT-4171.md), which states a successor with different
constants.
