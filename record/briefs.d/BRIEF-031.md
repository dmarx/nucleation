---
number: 31
status: Active
title: Find the cases an outline needs
short_label: "Find cases for outline"
slug: manuscript-case-search
summary: 'finding real cases for the places where an outline''s argument has none, before any prose is written (write-manuscript step 2a)'
revision: 1
date: '2026-12-25'
preface:
- SEC-008
purpose: 'For each case an outline says its argument still needs, find real candidates, open their sources, and say what each shows and what tells against it, so that the owner can choose before the writing starts (write-manuscript step 2a, ADR-212).'
---

# BRIEF-031: Find the cases an outline needs

An outline lists what its argument still needs: places where a claim, a
distinction or a standard has no real case behind it. Find cases for those
places. The writer will not be free to add any, so a need you leave unmet
will show in the finished work. You do not write the work, mend its argument
or decide what goes in.

## Parameters

- `{TREE}`: the working tree, read-only.
- `{OUTLINE}`: the outline. Read "What is fixed" and "Cases still needed".
- `{WHERE}`: where to look first: earlier versions of the work, its
  motivating draft, its notes, the lines it draws on.
- `{FINDINGS}`: your report.

## How to look

1. **Read the argument first**, then write down for each need what a case
   would have to contain in order to meet it, and what would only look as if
   it did. Do this before you search, and do not adjust it to what you find.
2. **Look in this order**: the record (CASEs, readings, claims' evidence);
   `{WHERE}`; then outside. A case from an earlier version comes with no
   credit for having been used: open its source again.
3. **Look for the case that would tell against the claim** as hard as for the
   one that would bear it out. If the best cases tell against it, that is the
   finding.
4. **Prefer** the documented to the constructed, the particular (who, where,
   which day, what was said) to the general, and a case a stranger will
   follow without a lesson first. Prefer one case that meets two needs to
   two cases.
5. **Open the source of every candidate**, and read past the useful part:
   what happened next, who disputes it, and whose account it is.

**When a need is for an error somebody made**, read the whole of the work you
would charge with it, and what its author has said since. Quote past the
place where the quotation is useful. Say whether they were answered at the
time, and whether the answer needed this work's distinction. Prefer an error
made on more than one side.

## Report

For each need, up to three candidates, best first. For each:

- the case in three to six sentences, with dates, names and exact quotations;
- what it shows, in the outline's own terms, and what it does not show;
- **what tells against using it**;
- its sources, with identifiers, and how much of each you opened;
- whether the record holds it, by code;
- whether it is evidence for the claim as the outline has it, or would change
  the claim or answer something the outline leaves open.

**"Nothing found" is an answer.** Give it where the candidates do not meet
what you wrote down in step 1, with where you looked and the nearest miss.
Never lower the bar in order to fill the place.

Then list any need the outline has and does not name: read each section's
claim, and each standard the work sets for itself, and ask what a stranger
would want to be shown.

Reply with a line for each need (met, met in part, nothing found), and the
file's path.

## Changes

- v1 (2026-12-25): first version. In character-that-changed-parties the work
  said that its distinctions are worth having only if they prevent real
  errors, and showed none. The README had listed the gap for two days, the
  writer was not free to fill it, and two readers called it the main fault.
