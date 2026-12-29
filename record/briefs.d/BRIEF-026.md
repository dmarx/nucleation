---
number: 26
status: Active
title: Do the filing a lead names
short_label: "File what a lead names"
slug: lead-to-filing
summary: doing the filing work a lead names, a claim, distinction, question or study
  to file or an entry to revise or integrate, so that the lead is deleted rather
  than kept
revision: 1
date: '2026-12-24'
preface:
- SEC-002
purpose: Do the filing a lead names, when the work is filing work an agent may do
  (a claim, distinction, question or proposed study to file, an entry to revise,
  entries to integrate into a synthesis), and say what was filed so the lead can
  be deleted rather than kept.
used:
- date: '2026-12-22'
  pr: https://github.com/dmarx/nucleation/pull/1150
  outcome: 'v1, three writers over the twelve filing leads of the owner-waits study:
    six new entries (two claims, two distinctions, a question, a proposed-study
    case), five revisions (four syntheses and a NOTE), one not needed (CLAIM-1651
    already says it). The twelve leads deleted. Two writers first wrote hand-made
    link targets copied from the prose around them, and caught them on review.'
---

# BRIEF-026: Do the filing a lead names

## Parameters

- `{TREE}`: the shared working tree. Edit only the files your assignment names, and the new entries you create.
- `{LEADS}`: your leads, by code. Each lead's summary and its "Where it came from" name the note and the host it came from.
- `{OUT}`: the file you write your report to.
- `luria`: `/tmp/claude-0/s/891547216263/scratchpad/v23/bin/luria`, run from `{TREE}`.

## For each lead

1. Read the lead whole. Then read the note it names, whole, and its host, all of it, and every entry the note or the lead names as what the filing rests on or is distinguished from.
2. Decide whether the filing is still needed. It may have been done since, or the note's point may already be stated somewhere. If it is not needed, say where it is said, and file nothing.
3. Do the work, in the assistant's voice, citing the note and the source it reports (exchange, turn, section):
   - **A new entry** (`luria new claim|distinction|question|case ...`):
     - `Proposed`, with doubt, if any, in `status_note`;
     - its `line` and `tags` from the host;
     - the relations the note names (`complements`, `distinguished_by`, `bears_on`, `operationalizes`, ...), written on the new entry. Check `docs/record.md` for each.
     - A CLAIM needs a `defeated_if`, and a QUESTION a `line:`.
     - Keep it to what the note and its source support. Write no more than a careful filer would from that note.
   - **A revision of an existing entry** (a NOTE, a SYNTHESIS):
     - change only what the lead names;
     - bump `version` and add a `history` item, dated 2026-12-22, saying what changed and that it comes from the note of `<date>` (and the lead's code);
     - a SYNTHESIS integrates entries by listing them in `integrates` and stating them in its prose, as the synthesis-review skill does ([ADR-078](../decisions.d/ADR-078.md)).
4. **Do not edit the note** that raised the lead, and do not delete or rewrite any dated note.

## Never

- Never change a status, except as a new entry's own `Proposed`.
- Never write a hand-made link target. Write bare codes.
- Never put a code in a title or H1.
- Never touch a lead file. The lead deletes them.

## Your report, in `{OUT}`

1. One line per lead: `LEAD-tmpowNNN | filed CODE (path) | revised CODE | not needed: where`.
2. `FILES`: every file you created or edited, path by path.
3. Anything you could not decide, with why.
4. A retro, in a few bullets.

## Changes

- v1: first version, 2026-12-22. At the owner's turn that a lead for work that costs a paragraph is "calling a meeting to schedule a meeting": the work is done, and the lead deleted.
