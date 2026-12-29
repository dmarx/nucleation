---
number: 1
status: Active
title: Re-check a summary's black-sheep section
short_label: "Re-check black sheep"
slug: black-sheep-recheck
summary: re-checking a summary's black-sheep section under the corrected test
revision: 5
date: '2026-12-24'
preface:
- SEC-008
purpose: Re-check an existing summary's black-sheep section under the corrected
  test (ADR-162 v3), rewriting the section in place without touching the summary's
  other sections.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/913
  outcome: 'v1, all twenty lines, nine workers. Most first-pass moves were reversed
    into keeps or added lines; no member was left without a line. Flaws found, fixed
    in v2: workers could not update "Gaps for the record", which kept describing
    the old moves; two summaries had no "Members gone through" or "For the owner"
    part; a worker proposed a line-wide sweep the owner had already ruled and applied;
    one worker applied a test of its own narrower than the blurb.'
---

# BRIEF-001: Re-check a summary's black-sheep section

## Parameters

- `{TREE}`: the working tree. Read the record there; write only `{SUMMARY}`.
- `{SUMMARY}`: the summary file whose "Black sheep" section is rechecked.
- `{VIEW}`: the line's view.
- `{LINE}`: the line.
- `{DECISION}`: the path of [ADR-162](../decisions.d/ADR-162.md), if it is not yet in `{TREE}`.
- `{RULINGS}` (optional): owner rulings already applied that bear on
  membership, such as a line-wide sweep, so the worker does not propose
  them again.

## Why

The first black-sheep sections went wrong in two ways:
- writers judged membership by whether a member fitted their own
  summary's narrative;
- they treated `line` as single-valued.

[ADR-162](../decisions.d/ADR-162.md) v3 corrects the test. A member is a black sheep only if it
is not about the line's subject, judged by the line's blurb and
questions. Lines are many-valued.

## Rules

- Do not commit, stage, push, pull or check out. Do not run `luria`
  commands. You need no network.
- Edit only `{SUMMARY}`, and in it only these parts:
  - the "Black sheep" section;
  - the "Members gone through", "For the owner" and "Gaps for the
    record" parts of its workshop notes, where the recheck changes them.
    If the summary lacks one of these parts (an experiment's notes are
    shaped differently), put what it would hold in "Recheck", and mark
    any older note the recheck supersedes as superseded;
  - a new workshop-notes subsection, "Recheck".

  Leave the six sections of the summary as they are.

## What to do

1. Apply the test as the decision states it, judged by the blurb and the
   line's questions. Use no narrower test of your own (for example, "true
   only inside one line's model"). If you think the blurb should be
   narrower, say so under "For the owner" and judge by it as written.
   **A member related (answers, objects to, bears on, refines, rests on)
   to an entry whose first line is this line is about this line's
   subject** ([ADR-085](../decisions.d/ADR-085.md)). Never drop such a member.
   Read [ADR-162](../decisions.d/ADR-162.md)'s black-sheep test (at `{DECISION}`, or in
   `record/decisions.d/`), the
   line's LINE document (`record/lines.d/`, the one whose `slug` is
   `{LINE}`; its summary is the blurb), and the line's
   open questions in `{VIEW}`.
2. For **each** member or group the current section proposes to move,
   drop, re-line or retire, ask one question: **is it about this line's
   subject?** Read its statement, and its body where needed. Then rewrite
   its proposal, in this order of preference:
   1. **keep**: it is about this line's subject. If it is also about
      another line's subject that it does not carry, propose adding that
      line;
   2. **link**: name the relation and the member;
   3. **drop this line**: only if it is not about this line's subject at
      all, and never if that would leave it with no line;
   4. **merge or retire**;
   5. **leave**, with a reason.
3. Keep the members that belong but lack a relation, and their links.
4. For `gamed-evaluators` specifically: the line is the super-line over
   five topic threads (`sycophancy`, `shortcut-learning`,
   `search-and-ranking`, `persuasion-and-influence`,
   `insight-and-delusion`), at the owner's ruling of 2026-12-02, which
   amends [ADR-155](../decisions.d/ADR-155.md). A thread entry belongs on it as an additional line.
   Propose adding the line; never moving the entry off its own.
5. Under "Recheck", give the counts:
   - proposals before, and after;
   - how many became keep, add a line, link, drop, merge or retire, and
     leave.

   Say which drops remain, each with its reason.

## Your report

Under 30 lines:
- the counts;
- the drops that remain, each with a one-line reason;
- any member that would be left with no line;
- then `FILES`.

## Known failure modes

- **Stale gap notes** (v1): the black-sheep section was rewritten, but
  "Gaps for the record" still described the first pass's moves.
- **Missing note parts** (v1): experiment summaries had no "Members gone
  through" or "For the owner", and an older note still named the old
  black sheep.
- **Re-proposing a ruling** (v1): a worker proposed the gamed-evaluators
  sweep, which the owner had ruled and was already applied in another
  pull request. Pass rulings as `{RULINGS}`.
- **Orphans across summaries** (v2's run, found by the compile): each
  worker checked that a member "keeps another line" against its current
  lines. Two summaries each dropped their own line, assuming the other
  kept its line, and 13 members were left with none. A drop is only safe
  once the other line's summary is known to keep it. The compile catches
  this, so drops wait for it.
- **Drops against [ADR-085](../decisions.d/ADR-085.md)** (found by the compile): 66 drops were of
  members that answer, object to, bear on or refine an entry whose first
  line is the dropped line. Such a member is about that line's subject by
  the record's own rule.
- **A private test** (v1): one worker kept a first-pass test narrower than
  the blurb; another worker withdrew it. The decision's test is the only
  test.

## Changes

- v5 (2026-12-21): a line's label and blurb are its LINE document's
  title and summary, in `record/lines.d/`, not a term in luria.yaml
  ([ADR-201](../decisions.d/ADR-201.md)).
- v4 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v3 (2026-12-02): [ADR-085](../decisions.d/ADR-085.md)'s rule stated as part of the test; drops wait
  for the cross-line compile, which finds orphans. After the compile of
  v1's run.
- v2 (2026-12-02): gap notes are in scope; missing note parts handled;
  `{RULINGS}` parameter; no private tests. After its first run.
- v1 (2026-12-02): first version.
