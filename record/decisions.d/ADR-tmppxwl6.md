---
status: 'Proposed'
title: 'The site does not publish the per-value pages, so it builds'
version: 1
tags:
- record
date: '2026-12-08'
summary: >-
  The per-value pages (`<view>/<field>/<value>.md`) are still generated but are left out of the Pages site by `site.exclude`, one pattern per grouped field. The Pages build had run out of Quartz's 4 GB heap since 2026-12-05, and these 1,450 pages were 59 of the vault's 178 MB. luria cannot stop generating them, so the site leaves them out for the time being. Rejected: a compact value template (passed with under 12% headroom), and raising the heap alone.
---

# ADR-tmppxwl6: The site does not publish the per-value pages, so it builds

## Context

The Pages build has failed on every run since 2026-12-05. Quartz runs out of
its JavaScript heap, about 4 GB on GitHub's runner, while parsing the staged
vault: 15,264 pages, 178 MB. The failure reproduces locally with the heap
capped at 4 GB.

The per-value pages (`docs/<scheme>/<field>/<value>.md`: a topic's, a line's
or a status's page in a scheme's index) were 1,450 of those pages and 59 MB.
luria's value template repeats each entry's full index row, summary
included, on every value the entry holds. luria 1.23.0 renders a page for
every grouped field and has no setting to stop that.

## Decision

- **For the time being, the site does not publish the per-value pages.**
  `site.exclude` in `luria.yaml` lists each grouped field's directory, one
  pattern per field. `luria index` still writes the pages to `docs/`, where
  they stay browsable on GitHub.
- **A field that gains value pages is published until it is listed.** The
  list is derived from the configuration once, by hand, and a new grouped
  field needs a line of its own.

## Alternatives rejected

- **A compact value template** that lists code, title and status past 25
  entries. It cut the vault to 133 MB, and the build passed at a 4 GB heap
  but failed at 3.5 GB. That headroom is too thin for a record that grows
  daily.
- **Raising Node's heap alone.** It hides the waste rather than removing it.
  It remains available if the site outgrows this saving.

## Consequences

On the site, a scheme index's links to its value pages lead to GitHub
instead of to site pages. The site is no longer browsable by topic, line or
status, until luria can stop generating these pages or a smaller page
replaces them.
