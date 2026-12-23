---
status: Active
title: 'Works are WORK documents, and the works vocabulary is read off them'
version: 1
tags:
- record
- taxonomy
date: '2026-12-23'
summary: >-
  At the owner's word of 2026-12-23 ("Accept and implement"), from their
  report that day that the record's works are not published and that nothing
  could even say so. A scheme, WORK, holds one
  document per work, as LINE does for lines ([ADR-201](ADR-201.md)). Its slug is the value
  entries carry in `works`, and its title and summary are the work's label
  and blurb, verbatim. Its body says what the work argues, what form it is in
  and where to read it: its manuscript, if one has chapters, and its map. The
  `works` vocabulary is read off these documents (`source: WORK`), so no
  member changes. Each work then has a page on the record's site, which can
  say what the work lacks. Rejected: publishing luria's generated maps on the
  site in its place, which gives a work a page but no identity; luria's
  mechanical migration; and leaving works in luria.yaml, which [ADR-201](ADR-201.md) did
  only because nothing per work existed to write a body from. The reasons
  beyond the owner's request are the assistant's (Claude, in this session).
---

# ADR-tmpmxdj1: Works are WORK documents, and the works vocabulary is read off them

## Context

A work is a term of the closed `works` vocabulary in luria.yaml: a label, a
blurb and nothing else. It is "a manuscript the record's claims are
marshalled into", and membership says a claim is in the work ([ADR-032](ADR-032.md)).
Entries carry it in `works` (CLAIM, ARG and the summaries), and luria
renders a map of each work into docs/works from record/views.d/work.md.j2:
the work's members, the open questions they bear on, and its load-bearing
members.

There are 33 works, and they are of different kinds:
- the owner's essays, such as `organization-of-will`;
- the manuscripts in progress under scratch/manuscripts. Three of them have
  numbered chapters (`governance-of-becoming`, `governance-of-possibility`,
  `from-obstruction-to-reorganization`), and one has only an outline and
  working material (`organizational-origins-of-misalignment`);
- the hyperarticle atlas and its series ([ADR-149](ADR-149.md));
- the components of the research program's factorization ([ADR-169](ADR-169.md)).

Their membership ranges from 753 entries to none.

On the record's site (mantle), the only place a work appears as itself is
a term index, "Works", which lists every value with the entries that carry
it. The three works with chapters are also published as manuscripts. A
work's map is not published, since mantle reads the record and not luria's
generated views, and no work has a page that says what the work is. Until
the LIT scheme was retitled Literature on 2026-12-23, the site's literature
list was also called Works. The owner's report of that day was that the
works are not being published, and that it was hard even to say they were
missing.

Lines were in the same position until [ADR-201](ADR-201.md) made them LINE documents.
[ADR-201](ADR-201.md) left works in luria.yaml because no document per work existed to
write a body from. That reason is weaker now. The blurbs are long and
specific, the manuscript folders have READMEs and outlines, and each work
has a generated map. mantle made decision tags TAG documents for the same
reason: a vocabulary whose values need pages is better sourced from a
scheme.

## Decision

Accepted at the owner's word of 2026-12-23 ("Accept and implement").

1. **A scheme, WORK, in `record/works.d`, one document per work,** on
   LINE's model. Its `slug` is the value entries carry in `works`,
   unchanged. Its title is the work's label and its summary the work's
   blurb, kept verbatim, so every view that prints them prints the same
   words. As in [ADR-201](ADR-201.md), a code in a summary is written in backticks,
   since luria prints a sourced term's blurb into views in other
   directories without rebasing its links. WORK documents are numbered
   when filed, in the vocabulary's present order, so every view keeps
   listing works in the order it does now. The scheme's index renders
   into docs/works/documents, because docs/works/README.md is already the
   `works` view, the index of the works' maps, and stays so.
2. **Its body says what the work is, without adding claims:** what it
   argues; its form and state (essay, manuscript with chapters, outline,
   series, component of the factorization); and where to read it (its
   manuscript folder, if one exists, and its map). Each body is written by
   hand from the work's blurb, its manuscript's README, outline or
   introduction, and its map. The deciding ADR ([ADR-149](ADR-149.md), [ADR-169](ADR-169.md)) is cited
   where there is one.
3. **The `works` vocabulary is read off the WORK documents** (`source:
   WORK`). The scheme's title and blurb become the vocabulary's label and
   blurb, and only the alert stays in luria.yaml. No member changes:
   `works` still holds slugs, and the map, the term index and mantle's
   `manuscripts.field: works` read the same values.
4. **A new work is a new WORK document,** filed when a manuscript starts,
   as a new term was. A work set aside is Deferred, which stays citable.
   This ADR does not decide whether a work with no members or no
   manuscript should be set aside. That is the owner's call, per work.
5. The briefs and skills that send a worker to luria.yaml for a work's
   label or blurb (write-manuscript, membership-sweep and the others that
   name the vocabulary) are changed to send it to the WORK document.

## Alternatives considered

- **Publish luria's generated maps on the site instead** (a mantle
  feature that renders docs/works). It would put each work's map online,
  and lines' maps with it. But a map is a derived view: it has no
  version, no history and nothing that says what the work is for, and
  the gap the owner reported is the missing description. A mantle feature
  like this may still be worth having for maps in general. It does not
  stand in for a work's document.
- **luria's `promote_vocabulary` migration.** It would write the same
  scheme, but each document would hold only its blurb: 33 pages that
  repeat one sentence. [ADR-201](ADR-201.md) rejected it for lines for the same reason.
- **Point each work at its manuscript folder.** Only four of 33 works have
  one, and a folder's README is working material that mantle deliberately
  leaves unpublished (its manuscripts decision).
- **Status quo.** A work stays a term with one sentence. The site cannot
  give it a page, and nothing on the record can say that a work lacks a
  summary, a manuscript or members, because there is nowhere to say it.

## Consequences

- Each work has a page, a version and links of its own on the record and
  on the site. Every member links to its WORK document, so the document's
  "linked from" is the work's membership.
- The site's Works term index and its manuscripts become reachable from
  one page per work. A WORK document is where to say that a work has no
  chapters yet, or no members (`developmental-dynamics-of-evaluation`
  has none).
- Writing 33 bodies by hand is the cost. It is reading work, and it can
  be split across workers by work, since no two bodies share a file.
- The record now has a scheme and a field both called works: the WORK
  scheme, titled Works, and the `works` field. That is the same pairing
  LINE and `line` have, and both name one thing. The LIT scheme no longer
  shares the name.
- mantle needs no change to list and render WORK documents. Its
  "Works works" heading on the term page, and the bare `#/terms` route it
  does not serve, are separate fixes in mantle.
