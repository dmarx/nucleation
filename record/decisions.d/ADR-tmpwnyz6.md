---
status: Active
title: 'Briefs are documents mantle publishes with their standing instructions'
version: 1
tags:
- record
date: '2026-12-24'
summary: >-
  At the owner's word of 2026-12-24: "mantle should own briefs too." Each
  brief is a BRIEF document in `record/briefs.d/`, with its slug as its
  name and the `briefs` vocabulary read off the documents. A brief names
  its role's standing instructions in `preface:`, which luria requires,
  and its shared rule texts in `parts:`. The standing instructions and the
  shared rule texts are passages (SEC). mantle publishes each brief to
  `docs/briefs/<slug>.md`, and their index, as files that CI commits on
  main ([ADR-tmp39yq0](ADR-tmp39yq0.md)). `render_brief.py` runs the same publication from a
  branch. This replaces ADR-189's mechanism (Jinja templates and the
  `brief` view) and keeps what it decided. Rejected: keeping the templates
  for mantle to render, and a brief-rendering script of the record's own.
influenced_by:
- ADR-189
- ADR-163
- ADR-tmp39yq0
---

# ADR-tmpwnyz6: Briefs are documents mantle publishes with their standing instructions

## Context

[ADR-189](ADR-189.md) made each brief a Jinja template that luria's `brief` view
rendered with the standing instructions of its kind of worker. luria 3.0
renders nothing ([LU-ADR-171](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-171.md)), and the owner said on 2026-12-24 that
"mantle should own briefs too". mantle renders no templates (MA-[ADR-010](ADR-010.md)):
it composes passages ([ADR-tmp39yq0](ADR-tmp39yq0.md), MA-[ADR-026](ADR-026.md)).

The 26 templates were static prose apart from two constructs: one
`standing(role)` call under the title, and two includes in `read-work` of
shared rule texts (copies and routes).

## Decision

1. **A brief is a BRIEF document** (`record/briefs.d/`), with `slug` its
   name. The `briefs` vocabulary is read off the documents (`source:
   BRIEF`), as `lines` and `works` are, so a brief's title and summary are
   its label and blurb. Its frontmatter keeps what the template's did:
   `purpose`, `used`, and the version as `revision`. A record document's
   `version` asks for a `history:` ([ADR-019](ADR-019.md)); a brief's history is its
   Changes section, as it was.
2. **Its standing instructions are its `preface:`**, the passage for its
   role, and luria requires the field: a brief without them fails the
   lint, as one without the call did ([ADR-189](ADR-189.md) point 4).
   - Each role's passage, "Standing instructions", has two parts: the
     passage for all workers ([SEC-tmpu9fg6](../passages.d/SEC-tmpu9fg6.md)) and the role's own
     ([SEC-tmpyuowl](../passages.d/SEC-tmpyuowl.md) readers, [SEC-tmpxgjlp](../passages.d/SEC-tmpxgjlp.md) writers, [SEC-tmp53cx4](../passages.d/SEC-tmp53cx4.md)
     committers).
   - These are what `parts/standing/` held, word for word.
3. **Shared rule texts are passages a brief lists in `parts:`**: the
   rules for a lawful copy ([SEC-tmp80vco](../passages.d/SEC-tmp80vco.md)) and the known routes and traps
   ([SEC-tmp8rrf0](../passages.d/SEC-tmp8rrf0.md)). The skills point to them by code.
4. **mantle publishes each brief and the index as files**
   (`docs/briefs/<slug>.md`, `docs/briefs/README.md`, views.yaml `files`).
   Docs and Promote commit them on main ([ADR-tmp39yq0](ADR-tmp39yq0.md)).
   `scratch/tools/render_brief.py` runs the same publication from a branch
   into a temporary directory. It needs a mantle checkout and exports the
   whole record, so it takes a few minutes where the luria view took
   seconds.

[ADR-189](ADR-189.md)'s other points stand: the roles, a brief stricter than its
standing instructions but never looser, and a rule that binds a kind of
worker added to its passage, not to each brief.

## What a worker sees that changed

Each page was compared with luria 2.5.0 rendering the template fresh on a
staging worktree. Apart from the following, every line is identical:
- The page no longer opens with the brief's frontmatter block. Its
  version and uses are on the BRIEF document.
- The heading is the brief's title, without "Brief: ".
- The standing instructions gain subheadings: "All workers", then the
  role's.
- In `read-work`, the copies rules and the routes and traps come at the
  end, as sections of their own. A composition lays a part out after the
  brief's own text, not inside it. The brief already said "under the
  rules below".

Two briefs' index labels became their titles (`exec-weak-points`,
`file-reading`).

## Alternatives considered

- **Keep the templates and have mantle render them.** MA-[ADR-010](ADR-010.md) rejected
  a template language in mantle. The templates had no logic left to keep:
  each was one call and prose.
- **A brief-rendering script in this record.** It would compose the same
  passages a second way, in a second implementation that has to stay in
  step with mantle's ([DP-004](../../docs/design-principles.md#dp-4)).
- **Leave the briefs in `.claude/briefs/` as plain markdown, outside the
  record.** Their citations would then be checked only as a working
  document's. Nothing would require a brief to carry its standing
  instructions.

## Consequences

- Editing a brief means editing its document, and the lint checks it as
  record prose. `record/briefs.d/` and `record/passages.d/` join the
  `working` paths, so a retired rule cited there is caught as before.
- A new brief is `luria new brief`, and it joins the vocabulary by
  existing.
- Rendering a brief on a branch is slower and needs mantle.
