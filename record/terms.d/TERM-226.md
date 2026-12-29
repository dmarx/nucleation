---
number: 226
status: Proposed
formerly:
- TERM-tmp8qhth
title: 'developmental acquisition function'
short_label: "Readiness-gain function"
statement: >-
  An acquisition function valuing a candidate acquisition a for a learner
  in organization z by the expected readiness gain it brings, measured on
  the distribution of questions the learner reaches after acquiring it,
  less a weighted cost: A_dev(a | z) = E_{y|z,a}[∫ (r(z′, q) − r(z, q))
  dμ_{z′}(q)] − λc(a), where readiness before the acquisition is zero for
  a question no admissible procedure could formulate and address within
  the declared budget
version: 1
tags:
- learning-theory
- operations-research
date: '2026-12-04'
line:
- learning-and-inquiry
- readiness
summary: >-
  A's, from §8 of the first turn of the exchange on developmental active
  learning the owner pasted on 2026-12-04, offered as "a proposed
  generalization of our existing readiness-based utility, not an
  established active-learning criterion". It is [CLAIM-1575](../claims.d/CLAIM-1575.md)'s utility of a
  capability, taken in expectation over the acquisition's outcome and net
  of cost. It is the readiness-gain term of [CLAIM-1746](../claims.d/CLAIM-1746.md)'s
  decomposition, so it is immune to the pure shift term but not to the
  weighting. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2428, THEORY-2436 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-1746 — Proposed, Unfetched or new; entries this one is set against or built from -->

# TERM-226: developmental acquisition function

## Sense

- r(z, q) is resource-indexed readiness to address question q.
- μ_{z′} is the distribution of questions reached after the acquisition.
- c(a) is the acquisition's cost, and λ the trade-off.

A longer-horizon version values the acquisition's effect on several later
acquisitions. Acquisition regret is max_a A_dev(a | z) − A_dev(a_chosen | z).

## Where the record holds it

For a deterministic outcome and no cost, this is [CLAIM-1575](../claims.d/CLAIM-1575.md)'s
U(p) = C(E ∪ {p}; μ_{E∪p}) − C(E; μ_{E∪p}). That is the excess under the
distribution the capability brings about. It reduces to the present-distribution
valuation that EPIG ([THEORY-2436](../theory.d/THEORY-2436.md)) and learned expected-error reduction
([THEORY-2428](../theory.d/THEORY-2428.md)) use only when μ does not move.

## A's safeguard, and where it bites

"A learner could make itself increasingly inclined to encounter questions it
has already become good at answering." In [CLAIM-1746](../claims.d/CLAIM-1746.md)'s decomposition, A_dev is the
readiness-gain term, measured at the new distribution. It does not reward a
pure shift of inquiry toward questions already answered well; that is the
second term. It can still be raised by weighting: an acquisition that
concentrates μ_{z′} on the questions it improves most scores higher than one
that spreads them. So A's separate anchored evaluations are needed for the
weighting, not for the shift. That is the assistant's reading (Claude, in
this session); adopting it is the owner's call.
