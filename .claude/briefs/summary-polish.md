---
name: summary-polish
version: 1
status: retired
purpose: >-
  Polish an assistant's executive-summary draft against its line's synthesis.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/913
  outcome: >-
    Twenty-one drafts polished; found most syntheses lagging their lines, which led to ADR-162.
---

> Retired 2026-12-02: replaced by `summary-from-view.md` when ADR-162 made the line view the map of a line. Kept as it was used.

# Brief: polish executive-summary drafts, one per line

The Nucleation record (a Luria research record) has an EXEC scheme:
executive summaries, one per line of inquiry, each the reading for an
outside reader of one SYNTHESIS (the line's account). ChatGPT ("A") drafted
summaries for twenty lines in the exchange "Propose Executive Summaries"
(2026-11-30). Readers audited the drafts. The owner asked to "move the
verbatim copies into their own PR and workshop them there". Your job is
to write the polished draft for each line assigned to you.

## Where things are

- **Your working tree**:
  /tmp/claude-0/-home-user-nucleation/9b305f3d-1c89-5bdc-9062-b46735c5dc95/scratchpad/wt-exec
  (branch claude/exec-drafts-workshop, cut from `staging`). Read the record
  there. **Write only** `scratch/exec-drafts/propose-executive-summaries/polished/<line>.md`,
  one file per assigned line. Do not commit, stage, push, pull or check out;
  the lead commits. Do not run `luria repair`, `link`, `index` or `lint`.
- **A's drafts, verbatim, with their audit tables**, in that tree under
  `scratch/exec-drafts/propose-executive-summaries/`: `A01-A06.md`
  (A3's twenty first drafts, and A6's revisions of four lines),
  `A07-A10.md` (A8 and A10), `A12-A16.md` (A12 and A14). Use the latest
  draft for your line as the base, and read its audit row first.
- **The model**: the four EXECs already on the record,
  `record/summaries.d/EXEC-001.md` to `EXEC-004.md`. Read at least two in
  full before you write. Match their frontmatter, their sections (The
  question; Where it has got to; Its standing; What is open; What would
  move it next; Where to read more), their voice and their length (about
  1,200 to 2,000 words; shorter is fine for a small line).
- **The rules**: `record/decisions.d/ADR-156.md` (the EXEC scheme: the
  record's voice, plain prose for a reader who has not read the line, a
  gap found is filled on the record as an entry, never in the summary's
  prose alone), `docs/style-guide.md`, and DP-5 in
  `docs/design-principles.md` (outputs presume a human reader). Read
  `docs/record.md`'s EXEC section for the fields.
- **The line's account**: the SYNTHESIS in `record/syntheses.d/` whose
  `line:` is yours (the audit names it). Two lines got their first
  accounts in another pull request (https://github.com/dmarx/nucleation/pull/912),
  not yet on staging. Read them in the tree /home/user/nucleation
  (read only): self-correction is
  `record/syntheses.d/SYNTHESIS-134.md`; organization-of-perspective
  is `record/syntheses.d/SYNTHESIS-135.md`. In the frontmatter
  `summarizes:` field, give their temporary codes and add a YAML comment
  saying they are in #912.

## What polishing means

1. **Fix what the audit found.** That means every standing error, every
   misused code, and every "no entry yet" where an entry exists.
2. **Check every code you cite yourself.** Open it, read its status and
   statement, and report its standing correctly. Active is held.
   Proposed is offered, not held. Open means asked. Rejected is ruled
   out. A demonstrated claim that is Proposed is "derived but not yet
   adopted", never "established". Report the warrant correctly too. Say
   whose an idea is where it matters: the owner's ideas as the owner's,
   assistants' as offered.
3. **Cover the load-bearing in-force components** the draft drops.
   Mention them where they matter to the argument, not as a list.
4. **Code every open item.** Each item under "What is open" cites the
   QUESTION, CLAIM or LEAD that holds it. If no entry holds it, take it
   out of the prose and list it under "Gaps for the record" (below). Do
   the same for each item under "What would move it next" that has no
   LEAD.
5. **Keep the summary a reading of its account.** It may not assert a
   link between entries that no entry states. Where A's draft did, cut
   the link or list it as a gap.
6. **Write for the outside reader.** Use plain prose. Define the
   record's terms at first use, citing the TERM. Do not presume the
   reader knows the machinery: say "the owner proposed", not "U12
   files". Codes stay in, for traceability.
7. **Format.** Use bare codes only, never link targets, and put no
   codes in titles or H1. Each code cited in prose that is not in force
   goes in an `<!-- pattern-ok-file: retired-citations ... — reason -->` directive below
   the frontmatter, as in the EXEC models.

## File shape

```
---
status: Proposed
title: '<Line label>'
date: '2026-12-02'
tags: [...]          # closed topics vocabulary, primary first, as the account's
line: [<line>]
summarizes: [SYNTHESIS-NNN]
bears_on: [QUESTION-..., ...]
---
<!-- pattern-ok-file: retired-citations ... -->

# <Line label>

## The question
...
## Where to read more
...

---

## Workshop notes

### Changes from A's draft
- (each substantive change, and why: the audit item it fixes)

### Gaps for the record
- (each gap writing the summary found: what is missing, which entry
  would fill it (CLAIM / QUESTION / LEAD / synthesis revision), in whose
  voice. These are proposals; nothing is filed from this workshop yet.)

### For the owner
- (choices only the owner can make: e.g. the line's account lags its
  members, so the summary waits on a synthesis review)
```

## Your reply

Keep it under 60 lines:
- for each line: its file, its word count, the three most important
  fixes, and its gaps;
- anything blocking;
- then `FILES` and the list of files.
