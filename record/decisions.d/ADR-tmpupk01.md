---
status: Proposed
title: 'Upkeep is written on the entry that does it: a status reason goes in the status note, and a reading with no relation to an entry is recorded on the reading'
version: 1
tags:
- record
- style
date: '2026-12-21'
summary: >-
  Two kinds of dated note stop being written on the entry they concern, and
  the ones already written are taken off it, document by document. A
  first sweep that took 515 off in bulk was rolled back on 2026-12-22. A note that only reports an
  entry's own status change or the close of its work becomes, where its
  reason still holds, the entry's `status_note`. A note recording that a
  reading has no relation to an entry, a parallel or background, becomes a
  bullet in a "Parallels" section of the reading's THEORY. Both are upkeep:
  they change nothing about what the entry says, and they are written onto
  the entries the record cites most, which inflates the rate at which those
  entries look revised ([CASE-tmpupk02](../cases.d/CASE-tmpupk02.md)). The owner, on 2026-12-21: "classify
  the various forms of upkeep so we can be more targeted in our sweeps and
  potential proposed modifications to the workflow, then perform the
  sweeps".
---
<!-- pattern-ok-file: retired-citations CASE-tmpupk02 — new; the study this decision answers -->

# ADR-tmpupk01: Upkeep is written on the entry that does it: a status reason goes in the status note, and a reading with no relation to an entry is recorded on the reading

## Context

[CASE-307](../cases.d/CASE-307.md) found that claims others rest on take substantive revisions about 1.45 times as often as claims of the same age. The owner suspected the workflow: notes written onto settled entries, a preferential attachment that makes settled prose look constantly revised. [CASE-tmpupk02](../cases.d/CASE-tmpupk02.md) reran the count and sorted every touch of a claim's file. Cited claims are touched 1.65 times as often, and a touch is no likelier to revise them. The touches that concentrate most are written onto the cited entry by something else: converse relations (2.53), dated notes (2.30) and membership (2.25).

The dated notes are [LEAD-502](../leads.d/LEAD-502.md)'s subject. A blind hand-labelled sample of them put about 42 % as upkeep. Two kinds are upkeep nearly every time and lose nothing if moved:

- **Status reports** ("done", "superseded", "promoted", "answered"). [ADR-191](ADR-191.md) already stopped writing them: a status change writes nothing in the entry, and its reason is the `status_note` ([ADR-188](ADR-188.md)). It left the existing ones in place, and whether to sweep them to the owner.
- **Readings with no relation** to the entry ("a parallel, no edge", "background"). The file-reading brief's step 4 puts a dated note on every entry a reading bears on, and filers use it for readings that bear on nothing. The judgement belongs to the reading; on the entry it is one more note on a hub.

The other kinds carry content too often to move without reading each one. Readings' bearings were upkeep in 3 of 14, developments in 7 of 14 by the sorter's kind, which mixes them.

## Decision

1. **A status reason is the status note, for notes already written as well.** A dated note that reports only its entry's own status change, or the close of its work, is taken off the entry. Where the entry still has the status the note reports, and its `status_note` lacks the reason, the reason becomes the `status_note`, dated with the note's date. A note that also carries argument stays, and so does a lead's run report on the lead.
2. **A reading with no relation to an entry is recorded on the reading.** The reading's THEORY carries a section `## Parallels`, after the account and before its dated notes, with one bullet per entry: the entry's code, the parallel in a sentence or two, and its page. A reading with no THEORY records it in its NOTE. No dated note goes on the entry. The file-reading brief's step 4 writes a dated note only on entries the reading bears on. A note headed "no relation" whose body argues a bearing is a bearing and stays.
3. **Neither move is a revision** (a fold under point 5 is). No `version` and no `history` item on either side ([ADR-191](ADR-191.md)). The entry's `retired-citations` directive loses the codes only the moved note cited.
4. **The existing notes come off document by document.** The order is most notes first (`scratch/studies/upkeep-attention/note-queue.tsv`). Each note is read beside the whole entry, and what is done with it, and why, is recorded, so that the cases settle the rule for any later removal by script. A first sweep on 2026-12-21, by workers on the `upkeep-notes-sweep` brief, took 515 off in bulk. Its review found content the sweep had left nowhere, and the owner rolled it back on 2026-12-22. Its sections keep stable ids (`deleted-sections.tsv`), so the review can be picked up again.
5. **A note's kind makes it a candidate for removal, not a verdict.** Before a note comes off, its content is checked against the whole entry and against where it is going:
   - content the entry's own prose should state is folded into that prose. A qualification, a scope limit, a correction, or a fact the body states as still open counts. The fold is a revision, with a `version` and a `history` item;
   - the reading's bullet keeps the note's caution or qualification, not only its parallel;
   - prose elsewhere that points at the note is repointed, in the same contribution, at what now carries its content.

   The first sweep skipped these checks. The review of 2026-12-21 made them afterwards (the `upkeep-notes-review` and `dead-note-pointers` briefs), found them needed, and the sweep was rolled back. The owner, on 2026-12-21: "Being isolated to a dated note doesn't preclude the content from being more tightly integrated: it signals that it's a candidate to be dropped. We still need to review those candidates".

## Alternatives considered

- **Delete both kinds outright**, since git keeps them ([LU-DP-017](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-17)). For status reports that is nearly right, but a reason the record still needs would be lost. For no-relation readings the judgement is often held nowhere else (the hand-check found it in the reading's NOTE or THEORY for about half).
- **Fold the notes in rendering only.** The entry's page would be shorter, but the touches would continue, along with the inflated count.
- **Move every dated note into objects of their own.** This is [LEAD-502](../leads.d/LEAD-502.md)'s event model. It may be right, but it needs a scheme, a migration and the owner's choice. This decision moves only the two kinds that are upkeep nearly every time.
- **Stop writing converses and membership onto targets.** These concentrate on cited entries more than notes do, but `luria link --fix` and [ADR-178](ADR-178.md) write them. That is a change to luria and to a decision, and [LEAD-502](../leads.d/LEAD-502.md)'s report puts it to the owner.

## Consequences

- The entries the record cites most stop collecting notes that say nothing about them. A THEORY gains one bullet per parallel; readings are rarely cited, so the touch moves to where it costs least.
- [CASE-tmpupk02](../cases.d/CASE-tmpupk02.md) can be rerun as the notes come off, and later, to see whether the touches of cited claims fall.
- A filer who finds no bearing writes it on the THEORY in the same filing. The brief says so.
