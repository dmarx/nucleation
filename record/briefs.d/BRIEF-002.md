---
number: 2
status: Active
title: Compile the cross-line proposals of a set of summaries
short_label: "Compile line proposals"
slug: cross-line-compile
summary: compiling a set of summaries' membership and link proposals into one table
  for the owner
revision: 2
date: '2026-12-24'
preface:
- SEC-008
purpose: Compile every line-membership and link proposal from a set of executive
  summaries' black-sheep sections into one table, with the conflicts between summaries
  and against decisions, for the owner's review.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/913
  outcome: 'v0, unpersisted. Compiled the first-pass sections faithfully: 166 rows,
    971 members. But the sections themselves were wrong in kind, which the table
    could not show. Its "conflicts between summaries" were mostly artefacts of treating
    `line` as single-valued.'
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/913
  outcome: 'v1, twenty rechecked summaries. 240 line additions (50 settled by a
    ruling), 497 drops, 130 links. It found what per-line rechecks cannot: 13 members
    dropped by every line that held them, and 66 drops of members that relate to
    the dropped line''s own entries (ADR-085). No incompatible relations.'
---

# BRIEF-002: Compile the cross-line proposals of a set of summaries

## Parameters

- `{TREE}`: the working tree. Read the record there.
- `{DIR}`: the directory of summaries (`<line>.md`), each with a "Black
  sheep" section and workshop notes.
- `{VIEWS}`: the directory of line views.
- `{OUT}`: the table to write, usually `{DIR}/CROSS-LINE.md`.
- `{RULINGS}`: owner rulings already applied that bear on membership.
  Proposals they settle are marked "settled", not counted as open.
- `{DECISIONS}`: the decisions the proposals answer to, such as the
  black-sheep test and rules about particular lines.

## Rules

- Write only `{OUT}`. Do not commit, stage, push, or run luria commands.
  You need no network.
- `line` holds several values. **A member two lines both keep is not a
  conflict.** A conflict is:
  - one summary proposes dropping line X from a member while X's own
    summary keeps it;
  - two summaries propose incompatible relations for the same pair;
  - a proposal runs against a decision or a ruling;
  - a drop would leave a member with no line.
- Check each member's status and current lines in `record/` yourself. A
  change to a held (Active) entry waits on the owner; mark it.

## What to write in `{OUT}`

1. **A header**: what was compiled, from which sections and when, and
   that every row is a proposal.
2. **Summary counts**:
   - proposals by kind (keep, add a line, link, drop, merge or retire,
     leave);
   - members touched;
   - held members touched;
   - settled by a ruling.
3. **Line additions**: member, line to add, proposed by, held?
4. **Drops**: member, line to drop, proposed by, the lines it keeps,
   whether the dropped line's own summary agrees, held?
5. **Links**: source, relation, target, proposed by, held source?
6. **Conflicts**, as defined above, each with both sides quoted briefly.
7. **Members no line holds**, and **new lines proposed**.
8. **Stale notes**: each summary whose "Gaps for the record" or "For the
   owner" still describes a proposal its rechecked black-sheep section
   withdrew, with the passage.
9. **Promotion candidates**: per line, from the views' "Load-bearing
   members", against what each summary says.
10. **Candidate claims**: each summary's flagged readings of its own,
    one line each.

Keep it tabular and scannable.

## Your report

Under 40 lines:
- the counts;
- the conflicts;
- the stale notes;
- then `FILES`.

## Known failure modes

- **Treating shared membership as a conflict** (v0): it inflated the
  conflicts into dozens of artefacts.

## Changes

- v2 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v1 (2026-12-02): persisted from the unpersisted first compile, with
  the conflict definition corrected for many-valued lines, rulings as a
  parameter, and stale notes added.
