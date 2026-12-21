---
status: Proposed
title: 'Lines of inquiry are LINE documents, and the lines vocabulary is read off them'
version: 2
history:
- version: 2
  date: '2026-12-21'
  note: >-
    The `lines` vocabulary no longer declares its own label and blurb
    beside `source`: they were a second description of the set the LINE
    scheme describes. Its purpose moved into the scheme's blurb, which
    luria 2.3.0 reads as the vocabulary's.
tags:
- record
- taxonomy
date: '2026-12-21'
summary: >-
  At the owner's word of 2026-12-21. A scheme, LINE, holds one document per
  line of inquiry. Its slug is the value entries carry in `line`, and its
  title and summary are the line's label and blurb, kept verbatim. Its body,
  synthesized from the blurb and the line's executive summary, says what the
  line asks, where it stands and where to read more. The `lines` vocabulary
  is now read off these documents (`source: LINE`) and described by the
  scheme, so no entry changes. A
  new line is a new LINE, filed by decision, and a line set aside is
  Deferred. Rejected: luria's mechanical migration, pointing a line at its
  EXEC, and longer blurbs. The reasons beyond the owner's request are the
  assistant's (Claude, in this session); adopting them is the owner's call.
---
# ADR-tmpwpxez: Lines of inquiry are LINE documents, and the lines vocabulary is read off them

## Context

A line of inquiry has been a term of the `lines` vocabulary in luria.yaml:
a label and one sentence of blurb ([ADR-032](ADR-032.md)). Entries carry it in `line`,
and the record's views read it: the map of a line ([ADR-162](ADR-162.md)), the readings
by line, the current account. But a line has more to say than a sentence.
It has a scope, neighbours it leaves things to, a history of splits
([ADR-082](ADR-082.md), [ADR-087](ADR-087.md), [ADR-089](ADR-089.md), [ADR-100](ADR-100.md)) and a standing. The executive summary
(EXEC) tells a line at length to a reader outside it, but EXEC is a
summary of where the line has got to, written for that reader, and it is
superseded when it is rewritten. Nothing says, in one place the record
keeps, what the line is.

The owner's word of 2026-12-21, on the record's site, where clicking a
line shows the entries filed under it: the page should first say what the
line is, and lines should become documents whose content is synthesized
from the existing blurbs and executive summaries, by hand rather than by
luria's mechanical migration.

## Decision

1. **A scheme, LINE, in `record/lines.d`, one document per line.** Its
   `slug` is the value entries carry in `line`, unchanged; its title is the
   line's label and its summary the line's blurb, kept verbatim, so every
   view that prints a line's label or blurb prints the same words. A code
   in a summary is written in backticks, a mention: luria prints a sourced
   term's blurb into views in other directories without rebasing its
   links, so a linked code there would point nowhere. Until luria rebases
   them, such a code shows unlinked in the views. Its
   body says what the line asks and leaves to its neighbours, where it
   stands, and where to read more (its EXEC and its map). The body was
   written from the blurb and the line's Current EXEC, adding nothing;
   the three newest lines, which have no EXEC, from their maps. LINE
   documents are numbered when filed, not at promotion: the vocabulary
   reads its terms in number order, which is the order every view lists
   lines in, so [LINE-001](../lines.d/LINE-001.md) to [LINE-027](../lines.d/LINE-027.md) keep the vocabulary's old order.
2. **The `lines` vocabulary is read off the LINE documents** (`source:
   LINE`, luria's [LU-ADR-156](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-156.md)). Its terms move into the documents,
   and the LINE scheme describes the set: the scheme's title and blurb
   are the vocabulary's label and blurb, which the entry does not
   declare again. Only its alert stays, which explains a refusal rather
   than describing the set. No entry changes: `line` still holds
   slugs, and every check and view that read the vocabulary reads the
   same terms.
3. **A new line is a new LINE document, filed by decision**, as a new
   term was. A line set aside is Deferred, which stays citable and is not
   pending; `authenticity`, set aside on 2026-10-05, is Deferred.
4. The briefs and skills that sent a worker to luria.yaml for a line's
   label or blurb now send it to the LINE document.

## Consequences

- A line has a page, a version and links of its own. Every entry that
  carries a line is a link to its LINE document, so the document's
  "linked from" is the line's membership.
- The record's site (mantle) shows a line's LINE body above the entries
  filed under it.
- Editing a line's label or blurb is now an edit to its LINE document's
  title or summary, which every view picks up.
- A body's "Where it stands" is the line's standing when it was written,
  taken from its EXEC; it is revised as the EXEC is, or when the owner
  asks.
- The `works` vocabulary stays in luria.yaml: no document per work exists
  to synthesize from.

## Alternatives considered

- **luria's `promote_vocabulary` migration with `keep_values`.** It would
  write the same scheme, but each document would hold only its blurb.
  The owner asked for content synthesized by hand.
- **Point a line's page at its EXEC.** It would need no new scheme, but
  it rests on a convention the record doesn't declare (one Current EXEC
  per line), three lines have no EXEC, and an EXEC is a summary for an
  outside reader, not what the line is.
- **Keep lines in luria.yaml with longer blurbs.** A blurb is printed in
  every view that names the line; a definition is too long for that.
