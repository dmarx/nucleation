---
number: 1310
status: Active
formerly:
- CLAIM-tmpq1lyz
title: 'Seeds persist only past the unstable threshold'
short_label: "Seeding has a threshold"
statement: >-
  In the seeded fold model, a transient seed leaves a maintained
  organization only inside the bistable window and only by carrying the
  state past the unstable threshold, a brief seed needing exactly that
  threshold and a slower one more; the meme enters only as a scalar forcing,
  so the model expresses the environment's receptivity but not which
  organization a seed nucleates
version: 4
history:
- version: 2
  date: '2026-11-24'
  note: >-
    Active: an independent checker, who did not write it, reproduced every
    computation in it with its own code (2026-11-24). The owner left the
    promotion of verified entries to the assistant's discretion.
- version: 4
  date: '2026-12-02'
  note: metadata
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the check below, for the model
  ḃ = μb + κb² − b³ + αm(t) with b ≥ 0 and κ > 0 as A4 §3 states it. Not
  defeated by a richer model: the claim is about A4's.
tags:
- mathematics
- cultural-evolution
- complex-systems
date: '2026-11-24'
line:
- transient-support
- formal-apparatus
- distributed-agency
works:
- governance-of-becoming
rests_on:
- CLAIM-463
grounds:
- CASE-111
complements:
- CLAIM-1275
bears_on:
- QUESTION-539
summary: >-
  A gap fill ([ADR-137](../decisions.d/ADR-137.md)) for A4 §3 of the exchange "Memes, Contracts, and
  Systemic Normativity" (ChatGPT, 2026-11-24), which adds a meme to
  [CASE-111](../cases.d/CASE-111.md)'s fold, ḃ = μb + κb² − b³ + αm(t), and says "In the bistable
  regime, the meme need only push the system past an unstable threshold"
  and that the model "produces a fundamentally different account of
  memetic effectiveness". The window, the threshold and how it grows with
  the seed's duration are derived and checked by script (python3 -I); the
  model's one-dimensional forcing is what limits what it can show. The
  wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---


# CLAIM-1310: Seeds persist only past the unstable threshold

## The gap

A4 §3 takes [CASE-111](../cases.d/CASE-111.md)'s boundary-maintenance fold and adds "a transient
memetic intervention", ḃ = μb + κb² − b³ + αm(t), where b is "the
intensity of organizational activity", μ "prevailing environmental
conditions", κ "endogenous reinforcement", m(t) "exposure to the meme"
and α "the receptivity of the organization". It says the meme "need only
push the system past an unstable threshold", and draws three
consequences: "The same meme, introduced into different environments, may
have radically different consequences. Conversely, different memes can
nucleate the same organizational regime. Neither informational fidelity
nor replication rate is sufficient to characterize this behavior." It
states no window, no threshold and no dependence on how the seed is
delivered.

## The derivation

With m = 0, the equilibria other than b = 0 solve b² − κb − μ = 0:

  b± = (κ ± √(κ² + 4μ)) / 2.

- **The window.** Both are real and positive exactly when
  −κ²/4 < μ < 0 ([CASE-111](../cases.d/CASE-111.md)'s bistable range). Then b = 0 and b₊ are stable
  and b₋ is the unstable threshold between them. For μ ≥ 0, b = 0 is
  unstable and any positive activity grows to b₊: no seed is needed, as
  past a spinodal. For μ < −κ²/4 there is no maintained state and no seed
  makes one.
- **A brief seed.** An impulse of total size I = α∫m dt moves b from 0 to
  I at once; afterwards the system flows to b₊ exactly when I > b₋(μ).
- **A slower seed.** During a pulse of finite length, the activity built
  up decays back toward 0 while b < b₋, so more total exposure is needed.
- **Receptivity.** b₋ rises from 0 as μ → 0⁻ to κ/2 as μ → −κ²/4. Near the
  upper edge a vanishing seed suffices; near the lower edge the seed must
  be large and the maintained state b₊ it reaches is close to the
  threshold, so the organization nucleated there is fragile.

## The check

By script (python3 -I), κ = 2, b(0) = 0, square pulses of amplitude A and
length T, Euler steps of 0.002 to t = 300, the critical A·T by bisection:

| μ | b₋ | b₊ | A·T at T = 0.01 | T = 0.5 | T = 2 |
|---|---|---|---|---|---|
| −0.05 | 0.0253 | 1.9747 | 0.0253 | 0.0254 | 0.0257 |
| −0.25 | 0.1340 | 1.8660 | 0.1340 | 0.1367 | 0.1449 |
| −0.50 | 0.2929 | 1.7071 | 0.2931 | 0.3041 | 0.3388 |
| −0.75 | 0.5000 | 1.5000 | 0.5005 | 0.5263 | 0.6084 |
| −0.95 | 0.7764 | 1.2236 | 0.7772 | 0.8189 | 0.9524 |

At μ = +0.1 a start of 0.001 grows to b₊ = 2.0488 unaided; at μ = −1.1 a
start of 1.5 decays to 0. A4's "laboratory" fixes κ = 2 and lets μ run
from −0.99 to −0.01, inside the window, so it shows neither edge.

## What follows for A4

- **Receptivity is expressed.** "The same meme, introduced into different
  environments, may have radically different consequences" holds in the
  model, through b₋(μ).
- **Specificity is not.** The meme enters only through the scalar αm(t),
  and the model has one maintained state. Two memes with the same αm(t)
  are the same input, and every successful seed reaches the same b₊. So
  "different memes can nucleate the same organizational regime" is built
  in, and the converse, that different seeds nucleate different regimes,
  which A4 §8 tests as "Nucleation specificity", cannot be expressed.
- **Transmission is absent.** The model has no copying, so it can neither
  show nor refute that "informational fidelity" or "replication rate" is
  insufficient. That is [CLAIM-1230](CLAIM-1230.md)'s question, for data.

The model is [CLAIM-463](CLAIM-463.md)'s hysteresis with a pulse; what it adds is the
threshold for a transient seed, and the lesson is that a test of
nucleation specificity needs more than one maintained regime and a seed
with more than one dimension ([LEAD-260](../leads.d/LEAD-260.md)).

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U12–A21)

