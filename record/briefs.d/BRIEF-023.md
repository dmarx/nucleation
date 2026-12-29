---
number: 23
status: Active
title: Review the notes the upkeep sweep removed
short_label: "Review removed notes"
slug: upkeep-notes-review
summary: reviewing each dated note the upkeep sweep took off an entry, so that its
  content is accounted for, folded into the entry's prose, or rightly dropped ([ADR-200](../decisions.d/ADR-200.md))
revision: 1
date: '2026-12-24'
preface:
- SEC-002
purpose: 'Review each dated note the upkeep sweep took off an entry, and make sure
  its content is either accounted for or rightly dropped. Being a note made it a
  candidate for removal, not a verdict: content that belongs in the entry''s prose
  is folded in, a reading''s judgement that lost something in its bullet is amended,
  and a note that should not have come off goes back.'
used:
- date: '2026-12-21'
  pr: https://github.com/dmarx/nucleation/pull/1139
  outcome: 'v1, six shards over the 515 notes the first sweep removed: 467 kept,
    12 irrelevant, 26 bullets, 8 folds, 2 restores. Its "kept" was wrong at least
    four times, found by the pointer pass.'
---

# BRIEF-023: Review the notes the upkeep sweep removed

## Parameters

- `{TREE}`: your working tree, at staging after the sweep. Edit only the
  host files your bundle names.
- `{BUNDLE}`: your notes. For each one it gives an id, its host, its
  heading, the host's status and `status_note` now, the "Parallels"
  bullets that name the host now, and the removed note in full.
- `{OUT}`: the file to write your verdicts, your bullet amendments and
  your report to.
- `{BASE}`: the sweep's commit. `git -C {TREE} show {BASE}~1:<host>` gives
  the host as it was, with the note in place.

## For each note

Read the removed note whole, then the host as it is now, all of it:
body, `summary`, `statement`, `status_note`. Then give the note exactly
one verdict:

- **`kept`**: everything the note says that bears on the host or on the
  reading is already said somewhere it is now. That can be the host's
  prose, its `status_note`, the bullet, or the reading's own NOTE or
  THEORY. Name where. A passage and page that the bullet paraphrases
  count as kept.
- **`irrelevant`**: what is lost does nothing for the host or the
  reading. Typical cases are a status reason the host's later status has
  overtaken, or a note that only says no relation is drawn. Say why in a
  few words.
- **`bullet`**: the reading's bullet lost something its judgement needs.
  That can be a caution or qualification ("with a caution", "but it
  cannot tell X from Y"), the respect in which the parallel fails, or the
  page. Write the amended bullet in `{OUT}` as `THEORY-NNN | old bullet
  text | new bullet text`, keeping it to one to three sentences. The lead
  applies it.
- **`fold`**: the note carries content the host's prose should state.
  Typical content is a qualification or scope limit on the claim, a
  correction, a fact the body now states wrongly or as still open, or
  evidence that the body or summary leaves out and that the host's
  argument uses. Fold it into the host's prose at the place it belongs,
  in the host's own voice, in as few sentences as carry it. Then:
  - add a `history` item with the next `version`, dated today, whose
    note says what was folded in and that it came from the dated note of
    `<date>`. Bump `version` to match. This is a revision, unlike the
    sweep's moves;
  - if the host has no `history` or `version` (journals, some schemes),
    make no bump.
- **`restore`**: the note should not have come off, because it argues a
  bearing, raises an objection or an open question, or is a lead's run
  report. Put it back verbatim, from `git show {BASE}~1:<host>`, at the
  position it had. Remove any copy of it that the sweep made: the
  `status_note` text, or the bullet (write the removal in `{OUT}` as
  `THEORY-NNN | old bullet text | (remove)`).

Prefer `kept` and `irrelevant` when they are true. The point is not to
put text back, but to be sure nothing the record needs went with the
notes. Prefer `fold` to `restore` when the content is the host's own,
such as a correction or a scope limit. Use `restore` when the content is
an event that belongs in dated form.

## Also check

- **Pointers.** A `status_note`, a bullet or the host's prose may point
  to "the note of DATE" on another entry. If you can check that the note
  is gone (`grep -n "Note of DATE" <that file>`), say so in `{OUT}`, and
  where the host is yours, repoint it at what now carries the content.
- **The directive.** If a fold or restore cites a code the host's
  `pattern-ok-file: retired-citations` directive does not list, and that
  code is not Active, add it to the directive.

## Never

- Never edit a file outside your bundle's hosts. THEORY bullets go to
  `{OUT}`, even when the THEORY is one of your hosts, so the lead applies
  them in one place.
- Never change a status, and never rewrite prose beyond what a fold
  needs.
- Never give a verdict on a note you have not read whole beside the
  whole host.

## Your report, in `{OUT}`

1. One line per note: `id | verdict | where, or why, in a few words`.
2. The bullet amendments, as above.
3. Counts per verdict, and anything you could not decide, with why.
4. `FILES`: every host file you edited.
5. A retro: what in the sweep's brief, or in this one, made a verdict
   hard, in a few bullets.

## Changes

- v1: first version, 2026-12-21, at the owner's turn that a note being
  isolated in dated form makes it a candidate for removal, not a verdict.
