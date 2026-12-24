---
status: Active
title: 'The style guide is a file mantle publishes, and the backlog is a page of the site'
version: 1
tags:
- record
date: '2026-12-24'
summary: >-
  At the owner's word of 2026-12-24: "the style guide should be markdown
  published by mantle. backlog should be a query view published on the web
  frontend." The style guide is two passages and two SQL queries in
  views.yaml, and mantle writes `docs/style-guide.md` from them. Docs and
  Promote write and commit it on main after concretizing, and a pull request
  lays it out as a check (MA-[ADR-026](ADR-026.md)). The backlog is four passages, three
  queries and one shared table. mantle lays them out as a page of the site,
  `#/page/backlog`, with one page per method, and commits no markdown copy.
  luria's templates and `views:` entries for both are removed, and so is
  `docs/backlog/`. This reverses [ADR-207](ADR-207.md) for the style guide only.
  Rejected: a layout in mantle per page kind, Jinja in mantle, and a
  frozen copy of the style guide.
influenced_by:
- ADR-207
- ADR-208
- ADR-172
- ADR-157
---

# ADR-tmp39yq0: The style guide is a file mantle publishes, and the backlog is a page of the site

## Context

luria 3.0 renders nothing ([LU-ADR-171](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-171.md)), and luria's `views:` still held
eleven Jinja templates of this record. The owner sorted them on
2026-12-24:

> build mantle views for the argument pages. the style guide should be
> markdown published by mantle. backlog should be a query view published on
> the web frontend. mantle should own briefs too.

This decision covers the first two: the style guide ([ADR-157](ADR-157.md)) and the
backlog ([ADR-172](ADR-172.md)). Briefs and the argument pages follow, each with its own
decision.

Since [ADR-207](ADR-207.md), CI writes no markdown views, so a file that should stay
current needs a writer other than `luria index`.

## Decision

1. **Both are compositions of passages** (the SEC scheme,
   `record/passages.d/`). Each passage names a SQL query in `views.yaml`, and
   mantle lays the query's rows out with a generic layout (MA-[ADR-026](ADR-026.md)). The
   selection lives in this record's SQL and the prose in its passages.
   mantle holds nothing specific to this record.

2. **The style guide is a file.**
   - `views.yaml` binds `docs/style-guide.md` under `files:`.
   - Docs, on a push to main, writes and commits it with mantle's publish
     action after concretizing. Promote does the same after a promotion.
   - Docs-check, on a pull request, lays it out without committing, so a
     passage tree or query that no longer composes fails before merge.
   - This reverses [ADR-207](ADR-207.md) for this one file. The other frozen views are
     unchanged.

3. **The backlog is a page of the site only.**
   - `views.yaml` binds it under `pages:` as `#/page/backlog`, plus
     `#/page/backlog-method/<method>` for each term of `lead-methods`.
   - The three queries share one table, `open_leads`.
   - `docs/backlog/` and its templates are removed, and `docs/README.md`
     links the site.

4. **luria's `views:` loses `style-guide`, `backlog` and `backlog-index`,**
   and their templates are deleted.

## What changed against luria's render

Each page was compared with luria 2.5.0 rendering its template fresh on a
worktree of staging:
- The style guide's 13 rules in force are byte-identical, links included.
- Every row of the backlog's eight pages is identical.
- The deliberate differences:
  - "Proposed rules" and "By method" are `##` sections, with their entries
    one level down.
  - The intros say the backlog is built with the site.
  - An empty proposed section says "*None.*" where luria left it out.

## Alternatives considered

- **A layout in mantle per page kind.** Rejected in MA-[ADR-026](ADR-026.md): a
  backlog's columns are this record's choice, not a shape every record
  shares.
- **Leaving the style guide frozen.** The style guide is where a writer
  checks a rule. A copy that stops changing when a style decision changes
  misleads exactly the person it is for.
- **The backlog as a file as well.** The owner asked for a page of the site.
  A file would be a second copy to keep current.

## Consequences

- The Pages, Docs and Promote workflows pin mantle at the merge of
  dmarx/mantle#76. An older mantle refuses `select: sql`, `tables:` and
  `pages:`, so these keys and the pins move together.
- A frontmatter key a query reads, if renamed, breaks the query loudly in
  docs-check, not silently on main.
