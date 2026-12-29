---
number: 20
status: Active
title: Restatement proposals
short_label: "Propose restatements"
slug: restatement-proposals
summary: drafting rewordings, for the owner to choose, of entries a note found overstated
revision: 4
date: '2026-12-24'
preface:
- SEC-008
purpose: 'Draft rewordings, for the owner to choose from, of entries a dated note
  found overstated or wrong and whose restatement waits on the owner. Read-only:
  proposes, never edits.'
used: []
---

# BRIEF-020: Restatement proposals

<!-- pattern-ok-file: retired_in_working_document ADR-047 — the superseded decision whose one surviving part the brief names, and its Changes record -->

## Parameters

- `{CODES}`: the entries to propose rewordings for.
- `{TREE}`: a checkout of `staging` to read from.

## Steps

1. Read `CLAIM.md`'s scheme in `docs/record.md`, [ADR-057](../decisions.d/ADR-057.md), which superseded [ADR-047](../decisions.d/ADR-047.md) (keep only [ADR-047](../decisions.d/ADR-047.md)'s "where a
   narrowing's dropped claims go"), [ADR-120](../decisions.d/ADR-120.md) (a new version records a
   changed title or claim) and [ADR-181](../decisions.d/ADR-181.md) (open the entry before stating its facts).
2. For each code, read the entry whole: title, statement, `defeated_if`,
   body and every dated note. Find the note(s) that say what is overstated
   or wrong, and read every entry those notes cite for it.
3. Propose **two or three rewordings** of the title and statement, each
   doing what the notes ask and no more:
   - the narrowest repair (say what is cut);
   - where the notes allow, a repair that keeps more of the original's
     reach, saying what it must then assume.
   For each, say whether `defeated_if` must change, and draft it if so,
   and whether the change is a correction in place (a version bump) or a
   different claim (a successor): a new version records a
   changed title or claim, [ADR-120](../decisions.d/ADR-120.md).
4. Give your recommendation among them, in one sentence, citing the note.

## Never

- Never edit, commit or push. Never send an email address to an outside
  service ([ADR-008](../decisions.d/ADR-008.md)).

## Your report

Write to `{FINDINGS}` (see your standing instructions): per code, the current title and statement quoted,
the note(s) that ask for the change (date, one line), the proposals
(labelled a, b, c), whether each is a correction or a successor, and your
recommendation.

## Changes

- v4 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v3: step 3 still named the successor test "[ADR-047](../decisions.d/ADR-047.md)'s test"; it now
  cites [ADR-120](../decisions.d/ADR-120.md). Found by the retrospective of 2026-12-07 ([RETRO-018](../retrospectives.d/RETRO-018.md)),
  from the linter's `retired-citations` warning.
- v2: [ADR-047](../decisions.d/ADR-047.md) is Superseded; the correction-or-successor test is now
  stated ([ADR-120](../decisions.d/ADR-120.md)). Entries whose change is asked only in an undated
  section or another entry's verdict are in scope; say where the ask is.
  After v1's run of 2026-12-07.
- v1: first version, 2026-12-07, for the promotion review.
