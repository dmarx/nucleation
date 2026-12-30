---
number: 1964
status: Proposed
formerly:
- CLAIM-tmp52ucw
title: 'A forced one-of-two choice on a four-cycle cannot be contextual'
short_label: "Forced-choice CbD fails"
statement: >-
  In a rank-4 cyclic system whose two answers in every context are forced
  to be complementary (one of the two is chosen), every within-context
  correlation is −1 under any ±1 coding, the sign pattern is even, and the
  system is noncontextual by the Contextuality-by-Default criterion
  whatever its signalling; such a design cannot test contextuality
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A rank-4 cyclic system with every context's two answers complementary
  that is contextual by the cyclic-system criterion of Kujala and
  Dzhafarov, or a CbD coupling that fails to exist for one. A system with
  a context whose answers are not forced to differ does not meet this
  condition.
tags:
- contextuality
- mathematical-statistics
- cognition
date: '2026-12-08'
line:
- pragmatic-transport
denies:
- THEORY-2586
grounds:
- LIT-3100
summary: >-
  Filed by [LEAD-182](../leads.d/LEAD-182.md)'s readings run on reading Bruza, Lee and Hoyte
  ([LIT-3100](../literature.d/LIT-3100.md)), whose design is such a system and whose nine contextual
  verdicts come from taking the correlation term as 3 where it is 2. The
  check is in scratch/studies/lead-182/recheck_readings.py. The wording
  is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CASE-329 — Proposed; a design this claim does not touch -->

# CLAIM-1964: A forced one-of-two choice on a four-cycle cannot be contextual

## The claim

Code each answer ±1. If in every context exactly one of the two options
is chosen, the two answers always differ, so each context's correlation
is −1; flipping a variable's coding flips two correlations at once, so
the product of the four signs stays +1 under any coding. The
cyclic-system criterion (Kujala and Dzhafarov, as used in [LIT-264](../literature.d/LIT-264.md) and
[LIT-3099](../literature.d/LIT-3099.md)) calls a rank-n system contextual iff s_odd − (n − 2) − Δ > 0,
with s_odd the largest signed sum of the correlations with an odd number
of minus signs and Δ the summed shifts of the ±1 expectations. With all
four correlations −1, s_odd = 3 − 1 = 2 = n − 2, so the value is −Δ ≤ 0.
Directly: assigning the two answers alternately round the cycle is a
global section, so with no signalling the system is noncontextual, and
signalling only adds to what the criterion discounts.

## The check

scratch/studies/lead-182/recheck_readings.py, run with `python3 -I`,
recomputes all twenty systems of [LIT-3100](../literature.d/LIT-3100.md)'s Table 5 and the ideal
four-facet coin; a linear programme over the 256 joint assignments finds
a CbD coupling (contexts as observed, each content's two variables
maximally coupled) for every one. The linear programme agrees with the
criterion on forty random systems and finds the odd-pattern system
contextual (test_recheck_readings.py, 9 tests).

## What it does not say

It says nothing about faces or any other content, only about the format.
It does not hold for odd cycles: on a three- or five-cycle all −1 is an
odd pattern; the KCBS inequality, which the title of the Tezzin paper
[LIT-3100](../literature.d/LIT-3100.md) cites names, is a five-cycle.
And it does not touch designs where the answers in a context are free,
as in [CASE-329](../cases.d/CASE-329.md), or where the instruction sets three pairs one way and
the fourth the other, as in Snow Queen ([LIT-3099](../literature.d/LIT-3099.md)).
