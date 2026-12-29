---
number: 1475
status: Proposed
formerly:
- CLAIM-tmp3i4vb
title: 'No function of adequacy verdicts recovers an ordering within an adequacy class'
short_label: "Adequacy can't rank"
statement: >-
  If an organization observes its encounters only through an adequacy
  assessment Q, binary or graded only outside the acceptable region, then
  no function of those observations distinguishes two encounters that are
  both acceptable, so it cannot tell a pleasant encounter from a neutral
  one inside that region; and a comparative appraisal J(x, y) factors as
  j(Q(x), Q(y)) only if it is constant on pairs of equally assessed
  encounters, so any appraisal that strictly orders two encounters of one
  adequacy class needs distinctions the assessment does not preserve, and
  making the assessment more accurate does not supply them
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: an adequacy assessment constant on the
  acceptable region together with a function of its outputs that takes
  different values on two acceptable encounters, or a function j with
  J(x, y) = j(Q(x), Q(y)) for a J that strictly orders some x, y with
  Q(x) = Q(y).
tags:
- mathematics
- emotion-and-affect
- information-theory
date: '2026-11-28'
line:
- formal-apparatus
- organizational-affect
- pragmatic-transport
rests_on:
- CLAIM-350
summary: >-
  A15 §3 ("A minimal impossibility result for homeostatic observability")
  and A18 §3 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), giving the owner's U8 ([CLAIM-1489](CLAIM-1489.md)) its formal core. A15 calls it
  "a direct application" of [CLAIM-348](CLAIM-348.md); the exact result is [CLAIM-350](CLAIM-350.md),
  which A18 §3 names: "This is the pairwise version". A15: "This is not a
  limitation of the intelligence of the observing process. Even an ideal
  observer cannot recover a distinction that its observational apparatus
  does not preserve." The wording is A's (ChatGPT, in the exchange
  "Explain Questions Answer Game"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1485, CLAIM-1489, TERM-194 — Proposed, Rejected or new; filed or cited in the filing of 2026-11-28 from the exchange "Explain Questions Answer Game" -->

# CLAIM-1475: No function of adequacy verdicts recovers an ordering within an adequacy class

## The derivation

**Part 1 (A15 §3).** An organization monitors n processes, each with state
sᵢ and acceptable region Vᵢ, and records oᵢ(sᵢ) = 1 if sᵢ ∉ Vᵢ, else 0.
Take S_N, ordinary neutral operation, and S_P, operation with a pleasant
encounter, with every process inside its region in both. Then O(S_N) =
O(S_P) = 0, and for every f, f(O(S_N)) = f(O(S_P)).

**Part 2 (A18 §3).** Let Q : X → {0, 1} and let Jᵢ(x, y) ∈ {≻, ≺, ∼, ∥} be a
process's comparative appraisal. Suppose Q(x) = Q(y) = 1 and x ≻ᵢ y. The
ordered pairs (x, y) and (y, x) give the same observation (1, 1) and the
judgements ≻ and ≺, so no j has Jᵢ(x, y) = jᵢ(Q(x), Q(y)). This is
[CLAIM-350](CLAIM-350.md) (a coarse-graining preserves a judgement exactly when the
judgement is constant on its fibres) applied to the pair map (x, y) ↦
(Q(x), Q(y)).

Both steps are immediate from the definitions; they were checked by hand.
Graded obstruction detection (A16 §1, architecture II) changes nothing
inside the acceptable region, where it is still constant, so "more
accurate QA" in that sense does not help.

## What it does not say

- It is conditional on the observation map (A15: "not on homeostasis in
  general. A homeostatic system could possess additional signals").
- It does not say the further distinctions are costly; A18 §3 adds that
  they "consume organizational resources to acquire, maintain, interpret
  and communicate", which is the premise of [CLAIM-1485](CLAIM-1485.md), not part of this result.
- It does not say an assessment graded within the acceptable region is
  impossible; such an assessment is no longer an adequacy assessment in
  the sense used, and is [TERM-194](../terms.d/TERM-194.md)'s refinement beyond adequacy.
