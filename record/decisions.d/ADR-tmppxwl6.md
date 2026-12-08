---
status: 'Proposed'
title: 'The record declares no value views, so it generates no per-value pages'
version: 1
tags:
- record
date: '2026-12-08'
summary: >-
  On luria 2.0.0 a per-value page (`<view>/<field>/<value>.md`) exists only because a view with `each: SCHEME.field` renders it, and this record declares none. luria index deletes the 1,434 pages it wrote before, the scheme indexes name each value with its count unlinked, and the site, which had run out of Quartz's 4 GB heap since 2026-12-05, builds again. A view brings back the pages of one field when they are wanted. Rejected: excluding the pages from the site with one site.exclude pattern per field, a compact value template, and raising the heap alone.
---

# ADR-tmppxwl6: The record declares no value views, so it generates no per-value pages

## Context

The Pages build has failed on every run since 2026-12-05. Quartz runs out of
its JavaScript heap, about 4 GB on GitHub's runner, while parsing the staged
vault: 15,264 pages, 178 MB. The failure reproduces locally with the heap
capped at 4 GB.

The per-value pages (`docs/<scheme>/<field>/<value>.md`: a topic's, a line's
or a status's page in a scheme's index) were 1,450 of those pages and 59 MB.
luria's value template repeats each entry's full index row, summary
included, on every value the entry holds. luria 1.23.0 rendered a page for
every grouped field and had no setting to stop that. luria 2.0.0 renders a
value page only where a view declares one (`each: SCHEME.field`).

## Decision

- **The record declares no value view.** `luria index` generates no
  per-value page and deletes the ones it wrote before. A scheme's index names
  each value with its count, without a link.
- **A field's pages come back by declaring a view for it**, e.g. the `line`
  pages of CLAIM if the argument wants them. `luria upgrade value-views` would
  declare every field's view and is not run here.

## Alternatives rejected

- **Excluding the pages from the site** with `site.exclude`, one pattern per
  grouped field (this pull request's first form). The build passed, but the
  pages stayed generated and committed, and the 52 patterns were a list
  derived by hand that a new grouped field would escape.
- **A compact value template** that lists code, title and status past 25
  entries. It cut the vault to 133 MB, and the build passed at a 4 GB heap
  but failed at 3.5 GB. That headroom is too thin for a record that grows
  daily.
- **Raising Node's heap alone.** It hides the waste rather than removing it.
  It remains available if the site outgrows this saving.

## Consequences

Neither the site nor GitHub can be browsed by topic, line or status: the
scheme index's grouped sections are the only view by value. Nothing outside
`docs/` linked to the pages (no skill, brief or script); one workbench entry
and two scratch drafts mention one in prose. The site's headroom is the same
as with the exclusions, because Quartz sees the same pages.
