---
number: 14
status: Active
title: Label a sample of dated notes by what they do
short_label: "Label dated notes"
slug: note-kinds-check
summary: labelling a sample of the record's dated notes by what each does for its
  entry, blind to the lead's classifier ([LEAD-502](../leads.d/LEAD-502.md))
revision: 1
date: '2026-12-24'
preface:
- SEC-008
purpose: Label a sample of the record's dated notes by what each does for the entry
  it is written on, blind to the lead's classifier, so the classifier's kinds can
  be checked by hand (LEAD-502, plan step 1).
used:
- date: '2026-12-21'
  pr: https://github.com/dmarx/nucleation/pull/1137
  outcome: Two blind labellers, 154 sampled notes; the lead's sorter agreed on 89,
    and the labels set which kinds the sweep took (CASE-509).
---

# BRIEF-014: Label a sample of dated notes by what they do

## Parameters

- `{SAMPLE}`: a markdown file of notes, each under `### Snnn` with its
  file, heading and body (long bodies cut at 2,500 characters).
- `{IDS}`: the sample ids assigned to you.
- `{OUT}`: the file to write your labels to.
- `{TREE}`: the record's working tree, read-only, to open an entry a note
  names when the note alone does not settle its label.

## The labels

Give each note one **kind**, for what it does for the entry it is written
on (the host), not for what it is about:

- `reading-bearing`: a work read for the record, and how it bears on the
  host (supports, qualifies, leaves open, cuts against).
- `reading-no-relation`: a work read, judged a parallel or background
  with no relation to the host.
- `exchange-relay`: an exchange's turn citing, relaying or extending the
  host, with or without a check that it cites the host accurately.
- `development`: argument added to the host: a derivation, a re-run, a
  test, a correction, a narrowing, a reply to an objection, a gap filled,
  a reframing.
- `lead-run`: a lead's run reporting what it found for the host.
- `status-lifecycle`: the host's status changed or its work closed (done,
  answered, superseded, promoted, split off), with or without reasons.
- `pointer`: says that something elsewhere now exists or moved (a work
  registered or now held, content filed as or moved to another entry, an
  edge kept as history, a relation not linked).
- `access`: an attempt to obtain a work, reached or not.
- `owner-ruling`: the owner's own words or ruling on the host.

Then **upkeep**, yes or no: yes when the note changes nothing about what
the host says or how it stands with the evidence, and only reports a
status, a process, a pointer or another entry's relation to it; no when a
reader of the host would lose part of its argument or evidence without it.

Then **elsewhere**, yes, no or unsure: yes when what the note says is also
held in another entry it names (the reading's NOTE or THEORY, the
answering claim, the status note), so that deleting it here would lose
nothing; open that entry before you say yes.

## Steps

1. Read each assigned note. Open an entry it names only when the label or
   `elsewhere` turns on it.
2. Write `{OUT}` as one line per note: `Snnn | kind | upkeep | elsewhere |
   reason`, the reason under twenty words.

## Never

- Never guess a label from the heading alone; read the body.
- Never edit the tree.

## Your report

The counts by kind and by upkeep; the notes you found hardest to label and
why; where the labels did not fit. Then `FILES`.

## Changes

- v1: first version, 2026-12-21, for [LEAD-502](../leads.d/LEAD-502.md)'s hand-checked sample of
  note kinds.
