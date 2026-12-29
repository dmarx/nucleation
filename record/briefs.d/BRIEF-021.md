---
number: 21
status: Active
title: Write an executive summary from its line's view
short_label: "Write executive summary"
slug: summary-from-view
summary: writing a line's executive summary from its line view
revision: 4
date: '2026-12-24'
preface:
- SEC-008
purpose: Write a line's executive summary from its generated line view and the entries,
  with a black-sheep section, under ADR-162.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/913
  outcome: 'v1, eighteen lines (two more came from the experiment it grew from).
    The arguments were reconstructed well. The black-sheep sections were wrong in
    kind: writers judged membership by their own narrative and took `line` as single-valued,
    so 971 members were proposed to move. Fixed in v2.'
---

# BRIEF-021: Write an executive summary from its line's view

## Parameters

- `{TREE}`: the working tree. Read the record there, and write only your
  output file.
- `{VIEW}`: the line's page, `docs/lines/<line>.md`, or a work's,
  `docs/works/<work>.md`, as mantle writes it on the default branch.
- `{OUT}`: the output file, one per line.
- `{PRIOR}` (optional): an earlier draft of this line's summary. Read only
  its "Workshop notes", and only after drafting.

## The decision you work under

Read `record/decisions.d/` for [ADR-162](../decisions.d/ADR-162.md) first (in the tree, or at
the path the invoking message gives). A generated line view is the map
of a line. An executive summary (EXEC) is written from the view and the
entries, with a "Black sheep" section. A line needs no synthesis.

## Rules

- Do not commit, stage, push, pull or check out. Do not run `luria
  repair`, `link`, `index` or `lint`. You need no network.
- Do not open any SYNTHESIS while writing.
- Models: read two of `record/summaries.d/EXEC-*.md` in full. Read
  [ADR-156](../decisions.d/ADR-156.md) for the sections and voice: The question; Where it has got to;
  Its standing; What is open; What would move it next; Where to read
  more. Also `docs/style-guide.md` and [DP-5](../../docs/design-principles.md#dp-5) in
  `docs/design-principles.md`. The line's label and blurb are its LINE
  document's title and summary (`record/lines.d/`, the one whose `slug` is
  the line).

## What to do

1. **Go through every member the view lists**, in "All members", not
   only the flagged ones. Read a statement or body where the view's line
   is not enough. A black-sheep section built from the flags alone is the
   counterfeit this step excludes.
2. **Find the line's question and its spine**: the open questions (roots
   first), the load-bearing members and the relations. Use the view's
   reliance counts. They count through the chain, as luria's pending
   report does, and [ADR-156](../decisions.d/ADR-156.md)'s promotion threshold (five) uses that count.
3. **Write the summary.**
   - Frontmatter: status Proposed; title, the line's label; date; tags
     from the closed topics vocabulary, primary first; line; bears_on.
     `summarizes` is omitted.
   - The six sections, about 1,200 to 2,000 words; for a very large line,
     up to about 2,500.
   - Bare codes. Check every code's standing and warrant: Active is held;
     Proposed is offered; demonstrated but Proposed is "derived but not
     yet adopted". Say whose an idea is where it matters.
   - **The summary need not mention every member.** Leaving a member out
     of the story says nothing about whether it belongs on the line.
   - Where the summary rests on your own reading of how parts of the line
     relate, one the relations do not carry, say so in the text, and list
     it under "For the owner" as a candidate claim.
4. **Black sheep**, a section after "Where to read more".
   - **A member is a black sheep only if it is not about the line's
     subject.** Judge that by the line's blurb and its questions, not by
     your summary's narrative.
   - **`line` holds several values.** A member also about another line's
     subject belongs on both. Proposing to move it is wrong; proposing to
     add the missing line may be right.
   - For each black sheep, or group of like ones: what it is, why it is
     not about the line's subject, and a proposal, in this order of
     preference:
     1. add the line it is missing, keeping this one if it is also about
        this line's subject;
     2. link it, naming the relation and the member;
     3. drop this line from it, only if it is not about this line's
        subject at all, and never if that would leave it with no line;
     4. merge or retire it;
     5. leave it, with a reason.
   - Also list members that belong but lack a relation, with the link to
     add.
   - These are proposals only. Change nothing on the record.
5. **Workshop notes**, after a horizontal rule:
   - "Members gone through": state N of N, and how many bodies you read.
   - "Gaps for the record": what would fill each gap, and in whose voice.
   - "For the owner".
   - "Carried over": from `{PRIOR}`, if given.

## Your report

Under 50 lines:
- the file and its word count;
- the question as you found it;
- the black sheep: counts and the main groups;
- the top gaps;
- anything blocking;
- then `FILES`.

## Known failure modes

- **Narrative as membership** (v1): members missing from the writer's
  story were proposed off the line. Two claims on duties were proposed
  off organizational-normativity.
- **Single-valued lines** (v1): "drop this line, keep that one" on
  members that belong on both. Thirteen pairs of lines each gave their
  shared members to the other.
- **Direct reliance** (v1's view): the view counted only direct
  dependants, so promotion candidates were missed. The view now counts
  through the chain.
- **Notes read too early**: one writer read `{PRIOR}`'s notes before
  drafting. It said so, which is the minimum.

## Changes

- v4 (2026-12-21): a line's label and blurb are its LINE document's
  title and summary, in `record/lines.d/`, not a term in luria.yaml
  ([ADR-201](../decisions.d/ADR-201.md)).
- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-02): the membership test is the line's subject, not the
  narrative; lines are many-valued; the proposals are ordered; reliance
  counts through the chain. After [ADR-162](../decisions.d/ADR-162.md) v3.
- v1 (2026-12-02): first version.
