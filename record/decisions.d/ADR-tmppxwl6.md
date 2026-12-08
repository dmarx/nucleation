---
status: 'Proposed'
title: 'Value pages list entries without summaries past 25, so the site builds'
version: 1
tags:
- record
date: '2026-12-08'
summary: >-
  Every scheme's per-value pages render from record/views.d/value.md.j2. Up to 25 entries a page is luria's full table; past that it lists code, title and status, leaving summaries to the entry and the full index. The Pages build had run out of Quartz's 4 GB heap since 2026-12-05, and value pages repeating every summary were 59 of the vault's 178 MB. Rejected: raising the heap, excluding value pages from the site, and dropping grouped fields.
---

# ADR-tmppxwl6: Value pages list entries without summaries past 25, so the site builds

## Context

The Pages build has failed on every run since 2026-12-05. Quartz runs out
of its JavaScript heap, about 4 GB on GitHub's runner, while parsing the
staged vault: 15,264 pages, 178 MB. The failure reproduces locally with the
heap capped at 4 GB. With 8 GB the same vault builds.

The vault is roughly half sources and half derived pages. The record's own
entries are 78 MB, and they are what the site is for. The generated `docs/`
pages are 88 MB, and 59 MB of that is the per-value pages
(`docs/<scheme>/<field>/<value>.md`): 1,450 pages and 63,036 rows. luria's
shipped value template gives each row the entry's full index row, summary
included. An entry with four topics and a status therefore carries its
summary on five value pages, as well as on its own page and its scheme's
index.

## Decision

- **Every scheme renders its value pages from `record/views.d/value.md.j2`**
  (`templates: {value: ...}`, luria 1.23.0). Up to 25 entries, a page is the
  table luria ships, summaries included. Past 25, it lists each entry's code,
  title and status, and points to the entry and the full index for the
  summary.
- **The threshold is a setting at the top of the template**
  (`full_rows_up_to`), so it is changed in one place.

## Alternatives rejected

- **Raising Node's heap in the Pages workflow.** It builds today, but the
  vault grows with every filing, and the heap would be raised again at the
  next failure. It also leaves the waste that caused the failure. It remains
  the fallback if the record outgrows this saving.
- **Excluding value pages from the site** (`site.exclude`). That loses
  browsing by topic, line and status, which is what the pages are for.
- **Dropping grouped fields** so that fewer value pages exist. That gives up
  navigation the owner chose, for a cost that sits in the rows and not in
  the pages.

## Consequences

The generated `docs/` shrink from 88 MB to 43 MB, and the staged vault from
178 MB to 133 MB. The vault then builds under a 4 GB heap. A reader of a
large value page sees titles, not summaries, and reaches a summary in one
click. Small values read as before.
