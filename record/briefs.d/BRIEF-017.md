---
number: 17
status: Active
title: Repair missing provenance edges
short_label: "Repair provenance edges"
slug: provenance-repair
summary: adding missing `grounds` and `corroborates` edges so claims credit their
  prior literature
revision: 4
date: '2026-12-24'
preface:
- SEC-002
purpose: Repair missing edges between the record's own entries and the readings
  and works their ideas come from, so that each claim credits its prior literature,
  from a list of candidate edges found by audits or walks.
used:
- date: '2026-12-02'
  pr: the pull request repairing provenance edges from the sketch audits
  outcome: 'v1, one worker, 15 audit candidates plus 8 from OUTLINE v3. Eleven edges
    added (six corroborates, three bounds, one grounds), most candidates left with
    reasons: many were already linked by inbound corroborates that the audits missed.
    Flaws, fixed in v2: the harness refused to let the worker write its report file;
    it did not note the claims whose text its new edges left stale (CLAIM-739).'
---

# BRIEF-017: Repair missing provenance edges

## Parameters

- `{TREE}`: the working tree, a branch cut from `staging`. Edit only the
  entries the repairs touch.
- `{CANDIDATES}`: the candidate edges, each an entry, a work or reading,
  and where it was found (an audit file and section).
- `{SCRATCH}`: a folder of your own for helper scripts.

## Rules

- Do not commit, stage, push, pull or check out. Do not run `luria
  repair`, `link`, `index` or `lint`. You need no network.
- Read `docs/record.md` on `grounds` and `corroborates` (CLAIM, THEORY,
  LIT), [ADR-032](../decisions.d/ADR-032.md), [ADR-044](../decisions.d/ADR-044.md), [ADR-058](../decisions.d/ADR-058.md) and [ADR-094](../decisions.d/ADR-094.md) before you edit. Choose
  the relation from what the entries say, not from the candidate's
  wording.
- **Open both ends of every candidate.** Read the claim's body and the
  reading or work. A candidate is a lead, not a ruling.
- **Prefer a reading to a work.** If a THEORY reads the work, point at
  the THEORY. Point at a LIT only when no reading exists, and say so in
  the report.
- **Choose the relation by dependence**:
  - the claim could not stand without the account, or its text borrows
    the idea: the claim's `grounds`;
  - the account gives independent evidence the claim does not rest on:
    the THEORY's `corroborates`;
  - the account marks a limit the claim's text cites as a limit: the
    THEORY's `bounds`;
  - none of these: leave it, and say why.
- **Write converses never.** `supports`, `corroborated_by` and the
  others are written by CI.
- **Each edited entry gets a history note** in its body, dated, saying
  which edge was added and why, in the record's voice. Follow the
  entry's existing history format if it has one.
- **Not in force?** If the target is Unfetched, Unavailable, Deferred,
  Proposed or Rejected and the source entry is in force, add or extend
  the entry's `<!-- pattern-ok-file: retired-citations CODE — reason -->` directive.
- **A source left stale.** When an edge you add makes the other entry's
  text out of date (it calls the work unread, or says no relation is
  written), add a dated note there too.
- **Inbound edges.** The tree lacks the converses CI writes. Before
  calling an edge missing, read the entry's inbound `links` from the record
  server (QUERYING.md at the repository's root says how), and grep for
  inbound `corroborates`, `bounds` and `grounds` naming it, for what isn't
  published yet.
- **Write bare codes.** Never a link target.
- **Extend while you are there.** If an entry you open names in its
  prose another work the record holds and does not link, treat it as a
  candidate too, and mark it "found in passing".

## What to write in `{FINDINGS}`, under about 150 lines

A table: candidate; decision (added `grounds`, added `corroborates`,
added `bounds`, left); the target used (THEORY or LIT); one line why.
Then the edges found in passing. Then anything you could not decide,
with the question.

## Your report

Under 25 lines: the counts by decision, anything left for the lead, and
then `FILES`: every file you changed, and `{FINDINGS}`.

## Known failure modes

- **Report not written** (v1): the harness refused the report file.
- **Stale text on the other end** (v1): [CLAIM-739](../claims.d/CLAIM-739.md) still called two
  readings unread after they were linked to it.

## Changes

- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-02): report in the reply if the file fails; note stale
  text on the other end; check inbound edges. After its first run.
- v1 (2026-12-02): first version, at the owner's word: "don't hesitate
  to repair missing edges as you identify them, especially as regards
  ensuring we appropriately credit claims to prior literature."
