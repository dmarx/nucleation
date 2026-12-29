---
number: 22
status: Active
title: Take upkeep notes off their entries
short_label: "Remove upkeep notes"
slug: upkeep-notes-sweep
summary: taking status-change notes and no-relation reading notes off the entries
  they are written on, their reason to status_note and their judgement to the reading
  ([ADR-200](../decisions.d/ADR-200.md))
revision: 2
date: '2026-12-24'
preface:
- SEC-002
purpose: 'Take the two kinds of dated note that are upkeep off the entries they
  are written on: a note reporting the entry''s own status change, whose reason
  goes to status_note, and a note recording that a reading has no relation to the
  entry, whose judgement goes to the reading (ADR-200). Not for a bulk pass: the
  sweep it ran was rolled back on 2026-12-22, and the notes now come off document
  by document.'
used:
- date: '2026-12-21'
  pr: https://github.com/dmarx/nucleation/pull/1137
  outcome: 'v1, six shards: 515 of 776 candidate notes taken off, 70 status notes,
    380 bullets. Its review found 8 folds, 2 restores and 28 bullet fixes needed,
    and pointers left dangling, which v2 answers.'
---

# BRIEF-022: Take upkeep notes off their entries

## Parameters

- `{TREE}`: the working tree. Edit only the host files on your list.
- `{LIST}`: your notes, one per line: `kind | host file | note heading`.
  The kind is the lead's classifier's guess, `status` or `no-relation`;
  about one in four guesses is wrong, so judge each note yourself.
- `{OUT}`: the file to write your THEORY bullets and your log to.

## What each note becomes

**A `status` note** reports the host's own status change or the close of
its work (done, superseded, promoted, answered, split off, carried out).
Take it off when, read whole, it says only that and why:

- If the reason it gives is not already the host's `status_note`, and
  the host still has the status the note reports, write the reason as the
  host's `status_note`, in one to three sentences, beginning
  `On YYYY-MM-DD:` with the note's date. Name the codes it names (the
  entry that supersedes or answers it, the evidence). Keep an existing
  `status_note` that says more; append only what it lacks.
- If the host's status has since changed, the note's reason is stale: drop
  it with the note.
- Then delete the note: its `## Note of …` heading and its body, up to the
  next `## ` heading or the end of the file.

Leave a status note in place when it also carries argument the host's
prose needs (evidence weighed, a correction made, why what remains is
unchecked). Leave a lead's run report in place: on a LEAD, what the run
found is the lead's content.

**A `no-relation` note** records that a reading is a parallel, or
background, with no relation to the host. Take it off when, read whole,
it argues no bearing: it says the work runs alongside the host's point,
gives a passage or two, and draws nothing the host's argument uses.

- Find the reading's THEORY (or its NOTE when it has no THEORY), named in
  the note. If that entry already names the host with the same judgement,
  nothing moves. Otherwise write, in `{OUT}`, one bullet for the lead to
  add to the reading's "## Parallels" section: `THEORY-NNN | - HOST-CODE:
  <the parallel, in one or two sentences, with its page>`.
- Then delete the note.

Leave a no-relation note in place when its body argues a bearing despite
its heading ("no edge" often means only that no relation field was
written), or when it raises an objection or an open question about the
host.

## Before a note comes off

Its kind makes it a candidate, not a verdict ([ADR-200](../decisions.d/ADR-200.md), point 5).
Read the whole host, and the reading's NOTE and THEORY, then:

- **Fold** into the host's prose what the prose should state and does
  not. That can be a qualification, a scope limit, a correction, or a
  point the body still calls open or unread. A fold is a revision: add a
  `history` item with the next `version`.
- **Keep the caution** in the bullet: the respect in which the parallel
  fails, the qualification, the page. A bullet that keeps only the
  parallel has lost the judgement.
- **Repoint** prose elsewhere that points at the note ("dated notes on
  each entry below", "notes there", "its note of DATE"). `grep -rn` the
  host's code with "note", and repoint each hit at what now carries the
  content. List those files too.

## After each host

1. **The directive.** If deleting a note leaves a code in the host's
   `pattern-ok-file: retired-citations` directive that the host no longer
   cites, remove it; if the directive then lists nothing, remove the
   line. A code counts as cited if it appears anywhere in the host
   outside the directive.
2. **Nothing else.** No `version` bump and no `history` item: neither a
   status reason nor a dated note is the entry's content ([ADR-191](../decisions.d/ADR-191.md)).

## Never

- Never edit a file not on your list, except a file a pointer you
  repoint is in, and never change a status. Edit prose outside the
  notes only to fold or to repoint.
- Never delete a note you have not read whole.

## Your report

Counts per kind: taken off, left (with the reason in a few words), and
status notes whose reason went to `status_note`. The THEORY bullets are in
`{OUT}`. Then `FILES`: every host file you edited.

## Changes

- v1: first version, 2026-12-21, for the sweep that first applies
  [ADR-200](../decisions.d/ADR-200.md).
- v2: 2026-12-21, after the review of the first sweep. A note is a
  candidate. Fold what the host's prose needs, keep the bullet's caution,
  and repoint prose that points at the removed note. The first sweep
  needed 8 folds, 2 restores, 28 bullet fixes and a pass over 182
  pointers afterwards.
- 2026-12-22: the sweep v1 ran was rolled back at the owner's turn. The
  notes now come off document by document ([ADR-200](../decisions.d/ADR-200.md), point 4), and
  this brief is not for a bulk pass until those cases settle the rule.
