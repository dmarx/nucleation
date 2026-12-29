---
number: 24
status: Active
title: Repoint prose at removed dated notes
short_label: "Fix links to cut notes"
slug: dead-note-pointers
summary: repointing prose that points at a dated note the upkeep sweep removed,
  at what now carries its content ([ADR-200](../decisions.d/ADR-200.md))
revision: 1
date: '2026-12-24'
preface:
- SEC-002
purpose: Repoint prose that points at a dated note the upkeep sweep removed, so
  that it names what now carries the content, or says what is true now.
used:
- date: '2026-12-21'
  pr: https://github.com/dmarx/nucleation/pull/1139
  outcome: 'v1, three passes: a line scan (182 candidates, 9 repointed, 1 dead clause
    dropped) and a section scan (38, 20 repointed, 4 parallels found carried nowhere).'
---

# BRIEF-024: Repoint prose at removed dated notes

## Parameters

- `{TREE}`: your working tree. Edit only the files your list names.
- `{LIST}`: candidate lines, one per line, as `file | line | code |
  text`. Each line mentions a note and a code whose dated note of some
  date the sweep removed. The list is a scan, not a verdict: many lines
  point at a note still in place, at a note of another date, or at no
  note at all.
- `{REMOVED}`: a JSON list of every removed note, with `host`, `heading`
  and `text`.
- `{OUT}`: the file to write your report to.

## For each candidate line

1. Read the line in its paragraph. Decide whether it points at a dated
   note that is gone. Check the named entry with `grep -n "## Note of"`,
   and read `{REMOVED}` for that host.
2. If it does not, leave it. Comments (`<!-- ... -->`) that only explain
   an acknowledgement are left too, unless they now name a note that is
   gone as the reason for citing a code. In that case, rewrite the reason
   to say where the code is cited now.
3. If it does, find what carries the content now. That can be the
   reading's THEORY `## Parallels` bullet for that entry (grep the
   reading's THEORY for the code), the entry's `status_note`, or the
   entry's own prose. Rewrite the pointer to name that place: for
   example "in THEORY-NNN's Parallels", or "its status note". Change as
   few words as you can. Write codes bare, never a link target.
4. If nothing carries it now, write the line as true now: drop the
   pointer, keeping the sentence's claim if it stands on its own. List
   the case in your report under "lost", with the removed note's id
   (host and heading), so the lead can judge whether to restore it.

No `version` or `history` bump: a pointer is not the entry's content.

## Never

- Never edit a file not on your list, and never change any text but the
  pointer.
- Never restore a note yourself.

## Your report, in `{OUT}`

1. One line per candidate: `file:line | left | repointed to X | lost`.
2. The "lost" cases, each with why nothing carries the content.
3. `FILES`: every file you edited.
4. A short retro.

## Changes

- v1: first version, 2026-12-21, for the pointers the upkeep sweep left
  dangling.
