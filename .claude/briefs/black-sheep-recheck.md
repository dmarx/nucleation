---
name: black-sheep-recheck
version: 2
status: current
purpose: >-
  Re-check an existing summary's black-sheep section under the corrected
  test (ADR-tmprvith v3), rewriting the section in place without touching
  the summary's other sections.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/913
  outcome: >-
    v1, all twenty lines, nine workers. Most first-pass moves were
    reversed into keeps or added lines; no member was left without a line.
    Flaws found, fixed in v2: workers could not update "Gaps for the
    record", which kept describing the old moves; two summaries had no
    "Members gone through" or "For the owner" part; a worker proposed a
    line-wide sweep the owner had already ruled and applied; one worker
    applied a test of its own narrower than the blurb.
---

# Brief: re-check a summary's black-sheep section

## Parameters

- `{TREE}`: the working tree. Read the record there; write only `{SUMMARY}`.
- `{SUMMARY}`: the summary file whose "Black sheep" section is rechecked.
- `{VIEW}`: the line's view.
- `{LINE}`: the line.
- `{DECISION}`: the path of ADR-tmprvith, if it is not yet in `{TREE}`.
- `{RULINGS}` (optional): owner rulings already applied that bear on
  membership, such as a line-wide sweep, so the worker does not propose
  them again.

## Why

The first black-sheep sections went wrong in two ways:
- writers judged membership by whether a member fitted their own
  summary's narrative;
- they treated `line` as single-valued.

ADR-tmprvith v3 corrects the test. A member is a black sheep only if it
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
   Read ADR-tmprvith's black-sheep test (at `{DECISION}`, or in
   `record/decisions.d/`), the
   line's blurb in `luria.yaml` under `lines:` → `{LINE}`, and the line's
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
   amends ADR-155. A thread entry belongs on it as an additional line.
   Propose adding the line; never moving the entry off its own.
5. Under "Recheck", give the counts:
   - proposals before, and after;
   - how many became keep, add a line, link, drop, merge or retire, and
     leave.

   Say which drops remain, each with its reason.

## Your reply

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
- **A private test** (v1): one worker kept a first-pass test narrower than
  the blurb; another worker withdrew it. The decision's test is the only
  test.

## Changes

- v2 (2026-12-02): gap notes are in scope; missing note parts handled;
  `{RULINGS}` parameter; no private tests. After its first run.
- v1 (2026-12-02): first version.
