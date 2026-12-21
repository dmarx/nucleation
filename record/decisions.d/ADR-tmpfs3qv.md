---
status: Active
title: The record's site is built by mantle and deployed by the Pages workflow;
  Quartz is retired
version: 1
tags:
- record
date: '2026-12-21'
summary: 'At the owner''s word of 2026-12-21. The Pages workflow builds the site
  with mantle''s action (dmarx/mantle) and deploys it through GitHub Actions,
  from the default branch after Docs or Promote, as the Quartz build did. Quartz
  is retired: luria''s site action and `site.social_cards` go, and so does the
  demonstration workflow that pushed mantle''s build to `gh-pages`. The two-hour
  cadence ([ADR-081](ADR-081.md)) is unchanged, and mantle is pinned by commit until it cuts
  a release. Rejected: keeping Quartz with mantle beside it, and deploying from
  the `gh-pages` branch.'
---

# ADR-tmpfs3qv: The record's site is built by mantle and deployed by the Pages workflow; Quartz is retired

## Context

The record has been published by `luria site`, which stages the record's pages and builds them with a pinned Quartz ([LU-ADR-042](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-042.md)). At this record's size the build takes about twenty minutes, and in December it ran out of Quartz's 4 GB heap until the per-value pages were dropped ([ADR-193](ADR-193.md)). mantle (dmarx/mantle) builds a luria record into a static site that queries the record in the browser: list views from `views.yaml`, term indexes, graph views and search. Built for this record on 2026-12-21, it took about four minutes. It was demonstrated on the `gh-pages` branch beside the live Quartz site, without changing what Pages served. The owner, on 2026-12-21: "let's make the mantle workflow the primary workflow on nucleation with the quartz workflow retired", deployed through GitHub Actions, mantle's own idiom.

## Decision

1. **The Pages workflow builds the site with mantle's action** and deploys it with `deploy-pages`, from the default branch, after Docs or Promote completes, as the Quartz build did. Settings → Pages → Source stays "GitHub Actions".
2. **Quartz is retired.** The build no longer calls luria's `actions/site`, and `site.social_cards`, which only Quartz read, leaves luria.yaml. The demonstration workflow that pushed mantle's build to `gh-pages` is removed. The branch itself is left for the owner to delete.
3. **The cadence is unchanged** ([ADR-081](ADR-081.md)): at most one deploy every two hours, with a scheduled catch-up. A four-minute build makes a shorter interval possible; that is a change to [ADR-081](ADR-081.md), not made here.
4. **mantle is pinned by commit** until it cuts a release.

## Consequences

- The published site is mantle's: views query the record in the browser rather than reading pre-rendered pages, and a line's page shows its LINE body above its entries ([ADR-tmpwpxez](ADR-tmpwpxez.md)).
- A failure in mantle's build now stops the site from updating. The previous deployment stays up until a build succeeds.
- What the site shows is set by `views.yaml` and mantle, not by luria's site options.

## Alternatives considered

- **Keep Quartz, and publish mantle's build beside it.** Two sites of one record, one of them near its heap limit.
- **Deploy mantle's build from the `gh-pages` branch.** It works, as the demonstration showed, but needs a token that writes to the repository, and it keeps a build artifact in git; an Actions deployment needs neither.
