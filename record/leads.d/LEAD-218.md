---
number: 218
status: Open
formerly:
- LEAD-tmp6gz07
title: 'Model the query-induced capability trap: a questioner whose sampling of queries is reinforced by observed passes and a target that maintains capacities in proportion to how often they are queried, against a questioner with independently generated stress tests, measuring whether the sampled family narrows and readiness for an unasked query decays'
short_label: "Model the query trap"
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: metadata
stage: specified
delegation: agent
method:
- formal
tags:
- society-and-governance
- operations-research
- novelty-unchecked
date: '2026-11-23'
line:
- readiness
advances:
- CLAIM-1054
- QUESTION-395
summary: >-
  A gap fill ([ADR-137](../decisions.d/ADR-137.md)) for A50 §7 of the exchange "Explain First Contact RL"
  (2026-11-23), whose query-induced capability trap ([CLAIM-1054](../claims.d/CLAIM-1054.md))
  asserts that query and response strategies "co-adapt" without a model:
  A50's query update G is left unspecified. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---


# LEAD-218: Model the query-induced capability trap: a questioner whose sampling of queries is reinforced by observed passes and a target that maintains capacities in proportion to how often they are queried, against a questioner with independently generated stress tests, measuring whether the sampled family narrows and readiness for an unasked query decays

## The idea

A target holds capacities c_1, …, c_n, each learned by use and decaying
with disuse (the dynamics of [CLAIM-602](../claims.d/CLAIM-602.md)), under a budget that falls with
what was spent, as in [CLAIM-577](../claims.d/CLAIM-577.md). A questioner samples queries from ρ_t,
each query exercising some capacities. Three questioners:

- **Reinforced:** ρ_{t+1} shifts weight toward queries the target passed,
  A50's "Its success under repeated questioning reinforces the regulator's
  belief that its tests are adequate".
- **Fixed routine:** ρ fixed on the routine family Q₀ (the lock-in of
  [TERM-164](../terms.d/TERM-164.md) with no query-side adaptation).
- **Anchored:** the routine family plus a fixed share of independently
  generated stress tests, A50's safeguard.

Measures: the entropy and support of ρ_t; readiness ([TERM-115](../terms.d/TERM-115.md)) for an
unasked query q⋆ needing a capacity outside Q₀; the time at which q⋆
becomes unanswerable within its deadline; and the stress-test share that
keeps it answerable.

## What it would settle

Whether the trap's own content, the narrowing of the query family by the
target's success, occurs at all beyond the fixed-family lock-in; and how
large the independent share must be, which is [QUESTION-395](../questions.d/QUESTION-395.md)'s question of
what evidence can tell a warranted reserve from waste when ordinary
operation seldom exercises it.

## Note of 2026-12-09: the exchange "Paper Neighborhood Overview", A8 §7 and A10 §5

A8 §7 of the exchange "Paper Neighborhood Overview" (ChatGPT, 2026-12-09)
names this lead and offers literatures for its design: "Active learning,
exploration–exploitation theory, and streaming bandits could help
specify: How much independent exploration is required. What kinds of
queries reveal otherwise hidden deterioration. Whether a fixed
exploration budget is sufficient. How query-selection policies interact
with capability maintenance. When forgetting makes previously detectable
failures undetectable." The third is this lead's anchored questioner, its
stress-test share asked as a budget. A's caution: "standard active
learning assumes a fixed target, whereas Nucleation is often concerned
with targets that develop in response to being interrogated", which this
lead's target, keeping capacities in proportion to how often they are
queried, already is.

A10 §5 adds the adversarially robust streaming literature, on inputs that
depend on a system's earlier outputs, and says it "would help separate
failures caused by limited memory from failures caused by the coupling of
a system to an adaptive environment". For this lead that suggests a
control: the same target under the reinforced questioner with an
unbounded capacity budget, so that narrowing caused by the coupling can
be told from decay caused by the budget. No work is read and none is
named for the bandit or exploration parts. No change proposed. The note
is the assistant's (Claude, in this session), reporting A's (ChatGPT's)
text.
