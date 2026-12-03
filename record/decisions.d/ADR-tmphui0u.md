---
status: Active
title: "Briefs for delegated work are persisted in .claude/briefs, versioned, and reused rather than rewritten"
version: 1
tags:
- record
- mechanism
date: '2026-12-02'
summary: >-
  At the owner's word of 2026-12-02: "we shouldn't be reinventing these
  every time we invoke them. we should persist these prompts somewhere so
  we can iterate on them, and in particular so we can reuse the versions
  that work well." The prompts given to delegated workers (readers,
  filers, writers, checkers) now live in `.claude/briefs/`, one file per
  brief. Each has a version, a status, the runs it was used in with their
  outcomes, its parameters, its known failure modes and its changes. A
  worker is pointed at the file with its parameters, never handed a
  paraphrase. A brief is fixed in the pull request of the run that showed
  the flaw. Rejected: keeping briefs in the skills, which say how work is
  done, not what a worker is told; keeping them in the scratchpad, which
  is lost with the session; and writing each brief afresh, the status quo
  that produced the narrative-as-membership error twice.
---

# ADR-tmphui0u: Briefs for delegated work are persisted in .claude/briefs, versioned, and reused rather than rewritten

## Context

Large filings and reviews are done by delegated workers, each sent a
brief. Until now each brief was written for its run and saved only in
the session's scratchpad. Then it was lost.

On 2026-12-02 one session wrote five briefs:
- the exchange segment ledger;
- the segment filing;
- summary polishing;
- summaries from line views;
- a black-sheep recheck.

The fourth carried an error, membership judged by the writer's narrative
with `line` treated as single-valued. It produced 971 proposed moves,
most of them wrong ([ADR-tmprvith](ADR-tmprvith.md), version 3). The error had first
appeared in an earlier experiment's brief, and it was copied forward by
paraphrase, because nothing kept the version that had been reviewed.

The owner asked for the prompts to be persisted, so that they can be
iterated on and the versions that work can be reused.

## Decision

- **Briefs live in `.claude/briefs/`**, one file per brief, with an index
  in `.claude/briefs/README.md`.
- **Each brief carries frontmatter:**
  - `name`;
  - `version`;
  - `status` (current or retired);
  - `purpose`;
  - `used`, a list of runs, each with its date, pull request and outcome.
- **Each brief carries sections:**
  - "Parameters", each named `{NAME}`;
  - the brief itself;
  - "Known failure modes";
  - "Changes".
- **A worker is pointed at the file.** The invoking message gives the
  path and the parameters, and names the version used. It does not
  paraphrase the brief. A paraphrase is an unreviewed version.
- **A brief is fixed where its flaw shows.** The pull request of the run
  that exposed the flaw bumps the version, records the failure mode and
  the change, and adds the run to `used`. That is [DP-003](../../docs/design-principles.md#dp-3) applied to the
  record's own delegation: a correction made twice becomes part of the
  brief.
- **Retire by status, never by deletion.** A retired brief keeps its text
  and names its replacement.
- **Skills and briefs are kept apart.** A skill says how a kind of work is
  done. A brief is what one worker is told. The reader's brief for a
  single work stays in the read-and-file skill, where it already is.

## Alternatives considered

- **Keep briefs inside the skills.** Skills are read by the lead, and they
  change by decision. Briefs are read by workers, and they change after
  every run that shows a flaw. Mixing the two would make a skill change
  with every run, or a brief wait on a decision.
- **Keep them in the session scratchpad.** That is the status quo, and it
  is lost when the session ends. It is why the narrative error was copied
  forward.
- **Write each brief afresh.** It costs a rewrite each time, and the
  rewrite drops what the last run taught.

## Consequences

- **First application.** In this pull request:
  - the session's five briefs are persisted with their parameters:
    - `exchange-ledger` (v1);
    - `exchange-filing` (v1);
    - `summary-from-view` (v2, carrying [ADR-tmprvith](ADR-tmprvith.md) v3's corrected test);
    - `black-sheep-recheck` (v1);
    - `summary-polish` (retired).
  - **The first run from a persisted brief** is the recheck of the twenty
    summaries' black-sheep sections, from `black-sheep-recheck` v1 in the
    workshop pull request. Its outcome is recorded in the brief's `used`
    list.
- **CLAUDE.md and the read-and-file skill point here.**
- **What it costs:** a line of bookkeeping per run, and the discipline of
  editing a brief rather than working around it in the invoking message.
