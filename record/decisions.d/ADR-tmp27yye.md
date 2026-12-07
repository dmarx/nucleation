---
status: Proposed
title: "A delegated worker's report is a file named for its brief, run and shard, on a branch of the worker's own, and its reply only points to it"
version: 1
tags:
- record
date: '2026-12-07'
summary: >-
  A delegated worker writes its report to
  `scratch/workers/<brief>/<run>/<shard>.md`, on a branch of its own with
  no pull request, as [ADR-108](ADR-108.md)'s readers keep their notes, and commits and
  pushes it as it goes. Its reply gives the path, the branch, the commit
  and counts, not the findings. If the write is refused, the lead saves
  the reply at the same path. A standing instruction for every worker
  ([ADR-tmp8hac8](ADR-tmp8hac8.md)). Every recorded refusal to write a report file was in the
  session's scratchpad; readers' notes in the repository were written
  throughout. Rejected: findings in replies, which the lead had to dig
  out; a shared findings file. The owner, on the retrospective of
  2026-12-07: "I would've thought they'd be writing their reports to
  clearly labeled file names instead of making the lead guess at an
  entry in a shared document."
---

# ADR-tmp27yye: A delegated worker's report is a file named for its brief, run and shard, on a branch of the worker's own, and its reply only points to it

## Context

A delegated worker's findings come back as its final reply. The lead
extracts them, saves them and files from them. In the promotion review
of 2026-12-07 the lead extracted the workers' tables from their replies
by searching for markers. The extraction picked up the brief's own text
rather than the findings and had to be redone with a narrower marker, and
one reply had no table at all and had to be found by a phrase. The owner, on the retrospective: "I
would've thought they'd be writing their reports to clearly labeled file
names instead of making the lead guess at an entry in a shared
document", and "workers are supposed to be persisting their notes into
ephemeral per-worker branches".

The reason they were not is recorded three times. The curation entry of
2026-11-17: "Subagents could not write report files to the scratchpad.
The harness refused them, so the reports came back as messages." The
brief `provenance-repair` (v1) and `membership-sweep` say the same, and
the read-and-file skill tells the lead to ask for the report as a reply.
Every recorded refusal was of a file in the session's scratchpad, named
as a report. Readers' running notes under [ADR-108](ADR-108.md), a file in the
repository's `scratch/readers/` on a branch of the reader's own, are
named in twenty curation entries, and none records a refused write. What
those entries do record is the other end: the session's git proxy
refused to delete the remote reader branches (HTTP 403, 2026-11-21), and
they were left for the owner.

## Decision

1. **A worker's findings are a file in the repository**, at
   `scratch/workers/<brief>/<run>/<shard>.md`: the brief's name, a run key
   the lead gives (a date and a word), and the shard's key. Not the
   session scratchpad.
2. **On a branch of the worker's own**, `claude/workers/<run>-<shard>`,
   cut by the lead from the run's branch, with no pull request, as
   [ADR-108](ADR-108.md)'s readers' notes are. The worker writes the file as it goes and
   commits and pushes it after each step, at the least once at the end.
   It commits nothing else, never force-pushes, and pulls before a second
   push.
3. **The reply points to the file**: its path, the branch, the commit,
   and counts the lead can check against the file. The reply does not
   repeat the findings.
4. **If the write is refused anyway**, the worker says so and returns the
   findings as its reply, and the lead saves the reply at the same path
   on the same branch, so the run's findings are still a file with that
   name. The brief records the refusal under "Known failure modes".
5. **The files go when the run is filed.** The lead removes the worker
   worktrees and deletes the worker branches once the run's pull request
   has merged; what matters is in the record, the curation entry and the
   devlog notes. Where the session may not delete a remote branch, the
   curation entry lists the branches for the owner, as it did for the
   reader branches of 2026-11-21. Downloaded texts are never committed
   ([ADR-108](ADR-108.md)).
6. **It is a standing instruction for every worker** ([ADR-tmp8hac8](ADR-tmp8hac8.md)): a
   section of `.claude/briefs/parts/standing/all.md.j2`, so every rendered
   brief carries it. A brief's own `{OUT}` parameter, where it has one,
   names this path.

## Alternatives considered

- **Keep findings in replies.** The lead guesses at the findings' extent
  in a reply, and the reply is lost with the conversation unless saved.
  The owner rejected it.
- **Write to the session scratchpad.** Where the refusals happened, and
  invisible to the owner in flight.
- **One shared findings file on the run's branch.** Workers would contend
  for it, and the lead would still pick out each worker's part: the
  "entry in a shared document" the owner named.
- **Commit findings into the run's pull request.** Puts working files in
  a reviewed diff and on the default branch.

## Consequences

The first application is this pull request:

- the standing instructions for every worker (`parts/standing/all.md.j2`)
  carry the rule, so every rendered brief does; the reader, writer and
  committer parts say the findings file is the one thing a worker of
  their kind commits;
- the 17 current briefs say "Your report" where they said "Your reply",
  "Report" or "Your output", and write it to `{FINDINGS}`; each is bumped
  a version with the change recorded. Their own `{OUT}` work products (a
  manuscript's outline, an audit file, a compiled table) stay where they
  were; provenance-repair's report file and the judges' result files are
  now `{FINDINGS}`;
- the briefs README tells the lead how to set up a worker's branch and
  file, read the report from it and clean up; the read-and-file skill's
  step 6 drops "ask for the report as its reply". A single work's reader
  keeps its [ADR-108](ADR-108.md) notes file, `scratch/readers/<key>.md`, which is its
  findings file.

The cost: a run of N shards leaves N branches on the remote wherever
this session may not delete them, all under `claude/workers/<run>-`, so
the owner can delete a run's branches at once. One branch per run, with
a file per worker, would leave one; it was not chosen, because workers
pushing to one branch at once contend for it, which per-worker branches
were adopted to avoid ([ADR-108](ADR-108.md)), and the owner asked for per-worker
branches.

Whether the harness lets a worker write the file at this path is
untested. The fallback in item 4 keeps the file name either way, and the
first run under this rule says which happened, in its devlog notes.
