---
status: Proposed
title: 'A style guide generated from the decisions tagged style'
version: 1
tags:
- record
date: '2026-11-29'
summary: >-
  Decisions that set a standing rule for how entries are written carry the
  tag `style`, and a view renders them into one page, docs/style-guide.md:
  each rule's title, code and Decision section, in force first, proposed
  after. Decisions stay where they are; the guide is derived and never
  hand-kept ([DP-002](../../docs/design-principles.md#dp-2)). First application: eight decisions tagged as a
  sample ([DP-007](../../docs/design-principles.md#dp-7)). Rejected: a separate GUIDE scheme, which `luria
  migrate`'s `move_doc` would make cheap to populate, because one kind of
  rule would then live in two schemes; and a hand-written style guide,
  which would drift.
---
<!-- inactive-ok-file: ADR-151 — Proposed; tagged in the sample -->

# ADR-tmpe2wbe: A style guide generated from the decisions tagged style

## Context

Some decisions record a choice made at a point in time ("add the EXEC
scheme"). Others set a standing rule applied every time an entry is
written ("titles are addresses"; "a reading's promote_when asks only for
what its title asserts"). A writer needs the second kind all together,
and today has to find them among about 150 decisions.

On 2026-11-29 the assistant proposed a compiled style guide, as the
cheapest fix. The owner pointed out that Luria's migrations can move
documents between schemes (`move_doc`), so a separate scheme would be
cheap too, and then chose the view: "I'm on board with deriving a
single-document-styleguide from ADRs via a view. We could then just add a
tag to the ones we want in the view."

## Decision

- **A decision tag, `style`,** in the `adr-tags` vocabulary: a standing
  rule for how entries are written, applied each time one is. A decision
  may carry it beside its other tags.
- **A view, `style-guide`,** renders `docs/style-guide.md` from
  `record/views.d/style-guide.md.j2`. For each decision tagged `style` it
  prints the title and code and the Decision section, the rule as
  decided, leaving context and reasons to the decision's own page (the
  owner deferred the choice on 2026-11-29: "I'll defer to you"). Those
  in force come first, then the proposed ones under their own heading.
  The page is generated and never edited ([DP-002](../../docs/design-principles.md#dp-2)).
- **What gets the tag.** A decision whose Decision section a writer
  applies while writing an entry: a field's meaning, a title rule, a
  citation rule, how an account or argument is written. Not a decision
  about process (branches, merges, CI), schemes or vocabularies, though
  one decision may be both.
- **To change a rule,** change or supersede its decision, as now. To add
  a rule to the guide, tag its decision.
- **Sample first ([DP-007](../../docs/design-principles.md#dp-7)).** Eight decisions are tagged in this change:
  - [ADR-002](ADR-002.md), `published:` is the exact date of first appearance;
  - [ADR-038](ADR-038.md), a concept the record defines is cited by its TERM;
  - [ADR-052](ADR-052.md), ordinal first;
  - [ADR-060](ADR-060.md), bears_on against answers;
  - [ADR-065](ADR-065.md), promote_when asks only for what the title asserts;
  - [ADR-136](ADR-136.md), an argument's title names its route;
  - [ADR-148](ADR-148.md), titles are addresses;
  - [ADR-151](ADR-151.md), a synthesis states one argument.

  The rest are tagged once the owner has read the rendered page.

## Alternatives considered

- **A GUIDE scheme, populated by `move_doc`.** Cheap, as the owner noted.
  But a rule would then live in a different scheme from the decision that
  set it, and some decisions are both a choice and a rule. A tag lets one
  document be both.
- **A hand-written style guide.** A projection of the decisions, kept by
  hand; [DP-002](../../docs/design-principles.md#dp-2) says it drifts.
- **Status quo.** Writers keep finding the rules by search, and miss some.

## Consequences

- The record gets one page a writer can read before writing.
- Tagging is a judgement made once per decision. The test above draws the
  line, and a mistagged decision shows up on the page.
- A rule's wording on the page is its decision's. A decision whose
  Decision section reads poorly as a rule shows on the page as such, and
  is a reason to correct its wording in place (a version bump).
