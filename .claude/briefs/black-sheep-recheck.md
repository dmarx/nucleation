---
name: black-sheep-recheck
version: 1
status: current
purpose: >-
  Re-check an existing summary's black-sheep section under the corrected
  test (ADR-tmprvith v3), rewriting the section in place without touching
  the summary's other sections.
used: []
---

# Brief: re-check a summary's black-sheep section

## Parameters

- `{TREE}`: the working tree. Read the record there; write only `{SUMMARY}`.
- `{SUMMARY}`: the summary file whose "Black sheep" section is rechecked.
- `{VIEW}`: the line's view.
- `{LINE}`: the line.
- `{DECISION}`: the path of ADR-tmprvith, if it is not yet in `{TREE}`.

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
  - the "Members gone through" and "For the owner" parts of its workshop
    notes, where the recheck changes them;
  - a new workshop-notes subsection, "Recheck".

  Leave the six sections of the summary as they are.

## What to do

1. Read ADR-tmprvith's black-sheep test (at `{DECISION}`, or in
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

None yet.

## Changes

- v1 (2026-12-02): first version.
