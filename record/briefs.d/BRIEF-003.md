---
number: 3
status: Active
title: File the entries of one segment you read
short_label: "File a segment's entries"
slug: exchange-filing
summary: filing one segment's entries, by the worker who read it
revision: 5
date: '2026-12-24'
preface:
- SEC-002
purpose: Have the worker who ledgered a segment file its assigned entries and dated
  notes in a shared tree, listing its files for the lead to commit.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/912
  outcome: Eight filers, 37 entries and about 45 notes; quotes checked against the
    source; one shared-file near miss.
- date: '2026-12-05'
  pr: pending
  outcome: Four filers for "Universal Memory Schema Argument"; v3 fixed the hard-coded
    note date first.
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1113
  outcome: 'Six filers for "Wars of the Roses", beside five registrars in the same
    tree: 68 entries and notes on 36 held ones; three models rerun and reproduced.
    Filers citing works being registered needed a pass to add the LIT codes afterward.'
---

# BRIEF-003: File the entries of one segment you read

## Parameters

- `{TREE}`, `{BRANCH}`: the filing branch's working tree, shared with other
  filers.
- `{EXCHANGE}`, `{DATE}`: the exchange's title and date, as used in
  summaries and note headings.
- `{SOURCE}`: the exchange's text, verbatim, to quote from.
- `{FINDINGS}`: what the assignment was drawn from: your own idea ledger
  for the segment, or the audits (their "What it adds" sections) and the
  plan (an outline's to-file list) that name each item. If you did not
  ledger the segment yourself, read the passages each item cites in
  `{SOURCE}` before filing it.
- The assignment itself (entries to file, notes to add, the only existing
  files the filer may edit) is in the invoking message.


File the entries assigned to
you in the message that pointed you here, in the working tree
{TREE} (branch {BRANCH}, cut from staging).
Other workers write in the same tree at the same time.

## Hard rules

- **Do not commit, push, stage, stash, checkout, reset or pull.** The lead
  commits. Never run `git add -A`.
- **Do not run `luria repair`, `link --fix`, `index` or `lint`** ([ADR-054](../decisions.d/ADR-054.md)).
  You may check your own files' titles with
  `python3 -c "from luria.lint import check_title; ..."` and
  `luria.adr_index.read_document`, or just be careful.
- **Edit only the files your assignment names, plus the files `luria new`
  creates for you.** If a note you want to add belongs on an entry not in
  your assignment, put it in your report instead.
- **End your report with the full list of files you created or edited**,
  repo-relative paths, one per line, under a heading `FILES`.
- No email address anywhere. No network needed.

## How to file

- Read `docs/record.md` for the fields of each scheme before filling one.
  Create entries with `luria new claim --title "..."` (or question, term,
  lead, distinction, case, arg, synthesis); it prints the path, with a
  temporary code (e.g. CLAIM-tmpab12c). Then edit the file.
- Model your entries on record/claims.d/[CLAIM-1003](../claims.d/CLAIM-1003.md).md (an exchange-filed
  thesis claim): `statement`, `role`, `warrant`, `defeated_if`, `tags`
  (closed `topics` vocabulary, primary first), `line`, relations,
  `summary`, then `# CODE: title` (title repeated word for word, the
  entry's own temporary code) and a body.
- **Titles and H1 carry no codes.** Bare codes in prose and fields; never
  write a link target.
- **Voice.**
  - Owner's ideas: quote the owner verbatim; summary says it is the
    owner's, with turn ("the owner, U16 of the exchange "{EXCHANGE}"
    (ChatGPT, {DATE})").
  - A's ideas: summary ends "The wording is A's (ChatGPT, at A<n> of the
    exchange "{EXCHANGE}")." Active if you hold it, Proposed if unsure
    ([ADR-179](../decisions.d/ADR-179.md)).
  - A gap you fill yourself (an unstated premise, a correction): the
    assistant's voice; summary ends "The wording is the assistant's
    (Claude, in this session)."
  - Prose does not restate status ([ADR-188](../decisions.d/ADR-188.md)): no "adopting it is the
    owner's call", no "Proposed because". A Proposed entry's doubt, or the
    premise holding it back, goes in `status_note:`; an entry with no
    doubt beyond awaiting the owner carries no `status_note`.
- **Relations**: `rests_on` / `complements` / `corroborates` point to CLAIMs
  only; `grounds` to THEORY/CASE/LIT; `bears_on`/`answers` to QUESTIONs; a
  QUESTION needs `line:`; a LEAD `advances` the question or claim it would
  move, with a `stage` (usually `idea`). Check docs/record.md for each
  scheme's real field names (LEAD, DISTINCTION, TERM, ARG differ).
- **Support judgements**: where your filing says one entry does, or does
  not, support another (narrows, qualifies, finds a citation carries less
  than claimed), file an ARG with `form`, `grounds`, `concludes`, and its
  title naming the route ("X, by analogy, shows that Y") ([ADR-061](../decisions.d/ADR-061.md), [ADR-136](../decisions.d/ADR-136.md)).
  A claim's own `rests_on` needs none.
- **Dated notes** on existing entries: append a section
  `## Note of {DATE}: the exchange "{EXCHANGE}", A<n> §x`
  saying what the exchange supports, qualifies or leaves open, in whose
  voice, with the turn. Do not change statuses, statements, relations or
  versions of existing entries: say in the note what change you would
  propose, and that it waits on the owner. A note that names a new entry
  as evidence: write that relation on the NEW entry (e.g. `bears_on`).
- **Excuses** (`pattern-ok`): at the top of each file you create or edit (just below
  the frontmatter), list in an
  `<!-- pattern-ok-file: retired-citations CODE CODE — reason -->` directive each code
  cited in prose whose entry is not in force (Proposed, Deferred,
  Rejected, Superseded claims; Proposed terms, syntheses; temporary codes
  of new entries are fine to omit). If the file already has such a
  directive, add a new one rather than editing it. Relation fields need no
  excuse.
- **Fidelity**: every code you cite, open it. Quote A and the owner from
  exchange.txt, never from memory or from your ledger's paraphrase.
- Keep entries tight. A claim is one thesis. Don't file more than assigned;
  if you think something assigned is already held, say so and skip it.
- Fill a real gap you meet in an assigned item in the assistant's voice
  ([ADR-137](../decisions.d/ADR-137.md)), and report it.

## Models to run

An item marked "run" is a construction or model that the filing needs
executed. Write the script, run it with `python3 -I` from your own scratch
folder, and give the script and its numbers in the entry's body, as
[CLAIM-1235](../claims.d/CLAIM-1235.md) does. A run that fails to show what the item says is a finding:
file what it shows, and report it.

## Your report

Under 120 lines: each entry filed (temp code, title, one line), each note
added, anything skipped and why, findings the lead must know, then FILES.

## Known failure modes

- Two filers given notes on the same entry ([CLAIM-478](../claims.d/CLAIM-478.md)) both appended,
  and survived only because one was warned. Assign each existing entry
  to one filer.

- **Filing from someone else's findings** (v1 assumed the filer had
  ledgered the segment). v2 names `{FINDINGS}` and `{SOURCE}`, and has the
  filer read each cited passage first.

- **A hard-coded date** (v2 wrote "2026-12-02" into the dated-note
  heading, the date of the run it was written for). A filer following it
  literally would misdate every note of a later exchange. v3 uses `{DATE}`.

## Changes

- v5 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v4: the voice lines drop "adopting it is the owner's call", and a Proposed entry's reason goes in `status_note:` ([ADR-188](../decisions.d/ADR-188.md)). A's ideas are no longer filed Proposed by default: Active if held, Proposed if unsure, as [ADR-179](../decisions.d/ADR-179.md) says.
- v3 (2026-12-05): the dated-note heading takes `{DATE}` instead of a
  literal date. For "Universal Memory Schema Argument".

- v2 (2026-12-02): `{SOURCE}` and `{FINDINGS}`, so that a filer can work
  from audits and an outline's to-file list; a section on models to run.
  For the filing of the manuscript sketch.

- v1 (2026-12-02): written for "Propose Executive Summaries"; persisted
  unchanged but for parameters.
