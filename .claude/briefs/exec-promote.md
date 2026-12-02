---
name: exec-promote
version: 1
status: current
purpose: >-
  Promote a line's executive summary, written from its line view in a
  workshop, to an EXEC entry on the record: its six sections refreshed
  against the current view, its black-sheep section turned into a
  statement of what was applied and what waits, its workshop notes left
  behind.
used: []
---

# Brief: promote a workshop summary to an EXEC entry

## Parameters

- `{TREE}`: the working tree. Read the record there. Write only the EXEC
  files you create.
- `{SUMMARY}`: the workshop summary, e.g.
  `scratch/exec-drafts/propose-executive-summaries/from-view/<line>.md`.
- `{LINE}`: the line.
- `{PROPOSALS}`: the line's proposals in parseable form
  (`proposals/<line>.txt`), after the ADR-085 check withdrew what it
  forbids.
- `{APPLIED}`: where the line additions and links were applied (pull
  requests), and which kinds were left for the owner.

## Rules

- Do not commit, stage, push, pull or check out. Do not run `luria repair`,
  `link`, `index` or `lint`. The one luria command you run is `luria new
  exec`. You need no network.
- Read ADR-156, ADR-tmprvith and `docs/record.md`'s EXEC section. Read
  `record/summaries.d/EXEC-004.md` as the model of an EXEC entry's shape.
- Do not open any SYNTHESIS. The summary was written without one, and
  promotion does not change that.

## What to do

1. **Create the entry.** Run `luria new exec --title "<the line's label>"`,
   with the label from `luria.yaml` under `lines:` → `{LINE}` → `label`. It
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
3. **Refresh against the current view.** Run
   `python3 -I scratch/formal/line_view.py {LINE}`. Its reliance counts go
   through the chain, as luria's pending report does, and they changed
   after the summary was written. Correct in "Its standing":
   - the promotion candidates: Proposed entries five or more rest on;
   - every count of entries resting on a member;
   - any standing that has since changed.

   Read each code you keep. Change nothing else in the six sections.
4. **"Membership"**, in place of the black-sheep section, in three short
   parts, in the record's voice:
   - what was applied: line additions and links, citing `{APPLIED}`;
   - what waits on the owner:
     - the drops still proposed, from `{PROPOSALS}`, grouped as the
       summary grouped them, with one line on why each group is not about
       the line's subject;
     - the support judgements left for the owner;
   - members proposed for a line that does not yet exist.

   Keep it short. The detail stays in the workshop.
5. **Excuse what is not in force.** Below the frontmatter, add an
   `<!-- inactive-ok-file: CODE CODE — reason -->` directive. It lists
   each code cited in prose whose entry is not in force (Proposed,
   Deferred, Superseded or Rejected claims, terms and others; questions
   that are not Open). Bare codes only. Write no link target. Put no code
   in the title or the H1.
6. **Check the title.** The H1 repeats it exactly.

## Your reply

Under 30 lines per entry:
- its path and temporary code;
- what the refresh changed in "Its standing";
- the counts in "Membership";
- anything that blocked you;
- then `FILES`.

## Known failure modes

None yet.

## Changes

- v1 (2026-12-02): first version.
