---
number: 4
status: Active
title: Idea ledger for one segment of a long exchange
short_label: "Exchange idea ledger"
slug: exchange-ledger
summary: reading one segment of a long exchange into an idea ledger
revision: 5
date: '2026-12-24'
preface:
- SEC-008
purpose: Read one segment of a long exchange in full and return an idea ledger with
  a gaps column, a fidelity audit of the codes it leans on, and the owner's ideas
  quoted.
used:
- date: '2026-12-05'
  pr: the pull request filing the exchange "Universal Memory Schema Argument"
  outcome: Four segments of about 31,000 words; the WORKS section was asked for
    in the invoking message and is now step 6 (v2).
- date: '2026-12-02'
  pr: https://github.com/dmarx/nucleation/pull/912
  outcome: Eight segments of about 156,000 words; ledgers were accurate and caught
    misattributions, with one false "not held".
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1113
  outcome: Six segments of the exchange "Wars of the Roses" (24 owner turns, 30
    assistant turns); 231 idea rows. The ledgers caught about fifteen misuses of
    the record by A, a naming clash with a held sense of "co-individuation", and
    an owner gloss that was A's.
---

# BRIEF-004: Idea ledger for one segment of a long exchange

## Parameters

- `{TREE}`: the repository's working tree to search (read only).
- `{SOURCE}`: the verbatim decoded transcript (read-and-file step 1).
- `{ORIENTATION}`: a paragraph naming the exchange's parts by turn, so the
  reader knows where its segment sits. Keep it to facts about the
  transcript; it is the lead's text, not the source's.
- `{SEGMENT}`: the line range, and what the segment holds.
## The brief

You are helping file a ChatGPT exchange into the Nucleation record (a Luria
research record; its working tree is `{TREE}`).
You do NOT write to the record. You read, search and write a report to
`{FINDINGS}` (under about 300 lines), on your own branch, as your standing
instructions say. Create no other file in the repo.

## Source

Verbatim decoded transcript:
{SOURCE}

Turns are `===== U<n> (user) =====` (the OWNER's voice) and
`===== A<n> (assistant) =====` (ChatGPT's voice, called "A"). Blocks
`----- A<n> · reasoning ... -----` are A's hidden working, also A's voice.
The owner did not write or endorse A's text. Keep the voices apart.

The whole exchange, for orientation: {ORIENTATION}

## Your segment

{SEGMENT}: the line range of `{SOURCE}` that is yours. Read all of it, in full, yourself.

## What to do

1. Read `docs/record.md` sections for the schemes you name, so your
   recommendations use real fields.
2. Build an **idea ledger** for your segment. One row per idea with content
   of its own: a claim, construction, distinction, taxonomy, worked example,
   proposed test, normative recommendation, or proposed entry. For each:
   - turn and section (and line numbers in exchange.txt);
   - the idea in one or two sentences, in neutral words;
   - voice: owner (U), A, or A-reasoning;
   - **held?**: `search` the record server with both engines (QUERYING.md at
     the repository's root says how, with or without the tool), then
     search `record/` case-insensitively by the idea's key words
     AND by mechanism words and synonyms (grep -ril over record/claims.d,
     theory.d, questions.d, cases.d, terms.d, distinctions.d, leads.d,
     syntheses.d, summaries.d). Open the nearest entries and read their
     statements, not just titles. Give codes, statuses and whether they
     state the idea fully, partly, or not;
   - **fidelity**: A cites record codes constantly. For every code A leans
     on for a load-bearing point, open it and check it says what A says.
     Report misstatements, codes that do not exist, standing overstated
     (a Proposed entry told as established), and owner ideas told as A's
     or vice versa;
   - **gaps**: what the idea's own argument needs and does not supply
     (an unstated premise, a step asserted without derivation, a link
     between ideas no component states, a test proposed without a design);
   - **recommended filing**: held (map only) / new CLAIM (role thesis,
     warrant, A's or owner's voice) / TERM / DISTINCTION / QUESTION /
     LEAD / CASE / dated note on CODE / leave (and why).
3. List the **owner's ideas** in your segment separately and completely,
   quoted verbatim, with what each adds beyond what A said before it.
4. If your segment contains **drafts of executive summaries**, then for each
   line drafted: the line's name (its LINE document's `slug`, in record/lines.d),
   the line's account (a SYNTHESIS in record/syntheses.d with that line;
   name the line-level one), whether an EXEC already exists for it
   (record/summaries.d), the draft's line range, and an audit of the draft:
   attribution, coverage (in-force components it drops), fidelity (codes
   misused), standing (Proposed told as held), and integration (anything
   it asserts beyond its components; if so, quote it).
5. Note any synthesis (an overall account, a recap, "the positive account")
   in your segment, with its line range, and whether it adds anything
   beyond its components.

6. End with a **WORKS** section: every outside work your segment names
   (author, year, title as A gives it, any DOI, arXiv id or URL, line
   numbers), and for each whether `record/literature.d` holds it (grep
   by DOI, arXiv id, title words and first author; give the LIT code and
   status if held). Do not look anything up on the network; the
   registrars verify identifiers.

Keep it tight: tables or compact bullets. Never write from memory: every
"held" verdict names the code you opened. No email address to any service;
you should not need the network at all.

## Known failure modes

- A reader states something about the record it did not check (one
  reader said no `works` term existed for a manuscript; it did). Every
  "held" or "not held" names the code opened.

## Changes

- v4 (2026-12-21): a line's label and blurb are its LINE document's
  title and summary, in `record/lines.d/`, not a term in luria.yaml
  ([ADR-201](../decisions.d/ADR-201.md)).
- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-05): step 6, a WORKS section, so the lead can brief
  registrars from the ledgers without a second pass over the source.

- v1 (2026-12-02): written for the filing of "Propose Executive
  Summaries", eight segments; persisted unchanged but for parameters.
