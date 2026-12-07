---
number: 1115
status: Active
formerly:
- CLAIM-tmpj15c6
title: 'Question and answer sets need a composition rule'
statement: >-
  At one budget, the questions an agent can formulate and the answers it can
  attain once a question is supplied do not fix which question–answer pairs
  it can attain together, but their budget-indexed families do when the
  costs of formulating and answering compose by a declared rule; what is
  left over is the rule, and where the way a question is formulated changes
  what answering it costs, not even the least costs fix it
version: 3
history:
- version: 2
  date: '2026-11-24'
  note: >-
    The check kept and rerun, at the owner's word of 2026-11-24 ("handle
    the fixes for the twelve ... use your best judgement", under the
    dialectic regime; ADR-057, status-review README section 2, which
    asks that a computation behind a ruling be in a script with controls
    that someone else reruns): the filer's script of 2026-11-23 was not
    kept, so a session other than the filer's reconstructed the four
    constructions and the check on A58's two relations from the entry
    alone, as scratch/formal/inquiry_frontier_constructions_check.py
    with a negative control, and ran it with python3 -I: every
    construction reproduces and it prints "checks pass". The derivation
    section says so. No change of title.
- version: 3
  date: '2026-11-24'
  note: >-
    Promoted to Active at the same word (ADR-057): it has no premise,
    the term it uses, TERM-092, is Active, no objection targets it,
    nothing meets its defeated_if (the rerun of the four constructions
    reproduces them), and the constructions were re-derived and checked
    by a session other than the filer's. The Standing section says so.
role: thesis
warrant: demonstrated
defeated_if: >-
  Budget-indexed query and conditional answer frontiers, with an additive
  rule declared, that fail to fix the jointly attainable pairs at some
  budget; or a rerun of the four constructions below that does not reproduce
  them.
tags:
- mathematics
- operations-research
- epistemology
date: '2026-11-23'
line:
- learning-and-inquiry
- realizability
works:
- governance-of-becoming
- organizational-origins-of-misalignment
uses:
- TERM-092
complements:
- CLAIM-1025
summary: >-
  The assistant's gap fill for A58 §2 of the exchange "Explain First Contact RL" (2026-11-23). A58 says the
  joint inquiry relation "cannot be reconstructed from two independent
  frontiers" and proves it with two relations that share their projections.
  That shows only that a relation is not its projections; an answer frontier
  indexed by question already tells A58's pair apart. The gap is what the
  irreducibility does rest on. Four constructions, checked with python3 -I:
  one budget does not fix the joint pairs; the frontiers at every budget do,
  under an additive rule; the rule itself (sequential against parallel)
  matters; and when the formulation chosen changes the cost of answering,
  least costs overstate what is jointly attainable. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1016 — Proposed; the claim this supports, its argument, the authorization fill and the bounds filed from A52 and A54 -->

# CLAIM-1115: Question and answer sets need a composition rule

## The gap

A58 §2: "the inquiry frontier cannot be adequately described by separately
listing its query and answer components", shown by 𝓕_1 = {(q_1, a_1),
(q_2, a_2)} and 𝓕_2 = {(q_1, a_2), (q_2, a_1)}, equal projections onto
Q and onto A. True, and true of every relation. A58 itself defines the
answer frontier per question; indexed so, 𝓕_1 and 𝓕_2 differ already (the
check below). The argument the claim needs is §1's, the shared budget, and
it was not worked out.

## The derivation

Write c_Q(q) for the least cost of formulating q, c_A(q, a) for the least
cost of producing and evaluating a when q is supplied, Q_ask(B) =
{q : c_Q(q) ≤ B} and A_cond(B) = {(q, a) : c_A(q, a) ≤ B}.

1. **One budget does not fix the joint pairs.** System 1: c_Q = 10,
   c_A = 10. System 2: c_Q = 2, c_A = 10. At B = 12 both have
   Q_ask = {q} and A_cond = {(q, a)}. Under sequential spending the
   joint pairs are those with c_Q + c_A ≤ B: none for system 1 (20 > 12),
   (q, a) for system 2 (12 ≤ 12).
