---
number: 16
status: Active
title: 'Readiness and slack'
slug: readiness
version: 1
date: '2026-12-21'
summary: >-
  what it takes to keep, reach and pay for capacities whose value lies in rare circumstances —
  readiness as response capability, slack and reconfiguration slack as different reserves, the
  resource threshold of a transition and its obstructions, and budget rules that remove options
  no one chose to give up ([ADR-073](../decisions.d/ADR-073.md)). When transient support can be withdrawn is a line of its
  own ([ADR-087](../decisions.d/ADR-087.md))
---

# LINE-016: Readiness and slack

## What the line asks

Some capacities earn their keep only in rare circumstances: a heavy rescue
squad, a fallback service, the ability to reorganize. Ordinary operation
seldom calls on them, so ordinary records show them idle. The line asks
what it takes to keep such a capacity, to reach it when it is needed and
to pay for it, and why the usual ways of budgeting lose it. Its scope is
readiness as response capability, slack and reconfiguration slack as
different reserves, the resource threshold of a transition and its
obstructions, and budget rules that remove options no one chose to give up
([ADR-073](../decisions.d/ADR-073.md)). Its working questions ask under what funding rules allocating
by observed activity loses rare capabilities, and what evidence can tell a
warranted reserve from wasteful redundancy.

When transient support can be withdrawn is a line of its own,
`transient-support` ([ADR-087](../decisions.d/ADR-087.md)).

## Where it stands

The line's spine is held, nearly all of it on demonstrated warrant.
Readiness is defined per contingency, as the probability of an effective
response within its deadline. The root result is that the threshold for
reaching a configuration can exceed what holding it costs. A budget that
follows observed use loses transitions that need slack, and rare
capabilities, without anyone deciding so and with no sign in routine
output. Low use is not by itself evidence of waste, and reserve and
redesign are complementary. Around the spine, a ring of offered,
interpretive claims carries the mechanism into other settings.

## Read more

The line told at length for a reader outside the record is [EXEC-022](../summaries.d/EXEC-022.md). Its
questions and members are listed in the line's map.
