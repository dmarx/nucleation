---
status: Active
title: 'The argument pages are files mantle publishes and pages of the site'
version: 1
tags:
- record
date: '2026-12-24'
summary: >-
  At the owner's word of 2026-12-24: "build mantle views for the argument
  pages". A line's map, a work's map, the works index, readings by line, the
  current account and objections and replies are passages and SQL in
  views.yaml, laid out by mantle (MA-[ADR-026](ADR-026.md)). Each is both a file at the
  path luria wrote it to, which Docs and Promote commit on main, and a page
  of the site (`#/page/line/<line>`, `#/page/work/<work>` and four more).
  The files stay because briefs send offline workers to a line's map, and
  the record's prose links the rest. luria's `views:` and every template in
  `record/views.d/` are removed, so luria renders no view of this record.
  Rejected: site pages only, which would strand the briefs; one mantle
  layout per page kind; and leaving the luria templates in place until
  luria 3.0.
influenced_by:
- ADR-tmp39yq0
- ADR-tmpwnyz6
- ADR-207
- ADR-162
- ADR-176
- ADR-083
- ADR-090
---

# ADR-tmp0zbab: The argument pages are files mantle publishes and pages of the site

## Context

luria 3.0 renders nothing ([LU-ADR-171](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-171.md)). After the style guide, the
backlog ([ADR-tmp39yq0](ADR-tmp39yq0.md)) and the briefs ([ADR-tmpwnyz6](ADR-tmpwnyz6.md)), luria's `views:`
still held six views of this record. These are the argument pages:
- a map per line ([ADR-162](ADR-162.md)) and per work;
- the works index;
- readings by line ([ADR-090](ADR-090.md));
- the current account ([ADR-083](ADR-083.md));
- objections and replies ([ADR-176](ADR-176.md)).

The owner's word of 2026-12-24 covers them: "build mantle views for the
argument pages."

Since [ADR-207](ADR-207.md), CI writes no luria views, so these files had stopped
changing on main. Three briefs ([BRIEF-005](../briefs.d/BRIEF-005.md), [BRIEF-011](../briefs.d/BRIEF-011.md), [BRIEF-021](../briefs.d/BRIEF-021.md)) send a
worker to read `docs/lines/<line>.md` or `docs/works/<work>.md` from the
working tree, with no network.

## Decision

1. **Each page is a composition of passages** (SEC). Each passage names a
   SQL query in `views.yaml`. Together they are twenty-three passages,
   eighteen queries and seventeen shared tables. The tables cover:
   - a line's or a work's members, from `line:` and from the frontmatter's
     `works:`;
   - the relations read from either side, from mantle's `held`;
   - reliance along `rests_on`, `grounds`, `uses` and `presupposes`, as
     [ADR-057](ADR-057.md) defines it;
   - the readings each line uses;
   - the reply threads.

   A line's map and a work's share their queries through `:vocabulary`. A
   reply thread is laid out by mantle's `tree` layout, so a reply that
   meets a claim already set out points back to it rather than repeating
   it.

2. **Each is a file and a page.**
   - `views.yaml` binds the files under `files:`, at the paths luria wrote.
     Docs and Promote commit them on main. Docs-check lays them out on a
     pull request without committing them.
   - The same compositions are bound under `pages:`.
   - In a file, a link to a page of the site is written against `site:`,
     the site's URL.
   - The LINE scheme's index lives in the maps' directory, which the `line`
     binding owns. So mantle writes it too (`scheme-index`), rather than
     sweeping it.

3. **luria renders no view of this record.**
   - luria's `views:` is removed.
   - Every template in `record/views.d/` is deleted, and so are the globs
     that named them as code and as working documents.

## What changed against luria's render

Each page was compared with luria 2.5.1 rendering its template fresh on a
worktree of staging, with link targets normalized:
- Members, readings, black sheep, the current account and the works index
  are identical on every page.
- Objections and replies, and readings by line, differ only in rewrapped
  prose. Readings by line also lists the other lines a reading serves in
  the lines' order rather than alphabetically.
- All members, Open questions, Derived but not yet adopted, and
  Load-bearing members name the same entries. Their reliance counts
  differ, and so does the order those counts set. luria's `dependents()`
  reads `reliance:`, which this record never declared, so its render said
  "0 rest on it" on every entry (9,651 times). The counts are now real.
- The deliberate differences:
  - the titles and intros say mantle builds the page;
  - the "Existing accounts" sentence comes before its list;
  - the implied-lines section is "Lines the reply rule implies", since a
    title may not cite a code.

## Alternatives considered

- **Site pages only.** This is what the backlog does. It would strand the
  three briefs, whose workers read a map from the working tree, and every
  link to these files in the record's prose.
- **A layout in mantle per page kind.** Rejected in MA-[ADR-026](ADR-026.md): the
  members of a line, and what counts as one resting on another, are this
  record's model, not a shape every record shares.
- **Leaving the luria templates until 3.0.** This is the status quo. CI
  already stopped rendering them ([ADR-207](ADR-207.md)), so the files were frozen at
  whatever main last wrote, and every edit to a line moved them further
  from the record.

## Consequences

- Docs, Pages and Promote pin mantle at the merge of dmarx/mantle#80,
  which added `tree`, `held`, `:vocabulary`, `site:` and materialized
  tables. An older mantle refuses these keys.
- A publication's tables are materialized: as views, the reliance closure
  was evaluated again by every query of every page, and ran DuckDB out of
  memory. The 72 pages now build in 15 seconds.
- A frontmatter key a query reads, if renamed, breaks the query loudly in
  docs-check.
