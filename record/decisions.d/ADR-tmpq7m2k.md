---
status: Proposed
title: 'An agent queries the published record before relying on it, through the record server or a downloaded build'
short_label: "Query the record first"
version: 1
tags:
- record
- process
date: '2026-12-29'
summary: >-
  Agents asked what the record holds have answered from grep, which sees
  neither the site's semantic index nor the links other entries make to an
  entry. The repository now registers mantle's record server, and
  QUERYING.md says which tool answers which question. Where the site can't
  be reached, the Pages workflow's artifact carries the same build, which
  GitHub access alone can fetch and mantle's own code can query. It lasts one
  day, because artifact storage is an account-wide quota. Rejected: relying on a registered server
  without trying it, grep as a silent fallback, and a search written for
  the offline case.
---

# ADR-tmpq7m2k: An agent queries the published record before relying on it, through the record server or a downloaded build

## Context

On 2026-12-27 the owner asked a ChatGPT session whether it had fully
onboarded. It had only searched the Markdown through GitHub: it could not
reach Pages or install packages, and had no record server. The owner: "this
is where the deployment artifacts come in. this should really be part of the
onboarding instructions. we should do something about that." That session
then fetched the Pages artifact through its GitHub connector, queried it, and
drafted this decision and its instructions.

On 2026-12-29 the owner asked a Claude session, which could reach the site,
why it was "grep-ing directly here instead of using the (hopefully) more
reliable mantle mcp". It had no reason but habit. Nothing in this repository
registered the server or mentioned it.

The devlog of 2026-12-23 had already found that checking gaps against the
site's indexes overturned many absences reported from grep. [CLAIM-1611](../claims.d/CLAIM-1611.md) has 17
inbound links, and 15 of the entries that make them appear nowhere in its own
file.

## Decision

1. **The record server is registered in the repository**, in `.mcp.json`,
   from mantle's `main`, as the site is built ([ADR-198](ADR-198.md)).
2. **An agent queries the published record before saying what it holds or
   lacks.** Grep stays the tool for prose, for exact text to edit, and for
   what isn't published yet: `staging` and open pull requests ([ADR-154](ADR-154.md)).
3. **The route is tried, not assumed** ([DP-004](../../docs/design-principles.md#dp-4)): one search and one inbound
   `links` call, the first time a session relies on it.
4. **Where the site can't be reached, the Pages artifact is the fallback.**
   It is the same build, not a second record ([DP-002](../../docs/design-principles.md#dp-2)), and is queried with
   mantle's own code. An agent that still lacks a capability names it, and
   doesn't report an absence it couldn't check.
5. **The artifact keeps its one-day life.** Pages skips a commit it has
   already published, so after a day without a deploy there is none. The
   agent then asks the owner to run Pages by hand, or says what it couldn't
   reach.
6. **QUERYING.md holds the procedure**, and CLAUDE.md, the README and the
   skills point to it.

## Consequences

- Claude Code asks each user to approve the server once. Until then its tools
  are absent, and QUERYING.md's piped command does the same work.
- The server runs mantle's `main` on the user's machine. That is the trust
  the workflows already give it, and a fault there reaches agents at once.
- The fallback adds no storage, and is sometimes missing: over the hundred
  deploys from 2026-11-06 to 2026-12-28, about a quarter of the time.
- Answers lag `staging`. An entry filed today is found by grep, not search.

## First application

Run on 2026-12-29 from the artifact of commit b01f772b, 14,000-odd documents.
Its digest matched. Mantle's server answered both searches from it with
nothing installed; `links` needed DuckDB, and PyArrow gave the same 17 inbound
links to [CLAIM-1611](../claims.d/CLAIM-1611.md). Three things in the draft changed as a result: the script
it wrote around mantle's search was dropped, because the server runs as it is;
its check used [CLAIM-1631](../claims.d/CLAIM-1631.md), whose one inbound link is also in its file, so grep
would have passed it; and the artifact's one-day life was found.

The two steps of the `read-and-file` and `run-lead` skills that check whether
something is already held now use the server, as do [BRIEF-004](../briefs.d/BRIEF-004.md) and [BRIEF-017](../briefs.d/BRIEF-017.md).

## Alternatives considered

- **Treat a registered server as enough.** Its source may be unreachable from
  where the agent runs.
- **Fall back to grep without saying so.** That is the failure that prompted
  this.
- **Rebuild the record, or keep a separate exported index.** Slower, needs the
  same network access, and the index would drift from the site.
- **Write a small search for the offline case.** It would rank differently
  from the site, and need keeping up with it.
- **Keep the artifact seven days**, so that one is nearly always there. This
  was tried in the pull request and withdrawn. Artifact storage is one quota
  for the whole account, and has filled before ([mantle's ADR-006](https://github.com/dmarx/mantle/blob/main/record/decisions.d/ADR-006.md);
  [strata-g's ADR-210](https://github.com/dmarx/strata-g/blob/main/docs/decisions/ADR-210.md),
  which found that public repositories count). GitHub includes 500 MB, or 1 GB on
  Pro. A build is 145 MB, and at about two deploys a day seven days would hold
  about 2 GB.
- **Pin mantle.** [ADR-198](ADR-198.md) dropped the pin, because each change then took two
  pull requests here.
