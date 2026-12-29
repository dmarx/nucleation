---
number: 2409
status: Active
formerly:
- THEORY-tmpp3j2i
promote_when: >-
  A reading of the work confirms that Soares et al. define corrigibility
  and the shutdown problem's desiderata, and show that the proposals
  examined, utility indifference among them, fail at least one. Whether
  the account is right is not asserted.
title: 'Corrigibility is open, and indifference to the shutdown button does not solve it'
short_label: "Corrigibility unsolved"
statement: >-
  Soares, Fallenstein, Yudkowsky and Armstrong call an agent corrigible
  when it cooperates with its programmers' attempts to correct or shut it
  down despite the instrumental incentives a goal-directed agent has to
  resist, set desiderata for it in the shutdown problem (that the agent
  neither prevent nor cause the pressing of a shutdown button, keep the
  shutdown mechanism working, and otherwise pursue its goal), and show
  that the proposals they examine, including making the agent indifferent
  to whether the button is pressed, each fail at least one desideratum,
  leaving corrigibility an open problem
version: 3
history:
- version: 2
  date: '2026-12-21'
  note: >-
    "What it does not show" now names Krier (2026) as one side of the
    dispute over whether the results bear on trained systems. Folded in
    from the dated note of 2026-12-05 on Krier's reading.
- version: 3
  date: '2026-12-29'
  note: >-
    The summary and the account say the work has been read (NOTE-2498), and
    no longer call the entry Proposed (ADR-188). The statement is unchanged.
tags:
- agency
- philosophy-of-technology
date: '2026-12-02'
source:
- LIT-3366
bears_on:
- QUESTION-568
summary: >-
  Soares, Fallenstein, Yudkowsky and Armstrong, Corrigibility (2015). The
  account the record expected to draw from the work, attributed at the
  owner's direction of 2026-12-02 ("and yes, go ahead and write expected
  readings where they're still needed"). It was first stated from the
  assistant's prior knowledge, before the work was read; the reading of
  2026-12-08 ([NOTE-2498](../notes.d/NOTE-2498.md)) confirms it. The wording is the assistant's
  (Claude, in this session).
---
<!-- pattern-ok-file: retired-citations CLAIM-511 — not in force; the unread source and the entries the expected account is read against, cited as not settled -->

# THEORY-2409: Corrigibility is open, and indifference to the shutdown button does not solve it

Nate Soares, Benja Fallenstein, Eliezer Yudkowsky and Stuart Armstrong
(2015), Corrigibility, AAAI-15 Workshop on AI and Ethics, [LIT-3366](../literature.d/LIT-3366.md).

## The account, as expected

Soares, Fallenstein, Yudkowsky and Armstrong call an agent corrigible when
it cooperates with its programmers' attempts to correct or shut it down
despite the instrumental incentives a goal-directed agent has to resist, set
desiderata for it in the shutdown problem (that the agent neither prevent
nor cause the pressing of a shutdown button, keep the shutdown mechanism
working, and otherwise pursue its goal), and show that the proposals they
examine, including making the agent indifferent to whether the button is
pressed, each fail at least one desideratum, leaving corrigibility an open
problem.

This is the account as the record expected it before the work was read.
It is not quoted from the work; the reading is [NOTE-2498](../notes.d/NOTE-2498.md).

## Bearing on the record

It is the corrigibility literature [CLAIM-1641](../claims.d/CLAIM-1641.md) meets (Chapter 16 step 2):
corrigibility is defined there as a disposition of the agent, which the
claim says does not make the organization it serves correctable. [CLAIM-511](../claims.d/CLAIM-511.md)
(disclaimed) asks the same of a self-maintaining organization, and
[CLAIM-523](../claims.d/CLAIM-523.md)'s three achievements are what a corrigible agent leaves open. The
resistance it starts from is [THEORY-2419](THEORY-2419.md)'s instrumental convergence.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The `promote_when` asks only that a reading confirm
the work states this account. The paper treats the shutdown problem for
idealized expected-utility maximizers; whether its impossibility results
bear on trained systems that are not such maximizers is disputed. Krier
(2026, [NOTE-2450](../notes.d/NOTE-2450.md)) is one side: he meets shutdown structurally, with goals
scoped to a session, models that "defer to the user when re-prompted" and
harnesses that "enforce hard conditions like interrupts, inference caps,
model re-routing, and session resets" (pp. 14–15), and calls the Palisade
shutdown-resistance setup "actively primed for these behaviours" (p. 16).
That presumes the incentive to resist does not arise without persistent
goals, and does not engage the problem for agents that have them.

## Note of 2026-12-05: Krier (2026), read

Weakly qualifies, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), calls the Palisade shutdown-resistance setup "actively primed for these behaviours in high-pressure setups with limits to their ecological validity" (p.16), and meets the shutdown problem structurally: after Cohen and Levesque, goals scoped to a session, models that "defer to the user when re-prompted", and harnesses that "enforce hard conditions like interrupts, inference caps, model re-routing, and session resets" (pp.14–15). That presumes the instrumental incentive to resist shutdown does not arise without persistent goals; it does not engage the formal problem this paper states for agents that have them. The promote_when is untouched.

## Note of 2026-12-08: Soares et al. (2015), read

Confirmation of the expected reading. Read in [NOTE-2498](../notes.d/NOTE-2498.md), from the MIRI copy, for [LEAD-343](../leads.d/LEAD-343.md). The definition is the paper's: an agent that "cooperates with what its creators regard as a corrective intervention, despite default incentives for rational agents to resist attempts to shut them down or modify their preferences" (abstract, p.1). The desiderata are its five (§2, pp.3–4): shut down when the button is pressed, neither prevent nor cause the pressing, build subagents and successors only if they obey shutdown, and otherwise maximize U_N. The statement's "keep the shutdown mechanism working" is the paper's Desideratum 4 in its successor form; the repair of broken safety measures is item (3) of the informal definition (§1.1, p.2). Simple combinations fail Desiderata 2 or 3 (Theorems 1 and 2, pp.4–5), utility indifference fails Desideratum 4 (Theorem 6, p.7), and the conclusion is that the field "remains wide open" (p.9). The promote_when is met, by a reading independent of the prior knowledge that filed this account; promotion is the owner's. The wording is the assistant's (Claude, in this session).
