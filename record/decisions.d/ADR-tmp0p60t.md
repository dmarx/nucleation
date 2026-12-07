---
status: Active
title: "Open an entry before stating its voice, kind or membership"
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Adopted at the owner's word of 2026-12-07, "adopt the six
    working-practice ADRs".
tags:
- record
date: '2026-12-07'
summary: >-
  A statement about an entry (whose voice it is, what kind of thing it is
  or its source is, which works it belongs to) is made from the entry
  opened and read, not from a search hit or memory. Extends [ADR-154](ADR-154.md)'s rule
  for "not on the record" to every statement about an entry.
---

# ADR-tmp0p60t: Open an entry before stating its voice, kind or membership

## Context

Three statements about entries were made from search hits or memory and
were wrong: [CLAIM-1212](../claims.d/CLAIM-1212.md) and [CLAIM-1239](../claims.d/CLAIM-1239.md) were called the owner's when their
wording is A's; Kuehn's paper ([LIT-2048](../literature.d/LIT-2048.md)) was called a book; [ARG-266](../arguments.d/ARG-266.md) was
counted a member of a work when only its body quotes the manuscript.

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07, and the owner
answered its recommendations on 2026-12-07 (the RETRO quotes the answers).
At the owner's review of the first filing (dmarx/nucleation#1008), each
practice is its own decision, since none is expected to change with
another: "grouping should be an indicator that we suspect that future
changes would impact all members of the group together."

## Decision

Before stating an entry's voice, kind or membership, open the entry and
read the field or passage that says it. A search hit or a memory is a
lead, not a finding. [ADR-154](ADR-154.md) says this for "not on the record"; it holds
for every statement about an entry.

## Alternatives considered

- **Trust the search.** A grep matches a mention as readily as a
  membership.
- **Status quo.** Each error was caught, but by the owner or on a second
  look.

## Consequences

A statement costs a read. Errors of this kind should stop reaching the
owner.
