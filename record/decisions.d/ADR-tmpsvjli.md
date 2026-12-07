---
status: Proposed
title: A status change alone writes nothing in the entry, and a history item or dated note names its occasion rather than the rule it ran under
version: 1
tags:
- record
- style
date: '2026-12-07'
summary: >-
  A status change that revises nothing bumps no `version`, adds no
  `history:` item and writes no dated note. Its reason, where it owes one,
  is the `status_note` ([ADR-tmp9g6zh](ADR-tmp9g6zh.md)), and its provenance is the curation
  entry, the pull request and the file's git history. A history item is
  written when the entry's content changes (its title, statement, scope or
  relations), as [ADR-120](ADR-120.md) and luria's version rule already say. A history
  item or dated note that a review or sweep occasioned names the occasion
  (the review, its date, its pull request), not the decision it ran under,
  which the curation entry cites once. Replaces the promotion-review and
  adoption-review skills' "each status changed with a version and a history
  entry". At the owner's direction of 2026-12-07, after the lint review
  found about 2,600 status-only history items and [ADR-047](ADR-047.md) cited from 846
  files: "the better target here is to improve our policies for when to
  write history entries or dated notes".
---
<!-- inactive-ok-file: ADR-047 ADR-tmp0ao99 ADR-tmp9g6zh — a superseded rule and two Proposed decisions, cited as the cases this decision answers -->

# ADR-tmpsvjli: A status change alone writes nothing in the entry, and a history item or dated note names its occasion rather than the rule it ran under

## Context

The lint review of 2026-12-07 (its curation entry, dmarx/nucleation#1020)
read one docs-check run. luria's citation warning listed 9,321 sites. Of
these, 4,078 were in `history:` items or dated notes, and the largest
single item was [ADR-047](ADR-047.md), Superseded, cited 1,164 times from 846 files: 748
in history items such as "promoted by the audit, batch 037 ([ADR-047](ADR-047.md))". The
second largest was [ADR-tmp0ao99](ADR-tmp0ao99.md), cited from 714 files by the promotion of
that morning. Among them, four `promote_when` fields that stated their
test under the superseded rule went unseen.

The owner, on the review: "I'm open to potential improvements to luria's
model, but I suspect the better target here is to improve our policies for
when to write history entries or dated notes."

The record's own rules write these items. The promotion-review and
adoption-review skills, and [ADR-tmp0ao99](ADR-tmp0ao99.md)'s third item, ask for "each status
changed with a version and a history entry naming the review". luria asks
only that a bumped `version` has a `history:` item, so that a revision is
never silent (its [ADR-019](ADR-019.md)); it does not ask a status change to bump the
version. [ADR-120](ADR-120.md) says a version's history note "says what changed in the
title or claim". Of the record's 15,644 history items, about 2,600 record
a status change and nothing else. Each bumped a version that revised
nothing, and each named the rule it ran under, so each became a warning
when that rule was superseded.

## Decision

1. **A status change alone writes nothing in the entry.** It bumps no
   `version`, adds no `history:` item and writes no dated note. Where the
   status owes a reason, the reason is the `status_note` ([ADR-tmp9g6zh](ADR-tmp9g6zh.md)).
   Who changed it, when and on whose word is in the curation entry, the
   pull request and the file's git history.
2. **A history item records a change to the entry's content**: its title,
   statement, scope, or a relation it asserts. It says what changed. A
   status change made in the same edit is mentioned in that item, not
   given one of its own.
3. **A dated note records something that bears on the entry's subject**:
   a reading, a re-derivation, an objection, a test, a correction, a
   narrowing. A decision about the entry's status is not such a thing.
4. **A history item or dated note names its occasion, not its rule.** When
   a review or sweep occasioned it, it names the review, its date and its
   pull request ("in the promotion review of 2026-12-07, [#1011](https://github.com/dmarx/nucleation/issues/1011)"). The
   decision the review ran under is cited once, by the curation entry.
   Rules are superseded; occasions are not.
5. **Nothing already written is changed.** Existing history items and
   dated notes are true history and stay. Whether to sweep them is the
   owner's.

## Alternatives considered

- **Teach luria that history is historical** (the review's option 3):
  exempt `history:` items and dated sections from the citation warning.
  It quiets the warning but keeps writing 700 items per promotion, each a
  version bump that revised nothing. The owner preferred the policy; the
  luria option stays open for the items already written.
- **Keep the history item, drop the rule's code from it.** Removes the
  warnings but keeps a version bump for a non-revision, which is what
  luria's version rule exists to make meaningful.
- **A dated note instead of a history item for a status change.** Moves
  the same sentence to the body, where it is prose about status, which
  [ADR-tmp9g6zh](ADR-tmp9g6zh.md) rules out.

## Consequences

The first application is this pull request:

- the promotion-review skill's step for applying rulings, and the
  adoption-review skill's, say a status change writes no version or
  history item, and name the occasion in the curation entry and the pull
  request;
- the reading-review skill's step that bumps a version for a relation
  written by hand names the occasion, not the rule.

[ADR-tmp0ao99](ADR-tmp0ao99.md)'s third item ("each with a history entry naming the review")
is amended on adoption to read "each recorded in the review's curation
entry".

A promotion of 700 entries now changes 700 `status:` lines and, where a
doubt remains, `status_note`s, and adds no warning. A reader who wants an
entry's status history reads its git log, or the curation entries that name
it.
