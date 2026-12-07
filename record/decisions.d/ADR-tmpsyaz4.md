---
status: Active
title: "Say when a planned filing is dropped, and why, in the turn it is dropped"
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Adopted at the owner's word of 2026-12-07, "adopt the six
    working-practice ADRs".
tags:
- mechanism
date: '2026-12-07'
summary: >-
  A filing the assistant or a worker planned, announced or began and then
  does not make is reported in the same turn, with the reason. Rejected:
  dropping it silently, as a LEAD was dropped on 2026-12-07.
---

# ADR-tmpsyaz4: Say when a planned filing is dropped, and why, in the turn it is dropped

## Context

Planning a LEAD for the membership sweep, the assistant found that the
LEAD scheme's advances field refused it, and moved the work into an ADR's
Consequences and a checklist without saying so; it surfaced only because
the owner asked (the devlog note of 2026-12-07, 00:21). The owner, of the
recommendation: "definitely."

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07, and the owner
answered its recommendations on 2026-12-07 (the RETRO quotes the answers).
At the owner's review of the first filing (dmarx/nucleation#1008), each
practice is its own decision, since none is expected to change with
another: "grouping should be an indicator that we suspect that future
changes would impact all members of the group together."

## Decision

When a filing that was planned, announced or begun is not made, the turn
in which that is decided says so and why: in the reply, and in the Filed
block when the regime of [ADR-127](ADR-127.md) is on. A worker's report does the same.

## Alternatives considered

- **Report it at the end of the batch.** Too late for the owner to
  redirect it.
- **Status quo.** A silent drop is found only if the owner asks.

## Consequences

Replies and reports gain a line when a plan changes. Whether
record-maintenance work gets a home of its own is left to the owner.
