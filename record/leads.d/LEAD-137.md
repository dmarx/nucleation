---
number: 137
status: Done
formerly:
- LEAD-tmpojgj4
title: 'Check on a non-lattice system of coupled agents whether variables chosen for informativeness across a buffer match the gap-isolated block'
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09: its criterion was met in a simulation, run before ADR-tmpzir9r required a pre-registration, so closing it records that the work was done and promotes nothing.
stage: idea
delegation: agent
urgency: medium
method:
- formal
- empirical
tags:
- natural-sciences
- individuation
- information-theory
- novelty-unchecked
date: '2026-11-19'
line:
- distributed-agency
advances:
- QUESTION-065
- CLAIM-157
summary: >-
  Named in [QUESTION-065](../questions.d/QUESTION-065.md). Filed by the backlog audit of 2026-11-19.
---
<!-- inactive-ok-file: CLAIM-157 — Proposed; cited in the backlog audit of 2026-11-19 -->

# LEAD-137: Check on a non-lattice system of coupled agents whether variables chosen for informativeness across a buffer match the gap-isolated block

## What it would do

In a model of coupled agents, compute the variables most informative
across a buffer and the gap-isolated blocks, and compare them.

Where the record names it:

- [QUESTION-065](../questions.d/QUESTION-065.md): "A result for a system that is not a lattice, such as
  coupled agents. It would show that variables chosen for informativeness
  across a buffer match [CLAIM-157](../claims.d/CLAIM-157.md)'s gap-isolated block. Or a local system
  where they diverge."

## What would count

A match extends the lattice result [QUESTION-065](../questions.d/QUESTION-065.md) starts from; a divergence
in a local system answers it the other way and bounds [CLAIM-157](../claims.d/CLAIM-157.md).

## Note of 2026-11-22: carried out

Run as a delegated lead. A non-lattice coupled-agent system was built (a
linear Gaussian VAR(1) on communities laid on a path, random within) and the
two variables were computed and compared across 960 systems
([CASE-375](../cases.d/CASE-375.md)): the variable most informative about the far environment
across a buffer (top canonical correlation) and [CLAIM-157](../claims.d/CLAIM-157.md)'s gap-isolated
block (the leading mode of the region's dynamics). They coincide on a
lattice-like homogeneous boundary (overlap 0.99) and generically diverge off
it (overlap mean 0.74, down to 0.19): the informative variable is a boundary
mode, the block the spread collective mode. The finding is [CLAIM-970](../claims.d/CLAIM-970.md),
which answers [QUESTION-065](../questions.d/QUESTION-065.md) the divergence way and bounds [CLAIM-157](../claims.d/CLAIM-157.md). What
remains: the uniqueness part of [QUESTION-065](../questions.d/QUESTION-065.md) is untouched, and the finding
is shown for one model family with one reading of informativeness
(equal-time); a conditional-information or time-lagged reading, or a nonlinear
system, is left open. Status and stage unchanged; the owner marks the lead.

## Note of 2026-12-09: done

<!-- inactive-ok-block: CLAIM-970 ADR-tmpzir9r — Proposed or new; the evidence the closing cites, and the decision on pre-registration -->
Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met in a simulation, run before [ADR-tmpzir9r](../decisions.d/ADR-tmpzir9r.md) required a pre-registration, so closing it records that the work was done and promotes nothing. Evidence: [CASE-375](../cases.d/CASE-375.md), [CLAIM-970](../claims.d/CLAIM-970.md): diverge off lattice. What remains: Uniqueness part; lagged or nonlinear readings. Further work on it would be a new lead.