2. **The families over budgets do, under a declared rule.** From Q_ask(B)
   and A_cond(B) for every B the least costs are recovered as the least B at
   which each item appears, and with the additive rule the joint set at every
   B follows. Checked on both systems over B = 0…39: the recovered joint set
   equals the true one at every budget.
3. **The rule matters.** c_Q = c_A = 6, horizon 10: sequential, 12 > 10,
   not jointly attainable; in parallel (the maximum, 6 ≤ 10), attainable. So
   the frontiers with their costs still need the schedule: A58's
   "Parallelism and managerial authorization therefore belong to the inquiry
   frontier itself".
4. **Formulation can change the cost of answering.** Two ways to formulate
   q: one costs 2 and leaves an answer costing 9, the other costs 6 and
   leaves 3. Least costs are 2 and 3, sum 5. True joint cost: 9 (6 + 3).
   At B = 5 and B = 8 the least costs say attainable and it is not; at 9 and
   11 both agree. Where formulating is part of answering, even the
   budget-indexed frontiers overstate the joint set, and the relation must be
   stated over processes, as A58's 𝓕 is.

The check is a short script run with `python3 -I` on 2026-11-23; it printed
each result above, and that the indexed answer frontiers of A58's 𝓕_1 and
𝓕_2 differ. That script was not kept. At the status pass of 2026-11-24 a
session other than the filer's reconstructed it from this entry alone as
`scratch/formal/inquiry_frontier_constructions_check.py`, with a negative
control (two routes whose cost of answering does not depend on the route of
formulation, where least costs give the joint set at every budget), and ran
it with `python3 -I`: it reproduces all four constructions and A58's pair,
and prints "checks pass".

## Beside the bounds from A52 and A54

[CLAIM-1025](CLAIM-1025.md), filed from A52 §7 and A54 §7 the same day, gives the bounds
the separate frontiers do fix: an outer bound, each process fitting alone,
and an inner bound, the two run one after the other. Constructions 1 and 3
are its organizations in miniature. Construction 4 qualifies its inner
bound: that bound adds the least cost of posing to the least cost of
answering, and holds when the cost of answering does not depend on how the
question was posed. Where it does, the true joint cost can exceed the sum of
the least costs (9 against 5 above), so a question inside the computed inner
bound can still be jointly out of reach.

## What follows

A58's conclusion stands on its §1, not its §2: the joint relation is a site
of its own because the coupling (the composition rule, the schedule, and
what formulating does to answering) is not in either frontier. "Changes to
the coupling between the two processes can expand, contract, or reshape the
frontier even when their separately measured capabilities remain
unchanged" (A58 §3) is construction 1 read the other way. An authorization
stage is one more cost in the same composition ([CLAIM-1016](CLAIM-1016.md)).

## Standing

The assistant's; Active since the status pass of 2026-11-24.

## Note of 2026-11-24: the exchange 'Memes, Contracts, and Systemic Normativity', A53

A53 calls this "one of the strongest mathematical promotion opportunities" and says "The constructions have already been computationally checked." They were, by the filer, with a script the entry reports and the record does not keep. The status-review README asks that a computation behind a ruling be "in a script with controls that someone else re-runs before the ruling". Before one: keep the four constructions as a script under `scratch/formal/` and have it rerun by a session that did not write it. The status-review worklist of 2026-11-24 lists the claim as ready for a ruling; A53's description of its four results is accurate. The note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting either is the owner's call. No status change.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A28 §3 and A30 §4.1

Both manuscript drafts use this claim's first construction (c_Q = 10,
c_A = 10 against c_Q = 2, c_A = 10 at B = 12) accurately. They drop its
other half. A28 §3 says "the capabilities of the questioner and answerer
considered separately do not determine the capabilities of their joint
arrangement", and A30 §4.1 that "Individual capabilities do not determine
joint capability". This claim says that holds at one budget, while "their
budget-indexed families do" fix the joint pairs under a declared
composition rule. The drafts' argument needs only the one-budget half, so
the fix is a qualifying clause in the manuscript, not a change here.
[CLAIM-1597](CLAIM-1597.md) states the premise narrowly. The note is the assistant's
(Claude, in this session). No status change.
