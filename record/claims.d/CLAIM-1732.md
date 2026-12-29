---
number: 1732
status: Proposed
formerly:
- CLAIM-tmp80rky
title: 'A learner that predicts every developmental test to within ε cannot merge histories whose predictions differ by more than 2ε'
short_label: "Foresight limits merging"
statement: >-
  If a learner's predictions of a declared family of developmental tests
  are functions of its retained representation and each is within ε of
  the true interventional probability, uniformly over tests and histories,
  then any two histories it represents alike have true predictions within
  2ε on every test in the family, and the bound is tight; at ε = 0 its
  representation refines the partition of histories by their predictions
  for the family, which is the coarsest representation sufficient for them
role: thesis
warrant: demonstrated
defeated_if: >-
  A learner meeting the hypotheses, uniform error ε with predictions that
  depend on the history only through the representation, that represents
  alike two histories whose true predictions on some test of the family
  differ by more than 2ε. Not defeated by learners whose predictions use
  more than the representation, which the hypotheses exclude, nor by
  bounds for families other than the declared one.
version: 1
tags:
- cognition
- information-theory
- causality
date: '2026-12-03'
line:
- learning-and-inquiry
- formal-apparatus
bears_on:
- QUESTION-575
uses:
- TERM-062
- TERM-185
summary: >-
  A's §4 and §5, "developmental predictive sufficiency" and its
  approximate form, in the synthesis the owner pasted on 2026-12-03, and
  A's "weak version" of its developmental identifiability principle (§13).
  The exact case is [TERM-062](../terms.d/TERM-062.md)'s causal-state construction, and the PSR
  construction of Littman, Sutton and Singh, with formative interventions
  as the actions; it adds no mathematics, as A's §6 concedes. The
  approximate bound is elementary, correct and tight (checked). Whether
  the partition is a state is [CLAIM-1824](CLAIM-1824.md). The wording is A's;
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2433 — Proposed; the reading of the ε-transducer filed on 2026-12-03 -->
<!-- pattern-ok-file: retired-citations CLAIM-1824 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CLAIM-1732: A learner that predicts every developmental test to within ε cannot merge histories whose predictions differ by more than 2ε

## The claim, in A's construction

A developmental test τ is "a specified sequence of admissible
interventions together with an observable outcome at some subsequent
horizon", with f_τ(h) = P(O_τ | h, do(τ)). Histories are equivalent when
Ψ(h) = (f_τ(h))_{τ∈T} agrees.

- **Exact.** If every f_τ is computed from R(h), then R(h) = R(h′)
  implies h ∼_T h′. So the quotient H/∼_T is the coarsest sufficient
  representation for T.
- **Approximate.** If sup_τ |f̂_τ(R(h)) − f_τ(h)| ≤ ε, then R(h) = R(h′)
  implies d_T(h, h′) = sup_τ |f_τ(h) − f_τ(h′)| ≤ 2ε, by the triangle
  inequality through the common prediction. The bound is attained:
  f_τ(h) = 0.5 − ε, f_τ(h′) = 0.5 + ε, both predicted 0.5. A's widget
  shows ε = 0.15 giving 0.30.

A's reading: "A learner capable of making sufficiently comprehensive
developmental predictions cannot discard distinctions that are causally
consequential to the tested developmental alternatives." The result is
"about what distinctions must be available, not necessarily how they are
represented".

## Where the record holds it

- The exact case is the causal state ([TERM-062](../terms.d/TERM-062.md)): "a class of pasts that
  induce the same conditional law over a declared target future, the
  coarsest prescient partition". Here the target future is the family of
  developmental tests. That the coarsest partition depends on the target is
  [CLAIM-152](CLAIM-152.md).
- That the partition only refines as the probe family grows, and that an
  equivalence a richer family breaks was relative to the family, is
  [CLAIM-574](CLAIM-574.md). A's §10 point, that the measure "becomes informative through
  the richness and separating power of the interventions", is that claim.
- A's "a distinction becomes necessary to an adequate model when
  conflating its alternatives produces incompatible predictions about
  consequential interventions" is [TERM-185](../terms.d/TERM-185.md)'s potential consequentiality,
  with the witnesses restricted to the declared tests.

What the record did not hold is the approximate bound stated for a
learner's representation. It is elementary and is filed as A's.

## What it does not say

That the learner holds the distinctions in any particular form, or holds
the quotient as a state it can update; on the second, see [CLAIM-1824](CLAIM-1824.md).

## Note of 2026-12-04: the "terminological trap"

In the exchange's second turn (§2), A warns that classes of
predictively equivalent histories are not causal states in the
interventional sense. The record already holds this in [TERM-062](../terms.d/TERM-062.md), under
"Not interventional". When the tests are inputs the evaluator sets, the
classes are classes of interventional behaviour, as in the
ε-transducer ([THEORY-2433](../theory.d/THEORY-2433.md)). This claim's bound concerns that case.