<!-- pattern-ok-file: retired-citations CASE-430, CLAIM-1454 — Proposed; filed from the exchange of 2026-11-26 -->

A21 §5 proposes "A minimal dynamical model of axiological nucleation" ([CASE-430](../cases.d/CASE-430.md)): competence and motivational significance growing each other, with temporary support s(t). A21 notes the model has "a coupling threshold, not a finite-amplitude nucleation threshold". In this claim's terms it has only the two regimes outside the bistable window: past a spinodal when αβ > μν, where "no seed is needed", and no maintained state otherwise. [CLAIM-1454](CLAIM-1454.md) (the assistant's, checked) shows the support then decides nothing, and that making valuation grow sigmoidally in competence opens a window like this claim's: a stable zero and a stable interest separated by an unstable state, a critical support that falls with duration while the total support needed rises (0.0377 at duration 1, total 0.0645 at duration 20, in the stated parameters), as in this claim's table. Bearing: a parallel in two variables; the threshold this claim derives for the one-variable fold is what a transient-support reading of interest development needs. No change of status or statement.

## Note of 2026-11-28: the exchange "Explain Questions Answer Game", A28 §2

<!-- pattern-ok-file: retired-citations CLAIM-1507 — Proposed or new; cited in the note of 2026-11-28 -->

A28 proposes making this model's forcing endogenous to a network of feeds,
m_i(t) = r_i p_i(M, t), so that the feed dynamics fix the forcing and the
fold the response, and draws the consequence that virality does not measure
what a seed nucleates. Filed as A's [CLAIM-1507](CLAIM-1507.md), which rests on this
claim and leaves untouched its point that the model "expresses the
environment's receptivity but not which organization a seed nucleates". The
same fold is the assistant's reading of A31's reinforcement model of
addiction ([CLAIM-1513](CLAIM-1513.md)).

## Note of 2026-12-14: the exchange "Wars of the Roses", A6 §2

A6 §2 (ChatGPT) applied this claim's fold to blood feuds, with b "Intensity
of organized antagonism", κ "Endogenous reinforcement of hostility", m(t)
"Initiating injury or sequence of injuries" and α "Social receptivity to
the provocation": "If it crosses the unstable threshold, the conflict
continues even after the initiating stimulus is withdrawn." Its widget, at
κ = 2, gives the thresholds 1 ∓ √(1 + μ), bistable for −1 < μ < 0, which is
this claim's window at that κ; the arithmetic is right. It drew four
consequences, among them "A relatively trivial provocation can have
enormous consequences" and "Different initiating injuries can produce
similar antagonistic organizations."

Two qualifications, in the assistant's voice. (a) A6 names receptivity
twice: its table gives α as "Social receptivity", its widget's slider gives
μ as "Environmental receptivity (μ)". This claim places the environment's
receptivity in μ, through the window and the height of the threshold, and
α only scales the seed. (b) "Different initiating injuries can produce
similar antagonistic organizations" is true of the model trivially, since
the meme enters only as a scalar forcing and the model cannot say "which
organization a seed nucleates"; it is not evidence that feuds of different
origin converge. The application is filed as [CLAIM-2012](CLAIM-2012.md), which rests on
this claim, and A8's two-variable extension was run as [CLAIM-2018](CLAIM-2018.md). No
change to this claim is proposed. This note is the assistant's (Claude, in
this session), relaying A's text.
