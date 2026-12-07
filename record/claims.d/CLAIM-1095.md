---
number: 1095
status: Active
formerly:
- CLAIM-tmpfc364
title: 'Observe the post-state only through responses'
statement: >-
  A response kernel that includes the organization's state after answering
  is not an observational quantity: compared directly, it separates any two
  organizations whose post-states differ, even when no test could tell them
  apart, so the developmental comparison should observe the post-state only
  through its later responses, as a bisimulation pseudometric does, which
  keeps the separation of a learning and a suppressing organization
version: 3
history:
- version: 2
  date: '2026-11-24'
  note: >-
    Promoted to Active at the owner's word of 2026-11-24 ("handle the
    fixes for the twelve ... use your best judgement", under the
    dialectic regime; ADR-057). Its stated fix was that TERM-165 go
    first: TERM-165 is adopted in this pass, its ground THEORY-247 is
    Active, no objection targets it, and nothing meets its defeated_if.
    The construction's script was not kept, so a session other than the
    filer's reconstructed it from the entry as
    scratch/formal/response_kernel_bisimulation_check.py and ran it with
    python3 -I: the table reproduces (s, t: 0, 1, 0; u, v: 0, 1, 5.4). A
    counter: its concession is written on CLAIM-1156 in the same pass
    (ADR-059).
- version: 3
  date: '2026-12-02'
  note: >-
    Carries realizability as well, at ADR-085: it bears on QUESTION-384,
    whose first line is realizability, so it takes part in that line's
    argument. Applied in the ADR-085 sweep of 2026-12-02, which brought
    the record into line with the rule. No other change.
role: counter
warrant: demonstrated
defeated_if: >-
  An error in the construction below; or a metric on organizational states,
  fixed independently of their responses, under which A64b's d_𝒬 is
  zero for the first pair of the construction and positive for the
  second.
tags:
- probabilistic-modeling
- individuation
- mathematics
date: '2026-11-23'
line:
- distributed-agency
- formal-apparatus
- realizability
works:
- governance-of-becoming
- organizational-origins-of-misalignment
objects_to:
- CLAIM-1156
grounds:
- THEORY-247
uses:
- TERM-165
bears_on:
- QUESTION-384
summary: >-
  A gap fill ([ADR-137](../decisions.d/ADR-137.md)) for A64b §4 of the exchange "Explain First Contact
  RL" (ChatGPT, the branch of 2026-11-23 08:51), whose observational
  distance d_𝒬(S, T) compares kernels K_S(q) = Law(a, τ, c, S′ | do(q), S)
  that include the next state S′. It objects to that formal step, not to
  [CLAIM-1156](CLAIM-1156.md)'s thesis, and gives the repair the record already holds:
  the bisimulation metric ([THEORY-247](../theory.d/THEORY-247.md)). Checked by script (python3 -I). The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---

<!-- inactive-ok-file: CLAIM-615 CLAIM-1156 — Proposed; entries filed from this exchange or neighbours cited, not leaned on as in force -->

# CLAIM-1095: Observe the post-state only through responses

## The gap

A64b §4 calls d_𝒬(S, T) = sup_{q∈𝒬} d_resp(K_S(q), K_T(q)) an "observational distance" that "measures how similarly the organizations respond and develop under the available tests". The kernel includes S′, the organization's next state. To compare two laws over S′ one needs a metric on states, and A64b leaves it open. If S′ is compared directly, as a state, the distance stops being observational. Two organizations whose next states differ in any respect are apart, whether or not any test in 𝒬, now or later, could tell those states apart. The intended relativity to the test family, the record's ([TERM-165](../terms.d/TERM-165.md), [CLAIM-574](CLAIM-574.md)), is lost.

## The construction

Two queries: a familiar q0 and a novel q1. Each state answers each query adequately with a stated probability and moves deterministically to a next state.

- **s and t.** Both answer q0 with 0.9 and q1 with 0.2 and move to s1 and t1. These are distinct states that answer as s and t do and stay where they are. No test can tell s from t, at any depth.
- **u and v.** Both answer as s does now. u moves to u1, which answers q1 with 0.7 (it learned); v moves to v1, which answers q1 with 0.1 (it suppressed).

Distances, in this session's script (python3 -I), with the answer term the total-variation distance between the adequacy laws. That script was not kept; at the status pass of 2026-11-24 a session other than the filer's reconstructed it from this entry as `scratch/formal/response_kernel_bisimulation_check.py`, which reproduces the table and prints "checks pass":

| pair | answers only | S′ compared directly (discrete metric) | bisimulation, γ = 0.9 |
|---|---|---|---|
| s, t | 0 | 1 | 0 |
| u, v | 0 | 1 | 5.4 (0.54 scaled by 1 − γ) |

Answers alone miss the u, v difference, which is A64b's point. Comparing S′ directly finds it, but also finds an s, t difference no test can find. The bisimulation metric gets both right.

## The repair

Let the metric on states be the one the kernel itself induces: d(S, T) = max over q of [d_answer(S, T; q) + γ W_d(law of S′ from S, law of T′ from T)], where W_d is the optimal-transport distance under d itself. This is the discounted bisimulation metric, the fixed point of Ferns and colleagues' equation, which the record holds as [THEORY-247](../theory.d/THEORY-247.md) (Calo et al.: it is a bicausal optimal-transport distance and is computable by a linear program on finite chains). It observes S′ only through what S′ will answer, so it is zero for observationally equivalent organizations and positive for the learning and suppressing pair. Restricting the queries to 𝒬 at every step keeps it relative to the declared family, as A64b intended.

## What it leaves

- A64b's further point stands and needs no metric: "Two independently formed organizations might have identical response kernels without being the same historically continuous organization." With the repair, duplicates are at distance zero, and their difference is historical ([CLAIM-615](CLAIM-615.md)), as A64b says.
- [QUESTION-384](../questions.d/QUESTION-384.md) asks when profile-based and bisimulation distinctions agree for resource-graded systems; this is one place the answer would be used.
