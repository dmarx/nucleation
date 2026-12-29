---
number: 7
status: Active
title: File the readings the record expects from unread works
short_label: "File expected readings"
slug: expected-readings
summary: filing, from prior knowledge and unread, the accounts the record expects
  from registered works, marked as expected
revision: 5
date: '2026-12-24'
preface:
- SEC-002
purpose: File, from the assistant's prior knowledge and without reading, the accounts
  (THEORY) the record expects to draw from registered but unread works, and the
  few claims, cases or questions those accounts would prompt, marked throughout
  as expected and unverified.
used:
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/930
  outcome: 'First use; three workers over 56 works registered Deferred from the
    exchange "Philosophical Discourse on Care Transfer": 44 expected readings of
    39 works, 17 works skipped as unknown or too recent, three claims and two cases.
    Workers scripted the files from a spec and checked tags and headings themselves.'
- date: '2026-12-02'
  pr: the pull request filing expected readings for the alignment manuscript's works
  outcome: 'v2, three workers over 49 works: the 31 registered for the alignment
    manuscript and 18 held works its outline cites unread. 41 readings of 38 works,
    11 skipped (too recent, known by title, or already read through another work),
    one claim and one question. Workers proposed the `grounds` the lead then added
    on 11 entries. Two workers'' helper scripts collided in the shared scratchpad
    (fixed in v3).'
---

# BRIEF-007: File the readings the record expects from unread works

## Parameters

- `{TREE}`, `{BRANCH}`: the filing branch's working tree, shared with other
  workers, and its branch.
- `{DIRECTION}`: the owner's words asking for expected readings, quoted, with
  date.
- `{WORKS}`: the LIT codes assigned to you, with author, date and title.
- `{ENTRIES}`: the new entries of the filing the works came from (code and
  title), to relate the accounts to.
- `{SOURCE}`: the filing's source (an exchange transcript), to see what it
  said each work holds.

## The brief

The owner has asked ({DIRECTION}) that the record file the accounts it
expects to draw from works it registered Deferred and has not read, from
your prior knowledge of them. The precedent is the owner's direction of
2026-11-26, and the model is `record/theory.d/THEORY-2312.md`: read it
first, and `docs/record.md` for the THEORY, CLAIM, CASE and QUESTION
fields.

Other workers write in the same tree at the same time.

### Hard rules

- **Keep your helper scripts in a folder of your own** under the
  scratchpad, named for your works, never at its top level: other workers
  write there too.

- **Do not commit, push, stage, stash, checkout, reset or pull.** The lead
  commits. Never run `git add -A`.
- **Do not run `luria repair`, `link --fix`, `index` or `lint`** ([ADR-054](../decisions.d/ADR-054.md)).
- **No network.** This is from knowledge, not lookup. Do not fetch the work.
- **Create files only with `luria new <kind> --title "..."`**, then edit
  the file it prints. Edit no existing file: not the LIT (it stays
  Deferred, with no NOTE), not any claim. A relation to an existing entry is
  written on your new entry (`corroborates`, `bears_on`, `rivals`,
  `grounds` on your own claims).
- **Only what you know well.** File an account only where you are
  confident the work states it: its central, well-known thesis, the one a
  competent reader in the field would name. Skip a work you know only by
  title or reputation, and say so. One account per work is the norm; two
  for a book with two distinct, well-known theses. Better to skip than to
  guess.
- **Never quote, and give no page numbers.** Nothing is read, so nothing is
  quoted. State the account in your own words.
- **End your report with the full list of files you created**, under a
  heading `FILES`.

### Each THEORY

Model it on [THEORY-2312](../theory.d/THEORY-2312.md):

- `status: Proposed`; no `warrant` (so no `defeated_if`); `promote_when`: "A
  reading of the work confirms that <author> states <the account in
  brief>. Whether the account is right is not asserted."
- `title`: the account as a finding, no codes. `statement`: one sentence,
  "<Author> argues/proposes/finds that ...".
- `source`: the LIT. `tags` from the closed `topics` vocabulary, primary
  first. `date`: today.
- Relations, only where the account plainly bears:
  - `corroborates` a CLAIM whose content it independently supports;
  - `bears_on` / `answers` a QUESTION;
  - `rivals` a held THEORY it cannot stand beside.
  Check each code you cite exists and read its statement first.
- `summary`: "<Author(s)>, <short title> (<year>). The account the record
  expects to draw from the work, attributed at the owner's direction of
  {DIRECTION's date} ({DIRECTION}). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile; a claim
  resting on it is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's
  (Claude, in this session)." The reason it is Proposed (unread, filed
  from prior knowledge) goes in `status_note:`, not the summary
  ([ADR-188](../decisions.d/ADR-188.md)).
- Body: `# CODE: title`, a bibliographic line, `## The account, as
  expected` (a short paragraph, ending "This is the account the record
  expects to find. It is not quoted from the work, which is unread."),
  `## Bearing on the record` (which entries, and how), `## What it does not
  show` (that the work states it, until read; any known limit or
  well-known criticism of the account, named as such).
- An `<!-- pattern-ok-file: retired-citations ... -->` directive below the frontmatter
  naming the Deferred LIT and every code cited in prose that is not in
  force (Proposed claims, terms, cases; temporary codes need none).

### Claims, cases and questions

File one only where the expected account would plainly prompt an entry the
record lacks and the filing's `{ENTRIES}` do not hold: a distinction the
work is known for that sharpens a new claim, a well-documented case the
work reports (CASE, `standing: documented`, `kind: reported-study` or
`specimen`, `reported_in` the THEORY; mark it as known from the literature,
unread), or a question it opens. The voice is the assistant's ("The
wording is the assistant's (Claude, in this session), from its prior
knowledge of <work>."). **Build on the
readings**: where a new claim of the filing (`{ENTRIES}`) rests on what
the expected account holds, say so, and the lead adds the THEORY to that
claim's `grounds`; an expected reading is a dependency like any Proposed
one, and its standing carries to what rests on it. A claim you file that
needs the account names the THEORY in `grounds`. Keep these few: the
point is the readings.

## Your report

Under 120 lines: a table of every assigned work (THEORY filed with code and
title / skipped and why), each other entry filed, anything you were unsure
of, then `FILES`.

## Known failure modes

- **Scratch collisions** (v2): two workers wrote helper scripts of the
  same name at the scratchpad's top level, and one overwrote the other's.

- **Treating an expected reading as inert** (v1, from [THEORY-2312](../theory.d/THEORY-2312.md)'s
  wording, "it grounds nothing until then"). The owner corrected it on
  2026-12-02: the point of mining works for ideas is to build on them, and
  a dependence on an expected reading strengthens the argument and shows
  which works to read first. Proposed status is the disclaimer.

## Changes

- v5 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v4: the voice line drops "adopting it is the owner's call", and the reason for Proposed goes in `status_note:` ([ADR-188](../decisions.d/ADR-188.md)).
- v3 (2026-12-02): each worker keeps its scripts in its own folder. After
  the run for the alignment manuscript's works.

- v2 (2026-12-02): expected readings may be built on; the summary and
  limits wording changed, and filers say which new claims rest on each
  reading. At the owner's correction of v1's first run.

- v1 (2026-12-02): written for the expected readings of the works from the
  exchange "Philosophical Discourse on Care Transfer", after [THEORY-2312](../theory.d/THEORY-2312.md)'s
  precedent.
