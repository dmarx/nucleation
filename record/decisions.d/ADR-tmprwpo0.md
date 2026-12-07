---
status: Active
title: "Scope a scripted change before running it"
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Adopted at the owner's word of 2026-12-07, "adopt the six
    working-practice ADRs".
tags:
- mechanism
date: '2026-12-07'
summary: >-
  Before a script changes files, decide which files it may touch from what
  the change is for: often the pull request's own files, sometimes the
  tree. Rejected: a fixed rule that scripted repairs touch only the pull
  request's files (the owner: often good advice, but not always).
---

# ADR-tmprwpo0: Scope a scripted change before running it

## Context

The history-bump helper split codes at hyphens; a tree-wide regex meant to
repair the damage changed files outside the pull request and left a stray
comma, and was reverted and redone on the pull request's files. The
retrospective's draft recommended limiting scripted repairs to the pull
request's files; the owner: "this will often be good advice but not always
and obviously depends on the situation. maybe we can reframe this as a
scoping consideration when developing scripted changes."

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07, and the owner
answered its recommendations on 2026-12-07 (the RETRO quotes the answers).
At the owner's review of the first filing (dmarx/nucleation#1008), each
practice is its own decision, since none is expected to change with
another: "grouping should be an indicator that we suspect that future
changes would impact all members of the group together."

## Decision

Before running a script that changes files, decide which files it may
touch from what the change is for, and build that list explicitly: often
the pull request's own files (`git diff --name-only origin/staging`),
sometimes a directory or the tree. Check the diff against the list before
committing.

## Alternatives considered

- **Only the pull request's files.** Rejected by the owner: a sweep is
  tree-wide by design.
- **Status quo.** A repair aimed at one pull request changed others.

## Consequences

A scripted change states its scope; a diff outside it is a sign the script
is wrong.
