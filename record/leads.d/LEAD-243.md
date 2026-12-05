---
number: 243
status: Open
formerly:
- LEAD-tmp5l71z
title: 'Build a multi-agent environment in which cooperation can change the participants'' capacities and dependencies, implicit contracts can form and governance can be revised, and compare regimes matched on joint production and ordinary behaviour by their responses to withdrawal, disagreement, renegotiation and unforeseen contingencies'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
urgency: medium
method:
- formal
- operationalization
tags:
- complex-systems
- game-theory
- society-and-governance
- novelty-unchecked
date: '2026-11-24'
line:
- dependence-and-domination
- organizational-normativity
advances:
- CLAIM-1219
- CLAIM-1284
- CLAIM-1244
- CLAIM-1316
summary: >-
  A22 §21 and A24 §23 of the exchange "Memes, Contracts, and Systemic
  Normativity" (ChatGPT, 2026-11-24). A22: "a minimal distributed system in
  which processes learn one another's behavior and specialize
  accordingly", permitting "implicit contractual relationships to emerge
  without pre-specifying who owes what to whom". A24: "the environment
  must allow the relationships to alter the participants' subsequent
  capabilities and options. A standard repeated social dilemma with fixed
  action sets would not capture the full mechanism." The result sought:
  "two organizations with matched cooperation scores and ordinary behavior
  but different responses to withdrawal, disagreement or unexpected
  contingencies." The wording is A's (ChatGPT, in the exchange 'Memes,
  Contracts, and Systemic Normativity'); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1219 CLAIM-1284 CLAIM-1244 CLAIM-1316 CLAIM-364 — Proposed; the claims filed with this from A20–A24 it would test, and the held equivalence claim -->

# LEAD-243: Build a multi-agent environment in which cooperation can change the participants' capacities and dependencies, implicit contracts can form and governance can be revised, and compare regimes matched on joint production and ordinary behaviour by their responses to withdrawal, disagreement, renegotiation and unforeseen contingencies

## The plan

A22 §21 and A24 §23 propose the same testbed from two sides. Agents learn
one another's behaviour, specialize, and can lose capacities they stop
using; relationships can come to govern later activity; and some agents can
revise the terms. The regimes to compare, merged from both turns:

| Regime | What distinguishes it |
|---|---|
| Independent / fixed-capacity cooperation | Interaction changes strategies but not independent capacities |
| Reciprocal specialization | Benefits and maintenance costs are shared |
| Unilateral specialization | One agent becomes dependent on another |
| Unaccounted subsidy | One agent compensates for another's failures |
| Fixed norms | Acquired commitments cannot readily be revised |
| Revisable norms / reflexive inquiry | Agents can investigate and renegotiate commitments |
| Protected contestability | Revision channels cannot be disabled unilaterally |

Measures (A24 §23): joint production, maintenance expenditure, independent
capacity, dependency structure (consequences of interrupted supply),
control over revision, demand compatibility, recognition of novel
failures, robustness after perturbation. A22 adds cost allocation and
compliance.

What it would test:

- **[CLAIM-1219](../claims.d/CLAIM-1219.md).** Regimes matched on ordinary behaviour should part
  under the perturbations that claim lists. A22's control: "compare
  genuine accommodation against suppression of conflicting demands".
- **[CLAIM-1284](../claims.d/CLAIM-1284.md).** Norm stability should rise with dependent investment
  while independent capacity falls (A22: "norm stability can increase
  while independent capacity declines").
- **[CLAIM-1244](../claims.d/CLAIM-1244.md).** In the unaccounted-subsidy regime, regulatory
  savings should accrue to the non-maintaining agent while measured harmony
  matches the reciprocal regime (A22: "exploitation-like arrangements can
  persist through successful performance").
- **[CLAIM-1316](../claims.d/CLAIM-1316.md)**, in one respect only: whether cooperation scores
  alone fail to fix the relational properties a moral evaluation would
  need. A24: it "would not demonstrate that the computational processes
  themselves have moral standing, or that the model has derived moral
  norms from first principles."

## What it needs before it is specified

- a capacity dynamics (how unused capacity decays and can be rebuilt),
  such as A20 §6's update rule;
- a definition of when a relationship counts as an implicit contract in
  the environment, by [CLAIM-1219](../claims.d/CLAIM-1219.md)'s probes, fixed before the runs;
- the matching criterion for "ordinary behaviour", stated in advance;
- a perturbation schedule fixed before the comparison, as in the
  record's other matched-behaviour designs ([CLAIM-364](../claims.d/CLAIM-364.md)).

## Note of 2026-11-24: what the record already does, from U32 and A51 of the exchange 'Memes, Contracts, and Systemic Normativity'

<!-- inactive-ok-block: CLAIM-700 CLAIM-1338 — Proposed or new; the executed studies and claims this note checks the lead against, and the owner's thesis it answers -->
Much of what the lead says it needs first is held. A capacity dynamics: [CLAIM-602](../claims.d/CLAIM-602.md) and [CLAIM-675](../claims.d/CLAIM-675.md) (Active, demonstrated; capacity learned by doing and lost to supply that does the work first) and [CASE-343](../cases.d/CASE-343.md)'s decay and rebuilding under funding. Matched-behaviour designs with a perturbation schedule fixed in advance: [CASE-161](../cases.d/CASE-161.md) and [CASE-412](../cases.d/CASE-412.md). A22's control, "genuine accommodation against suppression of conflicting demands": [CASE-397](../cases.d/CASE-397.md) (excision scores perfectly on two scorecards of three). The unaccounted-subsidy regime: [CLAIM-700](../claims.d/CLAIM-700.md), argued, not run. What is not held is the lead's centre, implicit contracts forming endogenously among agents and then governing them, which A51 §7 lists as open. Reframe the lead around that, built from the held capacity dynamics, not a new one. The owner's U32 holds that the series' proposed experiments are "largely already satisfied by prior work" ([CLAIM-1338](../claims.d/CLAIM-1338.md)). The note is the assistant's (Claude, in this session); whether to narrow, lower or close the lead is the owner's call. No status change.

## Note of 2026-11-25: one directed edge of the environment, from the manuscript governance-of-becoming

The manuscript's Article 3 (G3.5) and Article 4 (G4.3, last item) find one
gap with two numbers: A32 §6's directed tolerances and grant conditions
that "evolve through the history of interaction", which [CLAIM-552](../claims.d/CLAIM-552.md)'s note of
2026-11-24 records as proposed and not constructed (the audit of what was left out (2026-11-25), B2). That is one
directed edge of the environment this lead asks for, in which implicit
contracts form without "pre-specifying who owes what to whom". It is held
as [LEAD-268](LEAD-268.md), which extends [CASE-421](../cases.d/CASE-421.md)'s forager to learned tolerances
with a fixed-threshold control. Done first, it would give this lead's
environment one component whose terms are learned and not supplied. No
change of status or stage. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.
