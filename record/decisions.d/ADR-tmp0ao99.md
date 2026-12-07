---
status: Proposed
title: "An entry worked into a manuscript's argument is held: its wording is adopted, and a promotion review promotes it unless the record says otherwise"
version: 1
tags:
- record
- mechanism
date: '2026-12-07'
summary: >-
  At the owner's ruling of 2026-12-07: an entry the owner has worked into
  a manuscript's argument is one the record holds, whoever wrote its
  wording, so a promotion review promotes it (Active; a SYNTHESIS,
  Current) unless the record says something against holding it: a standing
  objection, a dated note that tells against it, a role or status note
  that marks it unheld, a retired premise, or, for an ARG or a SYNTHESIS,
  a route or a mapping that no longer holds. The review gathers its
  evidence by script, has each shard read, and puts the lists to the owner
  before any status changes. Rejected: leaving manuscript-cited entries
  Proposed until each is adopted one by one, and promoting them by script
  alone.
---

# ADR-tmp0ao99: An entry worked into a manuscript's argument is held: its wording is adopted, and a promotion review promotes it unless the record says otherwise

## Context

The four manuscripts in the repository cite 909 entries that are still
Proposed: 558 claims, 107 cases, 78 THEORYs, 70 syntheses, 52 terms, 38
arguments and 6 distinctions. About 680 of them say their wording is
another assistant's, and adopting it is the owner's call ([ADR-068](ADR-068.md)).
[ADR-179](ADR-179.md) made Proposed mean doubt, not provenance, but it governs filing;
it did not say when the doubt on entries filed before it lifts. Earlier on
2026-12-07 the owner promoted six THEORYs whose claims a manuscript used,
on the reasoning that use is a signal of holding and that promote_when is
a guide. Moving the manuscripts where lint reads them would report every
one of the 909.

The owner, asked whether working an entry into a manuscript counts as
adopting its wording, and whether to review what manuscripts cite before a
wider pass: "yes and yes, go ahead".

## Decision

1. **Manuscript use is adoption.** An entry the owner has worked into a
manuscript's argument (cited in its draft sections, outline, method or
apparatus, the text [ADR-178](ADR-178.md) reads for membership) is held by the record,
and its wording is adopted, whoever wrote it.
2. **A promotion review promotes it unless the record says otherwise.** The
record says otherwise when an objection stands unanswered; a dated note
tells against it and nothing settles the note; its role is counter,
supposed or disclaimed, its status note gives a reason, or its defeated_if
is met; it rests on a retired entry; an ARG's critical questions are
unanswered or its grounds do not carry its conclusion; a SYNTHESIS no
longer maps its components; a THEORY was never read. A THEORY's
promote_when is a guide to its stability, not a gate.
3. **How a review runs** is the promotion-review skill: evidence by script
(scratch/tools/promotion_signals.py), every shard read by a worker under
the promotion-look brief, the lists put to the owner, and statuses changed
only on the owner's ruling, premises before what rests on them, each with
a history entry naming the review.

## Alternatives considered

- **Adopt each entry one by one.** What the record has done; 909 entries
remain.
- **Promote by script alone.** The script cannot read a dated note or tell
an answered objection from an open one ([ADR-181](ADR-181.md)).
- **Review every Proposed entry now.** The owner chose the manuscript-cited
entries first, which bounds the pass and tests the method.

## Consequences

The first application is the review of 2026-12-07, in the pull request
that files this decision: its curation entry holds the lists, and the
statuses change once the owner rules. Premises outside the manuscripts
that block a cited entry are reviewed too, as a separate list, since a
claim cannot be Active on a Proposed premise (inverted_premise). The next
pass, over every Proposed entry, uses the same skill.
