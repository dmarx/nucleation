---
status: Active
title: "When a rule is superseded, search the decisions, skills and briefs for its wording as well as its code, and revise what carries it"
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Adopted at the owner's word of 2026-12-07, "adopt the six
    working-practice ADRs".
tags:
- record
- mechanism
date: '2026-12-07'
summary: >-
  The superseding pull request searches for the old rule's code and for
  its wording under other names, and revises what carries it. Rejected:
  revising only the clauses that cite the rule by code, which missed
  [ADR-104](ADR-104.md)'s caution in [ADR-144](ADR-144.md), [ADR-145](ADR-145.md) and [ADR-147](ADR-147.md).
---

# ADR-tmplulf0: When a rule is superseded, search the decisions, skills and briefs for its wording as well as its code, and revise what carries it

## Context

Superseding [ADR-104](ADR-104.md) with [ADR-tmpwc5v5](ADR-tmpwc5v5.md), the assistant revised the citations
of [ADR-104](ADR-104.md) but not the clauses that carried its caution in other words
([ADR-144](ADR-144.md), [ADR-145](ADR-145.md), [ADR-147](ADR-147.md), the write-manuscript skill's "candidate member
… the owner's call"). A sweep worker met one and held back claims (the
devlog note of 2026-12-07, 03:26).

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07, and the owner
answered its recommendations on 2026-12-07 (the RETRO quotes the answers).
At the owner's review of the first filing (dmarx/nucleation#1008), each
practice is its own decision, since none is expected to change with
another: "grouping should be an indicator that we suspect that future
changes would impact all members of the group together."

## Decision

The pull request that supersedes or revises a rule searches the decisions,
skills and briefs for the rule's code and for its wording under other
names (for [ADR-104](ADR-104.md): "candidate member", "unless the owner adds", "gap
fill"), and revises what carries it in the same pull request. Citing rules
by code ([ADR-tmpqtcdk](ADR-tmpqtcdk.md)) makes the code search sufficient for what is
written from now on; the wording search is for what was written before.

## Alternatives considered

- **Code search only.** Misses every paraphrase written before
  [ADR-tmpqtcdk](ADR-tmpqtcdk.md).
- **Status quo.** A worker obeys whatever clause it meets.

## Consequences

A superseding pull request takes a search more. Its first application is
the next supersession.
