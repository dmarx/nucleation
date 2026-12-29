---
number: 25
status: Active
title: Put the owner's open choices into leads
short_label: "Turn choices into leads"
slug: owner-waits-to-leads
summary: reading each dated note that puts a choice to the owner, and drafting the
  lead that holds the choice where none does
revision: 2
date: '2026-12-24'
preface:
- SEC-008
purpose: Read each dated note that puts a choice to the owner, decide whether the
  choice is still open and whether a lead already holds it, and draft the lead that
  would hold it if none does, so that the owner's open choices are in one place
  and not spread over the entries they concern.
used:
- date: '2026-12-22'
  pr: https://github.com/dmarx/nucleation/pull/1149
  outcome: 'v1, five readers over the 232 notes that put a real choice to the owner
    (of 515 that name the owner; 283 were only the attribution sentence): 42 settled,
    65 covered, 88 new leads, 35 "not the owner''s", 2 attribution. The owner ruled
    the 35 and the choices left on Done leads be filed as leads too; two drafters
    made 46 more from an addendum. 43 titles carried codes, because the brief never
    said they must not; fixed before filing.'
---

# BRIEF-025: Put the owner's open choices into leads

## Parameters

- `{TREE}`: a read-only tree at staging. Edit nothing in it.
- `{BUNDLE}`: your notes. Each has an id (`W000`…), its host and path,
  the note's heading, and the sentences in it that put a choice to the
  owner.
- `{OUT}`: the file you write your report to.

## What counts

A note puts a real choice to the owner when it names something only the
owner may decide and that the record has left undone. Examples:
- a rewording of the host's statement or title;
- a relation to add or remove (`rests_on`, `corroborates`);
- a choice between filed alternatives;
- reopening a line, or changing a status a skill may not change.

The sentence "the wording is the assistant's; adopting it is the owner's
call" is an attribution, not a choice. It was filtered out before you got
the bundle, but if a note carries nothing else, say `attribution`.

## For each note

Read the note whole and the host whole: statement, body, `status_note`,
history, and every later note. Then read whatever the note names as the
alternatives. Give exactly one verdict:

- **`settled`**: a later version, a later note, a status change or a
  decision has made the choice. Name where, with the date.
- **`covered`**: an existing LEAD, whether Open or Done, already holds
  this choice. Search for one with
  `grep -l <host code> {TREE}/record/leads.d/*.md` and by the
  alternatives' codes, and read it. Name the lead. Say whether its
  `blocked_on` names the owner's ruling. If it does not, give the line to
  add.
- **`lead`**: the choice is open and no lead holds it. Draft the lead.
  - Several notes can share one lead when they put the same choice, for
    example the same rewording raised from two exchanges, or the same
    pair of alternatives. Group them, and give the draft once, listing
    every id.
  - Never put two different choices in one lead.
- **`attribution`**: the note carries no choice beyond the attribution
  sentence.
- **`filing`**: the note leaves to the owner, or to nobody, work a filer
  may do and that costs about as much as describing it: a claim,
  distinction, question or proposed study to file, an entry to revise,
  entries to integrate into a synthesis. Never draft a lead for it. Name
  the work in a line, and the lead hands it to the `lead-to-filing`
  brief's workers to do. A lead is for work that costs more than its
  description (a reading, a study) or that waits on a ruling.
- **`not the owner's`**: the note says the owner must decide, but the
  record's rules let the lead or a skill make it. Example: a Proposed
  claim's status, which the promotion review sets. Say which rule.

For a LEAD host (bundle `e`), the host already is a lead. The question is
only whether the choice is still open, and whether `blocked_on` says so.
Give `settled`, `covered` (the host itself) with the `blocked_on` line to
add if it lacks one, or `not the owner's`.

## A drafted lead

Write it in `{OUT}` as a block:

```
LEAD for W012, W044
title: <what the owner is to decide, as an imperative: "Decide whether ...", "Choose between ...">
advances: <the codes the choice would move: CLAIM, QUESTION, TERM, THEORY or DISTINCTION only>
line: <the host's line(s), as slugs>
tags: <the host's tags, at most three>
blocked_on: the owner's ruling on <the choice, in a few words>
summary: <2-4 sentences: the choice, the alternatives with their codes, where it was raised (host code and note date), and what each answer would change>
```

Use `method: conceptual`, `stage: specified`, `delegation: human` and
`status: Open`. The lead adds them.

## Never

- Never edit the tree.
- Never decide a choice yourself, or say which way it should go. A filed
  lean in the record may be quoted as a lean.
- Never draft a lead for a choice you have not read in both the note and
  the host.
- Never put a code in a title. Name the entry in words.

## Your report, in `{OUT}`

1. One line per note: `id | verdict | where, or why, in a few words`.
2. The drafted leads.
3. The `blocked_on` lines to add to existing leads, as
   `LEAD-NNN | blocked_on line`.
4. Counts per verdict, and anything you could not decide, with why.
5. A retro: what made a verdict hard, in a few bullets.

## Changes

- v2: 2026-12-22. A filing-work choice is done, not led (verdict `filing`).
  At the owner's turn that a lead for a paragraph's work is "calling a
  meeting to schedule a meeting".
- v1: first version, 2026-12-22. At the owner's turn of that day: "we
  should push these up into LEADs. there may already be overlap."
