---
status: Active
title: 'CI no longer regenerates views; a merge to main is followed by concretizing and repairing only'
version: 1
tags:
- record
date: '2026-12-23'
summary: >-
  At the owner's word of 2026-12-23, after stopping a Promote run: "I don't
  think we want to run luria generate anymore, we're publishing through
  mantle now. make sure the merge to main is getting the appropriate
  followup." Promote and Docs keep the follow-up a merge to main needs,
  `luria concretize` and `luria repair` committed to main, then the lint
  and the back-merge into staging, and drop `luria index` and `luria index
  --verify`. The site is mantle's, built from the sources ([ADR-198](ADR-198.md)), so the
  rendered views no longer have a reader CI must keep current.
---

# ADR-tmp575cs: CI no longer regenerates views; a merge to main is followed by concretizing and repairing only

## Context

Since [ADR-198](ADR-198.md) the record is published by mantle, which exports the sources
with luria and builds its own site; it reads no view luria renders. Docs on
a push to main and Promote after a promotion still ran luria's generate
action with views on: `luria index` rewrote the generated documents under
`docs/` and the generated regions, committed them to main, and `luria index
--verify` checked that they render: work on every promotion for files the
site does not use.

On 2026-12-23 the owner stopped a Promote run (51438263327) during that
step. The promotion itself had already been pushed to main (48a5c60f), so
main carried the batch with its temporary codes unconcretized, and neither
the lint of the result nor the back-merge into staging had run.

## Decision

A merge to main is followed by what the sources need, and nothing for the
views:

1. `luria concretize`, which numbers the temporary codes where merges
   serialize, and `luria repair`, committed to main as `docs: repair
   sources`. Both workflows call luria's generate action with `views:
   "false"` and `verify: "false"`, which runs exactly these and pushes the
   commit.
2. The lint, on the commit that step output.
3. The back-merge of main into staging (`.github/scripts/back-merge.sh`),
   so staging carries the permanent codes.

Promote no longer runs `luria index --verify` before it pushes; the lint of
the merged tree still gates the push. Pages still builds after a Docs or
Promote run on main that succeeded, so it publishes only a concretized tree.

The generated documents already on main stay as they are and stop being
updated: `docs/` and the generated regions of README.md and CLAUDE.md, whose
principles list and record description are views. Whether to remove them,
and the views that produce them from luria.yaml, is a separate question for
the owner: the configuration still says they are part of the record
([LU-DP-019](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-19)), and an agent reading this repository's CLAUDE.md reads a
view that will now drift.

## Consequences

- A promotion's follow-up is concretize, repair, lint and back-merge, and
  no longer waits on or fails over a view that does not render.
- Not yet fully true in luria 2.3.0: `luria concretize` ends by running
  `luria index` itself, so a follow-up that has codes to number still
  rewrites the views, and the repair commit carries them. A follow-up with
  nothing to concretize writes none. Making concretize leave the views alone
  is luria's change to make, with the publication configuration the owner
  asked for the same day; until it lands, views go stale only between
  promotions that number something.
- Running `luria index` locally still writes the views.
- The promotion pushed on 2026-12-23 gets its follow-up from the first
  Promote run after this decision merges into staging: staging is then
  ahead of main, so the run merges it, concretizes the batch together with
  what 48a5c60f left temporary, repairs, lints and back-merges.

## Alternatives considered

- **Keep `luria index` and only fix the cancelled run.** It spends each
  promotion on documents no published page reads, which is the owner's
  objection.
- **Drop the whole generate step.** That would leave temporary codes
  unnumbered on main and staging without the codes main assigns; the
  concretize and repair half is what the merge actually needs.
- **Remove the views from luria.yaml in the same change.** It deletes
  documents agents read, CLAUDE.md among them, which is a larger decision
  than the owner made here.
