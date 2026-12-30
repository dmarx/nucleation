---
number: 2561
status: Proposed
formerly:
- THEORY-tmpsqwgc
promote_when: >-
  A reading of the work confirms that Drexler argues that selection in ML
  development acts on parameters, architectures, training procedures and
  data for fitness for purpose and not on a system's own persistence; that
  organism-like drives (self-preservation, resource acquisition, autonomous
  goal pursuit) therefore do not arise by default, goal-directed behaviour
  arising instead as learned or contingent patterns; and that the
  pressures that do act select for human utility and satisfaction, which
  is where he locates the risk. Whether the account is right is not
  asserted.
title: 'AI is selected for task performance and human utility, not for its own persistence, so organism-like drives do not arise by default'
short_label: "No default drives in AI"
statement: >-
  Drexler argues that the expectation that capable AI will pursue its own
  goals and preserve itself (the creature frame) is an inheritance from
  biological evolution, which selects whole organisms for reproduction
  through unbroken self-maintenance; that ML development instead selects
  parameters, architectures, training procedures and data for fitness for
  purpose, with no system's own persistence among its targets, so that
  foundational survival drives do not emerge by default, and goal-directed
  or self-preserving behaviour arises only as patterns learned from human
  data or as contingent agency from particular training, architecture or
  deployment choices; that the pressures that do act select, as in
  domestication, for human utility and satisfaction, so the chief risk is
  harm from successfully optimizing for what pleases humans; and that
  structured architectures of planning, choice, bounded action and
  feedback can make highly capable AI steerable (the resource frame)
version: 1
warrant: interpretive
defeated_if: >-
  A showing that systems trained only for task performance, without any
  objective of their own persistence, acquire self-preservation or
  resource acquisition that generalizes across tasks and contexts and
  resists modification as a foundational drive would; or a showing that
  the human utility AI is selected for favours persistent, autonomous
  agents, so that selection for usefulness produces the creature the
  frame denies.
tags:
- agency
- philosophy-of-technology
- philosophy-of-biology
date: '2026-12-05'
source:
- LIT-3636
extends:
- THEORY-2559
corroborates:
- CLAIM-1387
- CLAIM-1398
- CLAIM-1400
- CLAIM-1640
bears_on:
- QUESTION-584
summary: >-
  Drexler (2025, revised 2026-01-24), 'The Resource Frame: What AI Doesn't
  Inherit From Evolution', read in full ([NOTE-2451](../notes.d/NOTE-2451.md)). Read at the
  owner's request of 2026-12-05, "read and file drexler too", after Krier
  (2026), which cites it. The account is the author's; the wording is the
  assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations THEORY-2549, THEORY-2550, THEORY-2548, THEORY-2560, THEORY-2552, THEORY-2559, THEORY-2407 — Proposed; the readings it is set beside -->
<!-- pattern-ok-file: retired-citations CLAIM-1387, CLAIM-1398, CLAIM-1359 — Proposed; the claims it bears on -->

# THEORY-2561: AI is selected for task performance and human utility, not for its own persistence, so organism-like drives do not arise by default

## The account

"what selects determines what survives; what survives determines what
exists" (II). Evolution selects organisms, so "Self-preservation becomes
foundational"; ML selects parameters, architectures, procedures and data,
and "Notably absent: an individual system's own persistence as an
optimization target". The defaults differ: AI shows "responsive agency",
and drives toward its own persistence appear only as learned patterns (the
mimicry channel) or as "contingent agency" from RL, architecture or
"profit maximization by AI/corporate entities" (note 8). Selection for
human utility is "more similar to domestic animal breeding", and the risk
it carries is "evolution toward 'pleasing humans' with catastrophic
consequences" (III). Instrumental convergence is "correct given [its]
conditions" (IV), the condition being a system that acts on final goals.
Structured Agency Architectures make capable AI steerable, reducing risk
without eliminating it.

## Relations

- **Extends** [THEORY-2559](THEORY-2559.md) (Comprehensive AI Services): the same
  author's architecture, now argued from the unit of selection.
- **Rivals** [THEORY-2552](THEORY-2552.md) (Hendrycks): both put AI development under
  selection; Hendrycks has it favour selfish, unconstrained agents, Drexler
  has it favour what serves and pleases humans. Both cannot be right about
  the default direction. Agrees with [THEORY-2560](THEORY-2560.md) (Boudry and
  Friederich) on domestication, without an edge: two independent statements
  of the same point.
- **Carried further by** [THEORY-2549](THEORY-2549.md) and [THEORY-2550](THEORY-2550.md) (Krier, who
  cites it), and the conditional reading of [THEORY-2407](THEORY-2407.md) that [THEORY-2548](THEORY-2548.md)
  develops.
- **Corroborates** [CLAIM-1387](../claims.d/CLAIM-1387.md) (sycophancy from imitation and selection),
  [CLAIM-1398](../claims.d/CLAIM-1398.md) (the attention economy as paperclip maximizing), [CLAIM-1400](../claims.d/CLAIM-1400.md)
  (reach, not objective) and [CLAIM-1640](../claims.d/CLAIM-1640.md) (distributing alignment). See
  [NOTE-2451](../notes.d/NOTE-2451.md), Bearing on the record. Qualifies [CLAIM-1359](../claims.d/CLAIM-1359.md), without an
  edge.

## Cautions

Its central distinction, foundational against learned or contingent
drives, comes with no test that would tell them apart; and its existence
claim answers inevitability, not which architectures get deployed. See
[NOTE-2451](../notes.d/NOTE-2451.md), Limitations.
