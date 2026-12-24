---
status: Active
title: 'The record publishes no markdown copy of its chains or its outline; the site shows them'
version: 1
tags:
- record
date: '2026-12-24'
summary: >-
  At the owner's word of 2026-12-24: "I want mantle to continue publishing
  nucleation's chains to the web site publication, I just don't want the
  text file versions of those publications." The five chains keep their
  declarations in luria.yaml. luria walks and checks them, and the site shows
  them, built by mantle from those declarations ([ADR-198](ADR-198.md)). None of them names
  an `output:` any more, which luria 2.5.0 allows. The six markdown pages are
  removed: the five chain pages and the arguments-by-conclusion outline.
  Rejected: having mantle's publication write the pages to the repository, and
  leaving the frozen copies in place ([ADR-207](ADR-207.md)).
---

# ADR-tmpqpazl: The record publishes no markdown copy of its chains or its outline; the site shows them

## Context

Since [ADR-207](ADR-207.md), CI no longer regenerates the markdown views committed to the
repository, so the copies under `docs/` stopped changing on 2026-12-23. Six
of them came from luria.yaml's graph declarations: the five chains
(`docs/lineage.md`, `docs/theory-lines.md`, `docs/argument-lines.md`,
`docs/revisions.md`, `docs/term-revisions.md`) and the outline of
`argued_for` and `argued_for_undercut` (`docs/arguments-by-conclusion.md`).
The site shows all six as graph views: mantle builds them from the same
declarations, in the browser, from the current sources.

mantle can now write those pages to the repository itself, as a `chain` or
`outline` binding in views.yaml, with the same lines luria wrote. The
exception is a step in a loop, which mantle writes flat. [ADR-207](ADR-207.md) left open
whether the frozen copies should go. The owner, 2026-12-24, answered for these
six: "if I wanted these pages published as markdown files it would be on
mantle to publish them, but I don't so we should remove them", and "I want
mantle to continue publishing nucleation's chains to the web site
publication, I just don't want the text file versions of those
publications."

## Decision

1. **The chains stay declared, with no `output:`.** luria.yaml's `chains:`
   still says what each chain walks, its facets and its invariant, so luria
   still checks it: a cycle, and a step that crosses lines. mantle still
   builds the site's view of it. Since luria 2.5.0 a chain may name no page,
   and none of these does. CI moves to 2.5.0 with this decision, and the Pages
   build moves to a mantle that runs it.
2. **The six pages are removed.** No markdown copy of a chain or of the
   outline is committed, by luria or by mantle.
3. **The outline's patterns keep their shared `output:`.** mantle joins
   patterns into one site view by that key, so it is what makes
   arguments-by-conclusion one view rather than two. CI writes nothing there
   ([ADR-207](ADR-207.md)). It is the one place a removed path is still named. It can go
   when mantle takes a site view's grouping from somewhere else.
4. **References to the pages point at the site.** The map template, and the
   executive summaries it wrote, now say where a line's chains of support
   are: the site's argument view.

## Alternatives considered

- **mantle writes the pages to the repository.** mantle can now do this with
  `chain` and `outline` bindings, matching luria's pages. But it publishes a
  second copy that nobody asked for, and the site already serves the current
  one.
- **Leave the frozen copies ([ADR-207](ADR-207.md)).** They agree with the sources less every
  day and still look authoritative. A reader of `docs/argument-lines.md` would
  be reading 2026-12-23's record without being told.
- **Drop the chains from luria.yaml.** Then the site loses its views of them,
  and luria stops checking for cycles and line crossings. The owner wants the
  site's views kept.

## Consequences

- A reader in the repository finds the chains on the site, not in `docs/`.
- `luria index`, run by hand, writes no chain page, but would still write
  `docs/arguments-by-conclusion.md` (point 3).
- Generated pages that are still frozen (`docs/lines/`, and the generated
  regions of the README and CLAUDE.md) may still name a removed page.
  [ADR-040](ADR-040.md) and [ADR-075](ADR-075.md) name `docs/argument-lines.md` as the design was then.
  Neither is changed here.
