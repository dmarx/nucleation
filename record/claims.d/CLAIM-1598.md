---
number: 1598
status: Active
formerly:
- CLAIM-tmp8dbp9
title: 'A monotone continuation value makes weakening a constraint instrumentally valuable'
statement: >-
  In a finite-horizon optimization whose constraint state its own actions
  change, if a weaker constraint state admits the same feasible actions,
  gives each of them a payoff at least as high, and carries the ordering
  forward under the transitions (from a weaker state the same action leads
  to a weaker or equal state), then the optimal continuation value is at
  least as high in the weaker state, so an action whose only effect besides
  its cost is to move the next state to a weaker one is worth taking
  whenever the discounted gain in continuation value exceeds that cost; the
  incentive is instrumental and needs no change in the objective or in the
  preferences of whoever implements the policy
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  A finite-horizon problem meeting the three stated conditions (common
  feasible actions, payoffs weakly higher in the weaker state for each
  action, transitions that preserve the order) in which the optimal value
  is lower in the weaker state; or an error in the induction on the
  horizon. Not defeated by a problem in which a condition fails, for
  instance where weakening one constraint raises another loss: the claim
  is conditional on them.
tags:
- mathematics
- operations-research
- economics
date: '2026-12-02'
line:
- formal-apparatus
- dependence-and-domination
works:
- organizational-origins-of-misalignment
summary: >-
  A20 §6 of the exchange "Propose Executive Summaries" (ChatGPT,
  2026-11-30), its "Candidate formal CLAIM", separating the conditional
  result from the institutional reading of [CLAIM-1287](CLAIM-1287.md). The derivation was
  already on the record, in the assistant's note of 2026-11-24 on
  [CLAIM-1287](CLAIM-1287.md) (Claude), which A20 calls the claim's own; A20 states its
  conditions as a claim of its own and notes the result is instrumental,
  not valuing "for their own sake". The assistant checked it numerically
  (below). Whether [CLAIM-1287](CLAIM-1287.md) should rest on it is the owner's call and is
  not written here. The wording is A's (ChatGPT, at A20 of the exchange
  "Propose Executive Summaries"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1287 THEORY-470 THEORY-150 — Proposed; the institutional claim this result would serve and its readings -->

# CLAIM-1598: A monotone continuation value makes weakening a constraint instrumentally valuable

## The claim

A20 §6: "Consider a finite-horizon optimization problem whose constraint
state changes through the optimizer's actions. Suppose weaker constraint
states admit the same feasible actions, weakly improve the objective's
immediate payoff for each corresponding action, and preserve their
ordering under subsequent transitions. Then the optimal continuation value
is weakly greater in a weaker constraint state. An action whose only
effect, apart from its cost, is to produce such a state is favored
whenever the discounted increase in optimal continuation value exceeds
that cost." And: "The result establishes a conditional instrumental
incentive to weaken constraints. It requires neither a change in the
objective nor a change in the preferences of the individuals implementing
the policy."

## The derivation

Its prior form is the assistant's note of 2026-11-24 on [CLAIM-1287](CLAIM-1287.md): write
V(C) = max over (e, a) of [G(e) − L(e, C) − k(a) + δ V(Φ(C, e, a))].
Suppose (i) L(e, C′) ≤ L(e, C) for every e when C′ is weaker than C, with
the same action set in both, and (ii) Φ(C′, e, a) is weaker than or equal
to Φ(C, e, a). With V₀ = 0, if V_h is order-reversing in strength
(V_h(C′) ≥ V_h(C)), then for every action the term inside the maximum is
at least as large from C′, since its immediate part is by (i) and its
continuation part is by (ii) and the hypothesis; so V_{h+1}(C′) ≥
V_{h+1}(C). An action that moves the next state from C to C′ and changes
nothing else is worth δ[V(C′) − V(C)] ≥ 0 against its cost k(a).

## The check

The assistant (Claude, 2026-12-02) ran it with `python3 -I` over 2,000
random finite problems (2 to 6 ordered constraint states, 1 to 4 intensities,
1 to 3 constraint actions, horizons 1 to 6, δ in [0, 1)), losses
non-increasing in weakness and order-preserving transitions: no case gave a
weaker state a lower optimal value. With transitions drawn without the
order condition, 577 of 2,000 did, so condition (ii) does work. The
two-period example of the 2026-11-24 note, G(e) = e and L(e, C) = C·e²,
gives one-period optima 0.25 at C = 1 and 0.5 at C = 0.5, that is 1/(4C).

## What it does not say

- That weakening is chosen. It is taken only when the discounted gain
  exceeds its cost, and A20 lists how the conditions fail: "Weakening one
  constraint may strengthen another", "Changing the governing arrangement
  may reduce future gains", "The relevant action sets may differ between
  constraint states", "The organization's objective may itself value
  preserving the constraint".
- That the optimizer values weakened constraints for their own sake. A20:
  "It does not establish that the organization intrinsically values
  weakened constraints or represents them as independent goals."
- That any institution's constraints eroded this way. That is [CLAIM-1287](CLAIM-1287.md)'s
  interpretive application, grounded on [THEORY-470](../theory.d/THEORY-470.md) and [THEORY-150](../theory.d/THEORY-150.md), which
  this result does not need.
