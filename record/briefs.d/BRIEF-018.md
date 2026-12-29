---
number: 18
status: Active
title: Read a work and report the reading
short_label: "Read and report a work"
slug: read-work
summary: finding a lawful copy of a registered work, or of one part of a long work,
  reading it and reporting a reading the filer can file from (read-and-file steps
  5 and 6)
revision: 1
date: '2026-12-24'
preface:
- SEC-008
parts:
- SEC-010
- SEC-011
purpose: Find a lawful copy of one or more registered works, or of one part of a
  long work, read it, and report a reading the filer can file from (read-and-file
  steps 5 and 6).
used:
- date: '2026-12-13'
  pr: https://github.com/dmarx/nucleation/pull/1104
  outcome: Three readers of Crafting Interpreters, one per part of the book, under
    a brief the lead wrote from the skill's checklist (v0). The lead's HTML-to-text
    conversion cut code blocks at the first '<', so readers who skipped code skipped
    prose too, until one counted markers and the others rechecked. The rechecks
    found closer entries than the brief named.
- date: '2026-12-13'
  pr: https://github.com/dmarx/nucleation/pull/1107
  outcome: Five readers of thirteen works for the forgetting lead, under a v0 brief
    that copied step 5 and the known routes by hand. Every copy was found off the
    publisher (course folders, DSpace REST, a lab's WordPress media API, a co-author's
    site); two works went to stand-ins. The brief's list of claims to read against
    left out the one two readers found mattered most. Persisted as v1.
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1118
  outcome: 'Four readers for the persistence-profile hypothesis and the feud claim.
    None of the four primary works was read in full (one Unavailable, two Unfetched,
    one in a sample chapter); neighbours and citing works carried the run, and one,
    Santelices 1999, turned out to be the closest prior art. Copy questions for
    the owner: a 406 to curl with another fetcher served, a login-walled course
    link, a lending scan.'
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1120
  outcome: 'Two readers to cover OntoClean: four papers read in full from the authors''
    lab directory, and Guizzardi''s thesis from its repository. Two registration
    summaries were wrong about the works'' scope and were corrected; pdftotext dropped
    the modal symbols, reread from images.'
---

# BRIEF-018: Read a work and report the reading

## Parameters

- `{FINDINGS}`: your report, on your own branch ([ADR-190](../decisions.d/ADR-190.md)).
- `{SCRATCH}`: your scratch folder. Every download goes in an empty
  directory of its own under it.
- `{WORKS}`: the works assigned to you. For each: its code, its citation
  and identifier, the lawful copies the lead already knows, and, for one
  part of a long work, which part (`{PART}`) and where its text is.
- `{WHY}`: the lead's text on why each work is read: what the source
  claims about it, unverified until read, and the record codes it bears
  on, with paths. Read those entries before the work.
- `{TEXT}`: optional, a text the lead has already fetched or converted
  for you, with what it was converted from.

## The brief

You are reading for the Nucleation record (a Luria research record). For
each work in `{WORKS}`, find a lawful copy, read it, and write a report
in `{FINDINGS}` that a filer can file from without the source in hand
(read-and-file steps 7 to 9). What the source or the lead says about a
work is a claim to check, not a finding; the lead's condensation of a
source is the lead's text, never a source to quote.

1. **Read the entries in `{WHY}`**, by opening them: a code's title is not
   its statement.
2. **Find a lawful copy**, under the rules below. With a `{TEXT}`, check it
   first (see the traps).
3. **Read the work**, or your `{PART}` of it, in full; skim only what you
   say you skimmed. Quote exactly, with the page or section: the filer and
   the lead check every quote they lean on against the text.
4. **Recheck the record.** After reading, search it again with what the
   reading surfaced: the constructions, examples, rival readings and terms
   of art it turned out to involve, not only the words of `{WHY}`. Search
   by the mechanism's words and their synonyms, then open the nearest
   entries and read their statements. Report each held entry the first
   search missed, and correct any "not held" verdict it overturns. The
   codes in `{WHY}` are a start, not the frame.
5. **If neither the work nor a neighbour is reached, say so and stop.**
   Write nothing from memory.

## Your report

In `{FINDINGS}`, under about 250 lines per work, and one report for each
neighbour or supplement read:

- **Provenance**: the copy read (address, format), what was read and what
  skipped.
- **Copies located**, read or not: each with its exact address, its kind,
  and what stopped the fetch, with the date, so the filer can tell
  Unfetched from Unavailable. Name any host whose kind you were unsure of.
- **Summary**, **Contribution**.
- **Key results**, each with a section or page and a short verbatim quote.
- **Assumptions**, **Concepts**.
- **A verdict on the source's characterization** of the work, from
  `{WHY}`: what it gets right and wrong (authors, venue, year, what the
  work claims).
- **Bearing on each code** in `{WHY}`, and on each entry the recheck
  found: supports, qualifies, bounds, objects, or a parallel or analogy
  only, with the passage. Say which kind of bearing each is.
- **Limitations**, including gaps in the work's own argument: a step it
  asserts without showing, a condition it leaves unstated.
- **A candidate THEORY sentence** and its `promote_when`, asking only for
  what the sentence asserts.
- **Neighbours and supplements**: which neighbour stands in for an unread
  work and how far, and every other work you read and quoted.
- **The recheck**: what it found, by code.

## Known failure modes

- **A converted text loses content silently.** In the v0 run on *Crafting
  Interpreters*, conversion cut code blocks at the first `<`, and readers
  filtering code skipped prose. Check a `{TEXT}` before trusting it.
- **The wrong version of a work.** A long draft or a memo can pass for
  the registered paper (Wilson 1992); check the venue line or a footnote.
- **The brief's codes are not the frame.** In both v0 runs the rechecks
  found entries closer to the work than those the brief named ([CLAIM-1832](../claims.d/CLAIM-1832.md)
  for *Crafting Interpreters*, [CLAIM-1395](../claims.d/CLAIM-1395.md) for the collectors). Do the
  recheck even when the named codes seem enough.
- **An analogy's direction.** A reader took the collectors' remembered set
  to support a cheap cross-tier index for a record; the text showed it
  indexes the opposite direction of reference. Check a borrowed mechanism
  against the record's case, not only against the source.
- **Budget.** A part sized by the work's own divisions can leave no room
  for the recheck; the lead splits by size.

## Changes

- v1 (2026-12-14): persisted from the read-and-file skill's checklist "The
  reader's brief" and the two hand-written v0 briefs of 2026-12-13, at the
  owner's request. The rules for copies and the known routes are shared
  parts, `parts/copies.md.j2` and `parts/routes.md.j2`, which the skills
  point to instead of restating.
