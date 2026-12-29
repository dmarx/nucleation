---
number: 5
status: Active
title: Promote a workshop summary to an EXEC entry
short_label: "Promote summary to EXEC"
slug: exec-promote
summary: promoting a workshop summary to an EXEC entry, refreshed against the current
  view
revision: 4
date: '2026-12-24'
preface:
- SEC-002
purpose: 'Promote a line''s executive summary, written from its line view in a workshop,
  to an EXEC entry on the record: its six sections refreshed against the current
  view, its black-sheep section turned into a statement of what was applied and
  what waits, its workshop notes left behind.'
used:
- date: '2026-12-02'
  pr: the pull request promoting the twenty line summaries
  outcome: 'v1, twenty lines, seven workers (gamed-evaluators first rewritten with
    summary-from-view v2 for its grown line). Every entry passed the title, heading,
    code and directive checks. The refresh found the promotion candidates badly
    undercounted everywhere (e.g. distributed-agency 13 → 41). Flaws, fixed in v2:
    the refresh was limited to "Its standing", so stale counts and pointers into
    the dropped workshop notes stayed elsewhere (several workers bent the rule to
    fix them); APPLIED was taken on trust where the pull request was not merged.'
---

# BRIEF-005: Promote a workshop summary to an EXEC entry

## Parameters

- `{TREE}`: the working tree. Read the record there. Write only the EXEC
  files you create.
- `{SUMMARY}`: the workshop summary, e.g.
  `scratch/exec-drafts/propose-executive-summaries/from-view/<line>.md`.
- `{LINE}`: the line.
- `{PROPOSALS}`: the line's proposals in parseable form
  (`proposals/<line>.txt`), after the [ADR-085](../decisions.d/ADR-085.md) check withdrew what it
  forbids.
- `{APPLIED}`: where the line additions and links were applied (pull
  requests), and which kinds were left for the owner.

## Rules

- Do not commit, stage, push, pull or check out. Do not run `luria repair`,
  `link`, `index` or `lint`. The one luria command you run is `luria new
  exec`. You need no network.
- Read [ADR-156](../decisions.d/ADR-156.md), [ADR-162](../decisions.d/ADR-162.md) and `docs/record.md`'s EXEC section. Read
  `record/summaries.d/EXEC-004.md` as the model of an EXEC entry's shape.
- Do not open any SYNTHESIS. The summary was written without one, and
  promotion does not change that.

## What to do

1. **Create the entry.** Run `luria new exec --title "<the line's label>"`,
   with the line's label, the title of its LINE document (`record/lines.d/`,
   the one whose `slug` is `{LINE}`). It
   prints a path with a temporary code. Fill in the frontmatter:
   - status Proposed;
   - title, the label;
   - date, today;
   - tags, as the summary has them;
   - line `[{LINE}]`;
   - bears_on, as the summary has them.

   Check that each question still exists and is Open. Omit `summarizes`.
2. **The body.** It is `# <CODE>: <title>` (the entry's own temporary
   code, and the title word for word), then the summary's six sections:
   The question, Where it has got to, Its standing, What is open, What
   would move it next, Where to read more. Then a section,
   "Membership". Do not carry the workshop notes over.
3. **Refresh against the current view.** Read the line's page,
   `docs/lines/{LINE}.md` as the default branch last rendered it. Its
   reliance counts go through the chain, as luria's pending report does,
   and its relations are read from either side, so they changed
   after the summary was written. Correct in "Its standing":
   - the promotion candidates: Proposed entries five or more rest on;
   - every count of entries resting on a member;
   - any standing that has since changed.

   Read each code you keep. Then, in the other five sections, correct
   only what the refresh makes false: a count, "the most relied-on", a
   standing, or a pointer to the workshop notes, which are not carried
   over. Remove the pointer or reword the sentence. Change nothing else.
4. **"Membership"**, in place of the black-sheep section, in three short
   parts, in the record's voice:
   - what was applied: line additions and links, citing `{APPLIED}`. If
     a pull request in `{APPLIED}` is not merged, read its branch
     read-only and report only what it carries;
   - what waits on the owner:
     - the drops still proposed, from `{PROPOSALS}`, grouped as the
       summary grouped them, with one line on why each group is not about
       the line's subject;
     - the support judgements left for the owner;
   - members proposed for a line that does not yet exist.

   Keep it short. The detail stays in the workshop.
5. **Excuse what is not in force.** Below the frontmatter, add an
   `<!-- pattern-ok-file: retired-citations CODE CODE — reason -->` directive. It lists
   each code cited in prose whose entry is not in force (Proposed,
   Deferred, Superseded or Rejected claims, terms and others; questions
   that are not Open). Bare codes only. Write no link target. Put no code
   in the title or the H1.
6. **Check the title.** The H1 repeats it exactly.

## Your report

Under 30 lines per entry:
- its path and temporary code;
- what the refresh changed in "Its standing";
- the counts in "Membership";
- anything that blocked you;
- then `FILES`.

## Known failure modes

- **Stale text outside "Its standing"** (v1): counts such as "eighteen
  rest on [CLAIM-571](../claims.d/CLAIM-571.md)", which is now 75, and "see 'For the owner'"
  pointing into notes that were not carried over.
- **APPLIED taken on trust** (v1): where the pull request was unmerged,
  some workers checked its branch and some did not.
- **Committed mid-run** (v1, the lead's error): the lead staged the
  whole directory while workers were writing, and committed scaffolds.
  The lead commits only the files a worker reports.

## Changes

- v4 (2026-12-21): a line's label and blurb are its LINE document's
  title and summary, in `record/lines.d/`, not a term in luria.yaml
  ([ADR-201](../decisions.d/ADR-201.md)).
- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-02): the refresh may correct what it makes false outside
  "Its standing"; an unmerged APPLIED is read from its branch. After its
  first run.
- v1 (2026-12-02): first version.
