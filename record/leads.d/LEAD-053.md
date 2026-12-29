---
number: 53
status: Open
formerly:
- LEAD-tmp92u7x
title: 'Find a non-arbitrary way to choose the constraint set for an agent''s regulatory capacities'
short_label: "Choose agent constraints"
version: 5
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09: its criterion was met by derivation, construction or reading.
- version: 4
  date: '2026-12-09'
  note: >-
    Reopened at the owner's word of 2026-12-09: its criterion is met only if the rule is adopted, and the boundary choice between CLAIM-915 and CLAIM-917 is the owner's, not yet made.
- version: 5
  date: '2026-12-22'
  note: >-
    metadata; `blocked_on` names the owner's ruling this lead's notes
    leave open (the owner-waits study)
stage: idea
delegation: agent
urgency: medium
blocked_on:
- the owner's ruling on the agent's boundary, CLAIM-917 (narrow) or CLAIM-915 (wide)
method:
- conceptual
- formal
tags:
- agency
- self-governance
- novelty-unchecked
date: '2026-11-19'
line:
- will-organization
advances:
- CLAIM-099
summary: >-
  Named in [ARG-007](../arguments.d/ARG-007.md). Filed by the backlog audit of 2026-11-19.
---
<!-- pattern-ok-file: retired-citations CLAIM-917, CLAIM-915 — new, filed under LEAD-053 on 2026-11-22 -->

# LEAD-053: Find a non-arbitrary way to choose the constraint set for an agent's regulatory capacities

## What it would do

Propose a rule for choosing the set and test it on the record's cases.

Where the record names it:

- [ARG-007](../arguments.d/ARG-007.md): "gives no non-arbitrary way to choose the maintenance
  constraints"

## What would count

A rule meets [ARG-007](../arguments.d/ARG-007.md)'s weakest step.

## Note of 2026-11-22: carried out by a delegated lead worker

Done, on the branch claude/lead-053-maintenance-rule:

- **The rule**, [CLAIM-916](../claims.d/CLAIM-916.md) (Proposed): K holds the constraints that
  realize the named capacity and every constraint they depend on for their
  production ([TERM-070](../terms.d/TERM-070.md)), each at the least level at which what depends on
  it is still produced, with a union over substitutable routes. Two
  thresholds are ruled out with reasons: the separatrix (K becomes its own
  kernel) and any positive level (never left by decay).
- **The one choice it leaves**, the agent's boundary, filed as two
  alternatives for the owner: narrow, [CLAIM-917](../claims.d/CLAIM-917.md) (an outside-produced
  dependency is a condition), and wide, [CLAIM-915](../claims.d/CLAIM-915.md) (it is a member of
  K).
- **The test**, [CASE-342](../cases.d/CASE-342.md) (executed-study), on [CASE-036](../cases.d/CASE-036.md) as a finite toy
  with a computed viability kernel, and on [CASE-111](../cases.d/CASE-111.md), [CASE-112](../cases.d/CASE-112.md) and
  [CASE-227](../cases.d/CASE-227.md). On Northstar the operative trajectory leaves K while the
  regime and its criteria hold; a stipulated K ([CLAIM-195](../claims.d/CLAIM-195.md)'s route) sees
  nothing. Script and tests in scratch/studies/lead-053/.

Remaining: the owner's choice between the two readings; and a test on a
documented case whose dependencies are measured, not stated ([CASE-135](../cases.d/CASE-135.md) or
[CASE-176](../cases.d/CASE-176.md) are candidates). [ARG-007](../arguments.d/ARG-007.md)'s "What would count" is met if the rule
is adopted, up to the boundary choice. The status and stage are the
owner's.

## Note of 2026-12-09: done

Marked Done at the owner's word of 2026-12-09, in the closing of the leads whose own "What would count" the triage of that date found met: its criterion was met by derivation, construction or reading. Evidence: [CLAIM-916](../claims.d/CLAIM-916.md) rule, [CASE-342](../cases.d/CASE-342.md) test. What remains: Owner's boundary choice ([CLAIM-915](../claims.d/CLAIM-915.md) vs [CLAIM-917](../claims.d/CLAIM-917.md)); a measured case. Further work on it would be a new lead.

## Note of 2026-12-09: reopened

Reopened at the owner's word of 2026-12-09, after the check of that date found the closing premature. The rule, [CLAIM-916](../claims.d/CLAIM-916.md), meets [ARG-007](../arguments.d/ARG-007.md)'s weakest step only if it is adopted, up to the choice of the agent's boundary: [CLAIM-917](../claims.d/CLAIM-917.md) (narrow) or [CLAIM-915](../claims.d/CLAIM-915.md) (wide). Neither is ruled. The lead waits on that ruling. The closing note above stands as the record of the work done.
