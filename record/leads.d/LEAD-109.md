---
number: 109
status: Done
formerly:
- LEAD-tmpiq281
title: 'Settle whether a fixed level and target can have several self-consistent factorizations into agents'
short_label: "Settle agent splits"
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09: its criterion was met by derivation, construction or reading.
stage: idea
delegation: agent
urgency: medium
method:
- formal
- conceptual
tags:
- agency
- individuation
- novelty-unchecked
date: '2026-11-19'
line:
- distributed-agency
advances:
- CLAIM-168
- CLAIM-170
- CLAIM-174
summary: >-
  Named in [CLAIM-170](../claims.d/CLAIM-170.md). Filed by the backlog audit of 2026-11-19.
---
<!-- pattern-ok-file: retired-citations CLAIM-170 — Proposed; cited in the backlog audit of 2026-11-19 -->
<!-- pattern-ok-file: retired-citations CLAIM-157 — Proposed; the admission test's first condition, cited in the note of 2026-11-22 -->
<!-- pattern-ok-file: retired-citations CASE-369, CLAIM-963 — new in this contribution; the study and finding of 2026-11-22 -->

# LEAD-109: Settle whether a fixed level and target can have several self-consistent factorizations into agents

## What it would do

Construct a case with two, or argue uniqueness.

Where the record names it:

- [CLAIM-170](../claims.d/CLAIM-170.md): "says itself that whether a fixed level and target can have
  several self-consistent factorizations is the objection's open part"

## What would count

Either closes the objection's open part.

## Note of 2026-11-22: carried out

Carried out as a delegated lead (branch
`claude/lead-109-factorization-uniqueness`). A level and target were
modelled as a fixed coupling matrix over regimes, a factorization as a
partition, and the admission test's first condition
([CLAIM-157](../claims.d/CLAIM-157.md), [CLAIM-154](../claims.d/CLAIM-154.md)) as a
near-decomposable gap. [CASE-369](../cases.d/CASE-369.md) enumerates it and
[CLAIM-963](../claims.d/CLAIM-963.md) states the result: at a fixed level and target
the self-consistent factorizations form a *nested* hierarchy of
coarsenings of a unique finest partition — several can coexist, but two
never *crosscut* (disagree on co-grouping strongly-coupled regimes), not
even under exact symmetry. So the objection's open part is answered in
the direction that defends [CLAIM-170](../claims.d/CLAIM-170.md): its `defeated_if`,
read as a crosscut, is not met. What remains open is the grain (a regime
as its own agent or part of a larger one), which the level and target as
stated do not fix; three ways to treat that are filed as the owner's call
in [CLAIM-963](../claims.d/CLAIM-963.md). Not covered: directed or time-lagged coupling
(a demonstration there would strengthen or qualify the result), and a
faithful computation of tests 2–3 on dynamics rather than stipulated
per-block verdicts. Status and stage left for the owner.

## Note of 2026-12-09: done

Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met by derivation, construction or reading. Evidence: [CASE-369](../cases.d/CASE-369.md), [CLAIM-963](../claims.d/CLAIM-963.md): nested, never crosscutting. What remains: Grain is owner's; directed coupling. Further work on it would be a new lead.
