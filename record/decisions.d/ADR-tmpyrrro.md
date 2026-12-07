---
status: Active
title: "An unwanted result in a view is a signal that its query may need refining; prefer fixing the template when the view is the item's only problem"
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
  When a view shows something unwanted, consider the query first: the data
  may need changing instead, or both, but when the view is the only
  problem associated with the item, the fix goes in the view's template.
  Rejected: a fixed rule that views, never data, change (the owner: too
  assertive and definite).
---

# ADR-tmpyrrro: An unwanted result in a view is a signal that its query may need refining; prefer fixing the template when the view is the item's only problem

## Context

Retired entries showed on work pages, and the assistant removed their
works to hide them, erasing the record that they had been members; the
page could filter by status, and now does (dmarx/nucleation#1000; the
devlog note of 2026-12-07, 05:13; [ADR-tmpwc5v5](ADR-tmpwc5v5.md) v3). The retrospective's
draft recommended changing the query, never the data; the owner found that
"too assertive and definite".

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07, and the owner
answered its recommendations on 2026-12-07 (the RETRO quotes the answers).
At the owner's review of the first filing (dmarx/nucleation#1008), each
practice is its own decision, since none is expected to change with
another: "grouping should be an indicator that we suspect that future
changes would impact all members of the group together."

## Decision

An unwanted result in a view is a signal that the view's query may need
refining. It is also possible the data needs changing, or both. When the
view is the only problem associated with the item, fix the view in its
template.

## Alternatives considered

- **Change the query, never the data.** Rejected by the owner: sometimes
  the data is what is wrong.
- **Status quo**, fixing whichever is nearest. That is how provenance
  was erased.

## Consequences

A fix to a view's output starts by reading its template. Its first
application was the work-page filter of dmarx/nucleation#1000, before this
decision.
