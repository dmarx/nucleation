---
number: 28
status: Active
title: Fact-check part of a manuscript
slug: manuscript-factcheck
summary: 'checking a manuscript''s quotations, figures, codes and outside sources against the sources (write-manuscript step 8)'
revision: 5
date: '2026-12-24'
preface:
- SEC-tmp5zowh
purpose: 'Find where a manuscript says more than, or something other than, its sources do, by a reader who did not write it (write-manuscript step 8).'
used:
- date: '2026-12-24'
  pr: the pull request rewriting character-that-changed-parties and contracts-we-become
  outcome: 'Seven checks over two works, each on two to four sections or on a diff. The first five found 31 errors and 60 overstatements. Among them were cases that showed the opposite of what they were used to show, and a computed example that was false. The five ran before the revision, so the corrections could change the argument.'
- date: '2026-12-25'
  pr: the pull request with the second draft of self-without-a-sovereign
  outcome: >-
    v3, three checks: an outline, a text and a writer's proposals. The
    outline check compared one author with the record's note on them and
    passed a line that the author's own footnotes contradict; the later check
    opened the paper. No proposal failed, and 8 of 10 needed rewording. v4
    answers the first.
- date: '2026-12-25'
  pr: the pull request with the second draft of character-that-changed-parties
  outcome: >-
    v4, the same three checks. The proposals check read the whole of an article
    that a proposal charged with an error, and found that the quotation stopped
    just before the words that told against the charge. v5 asks for that by
    rule, and for the same check on candidate cases.
---

# BRIEF-028: Fact-check part of a manuscript

You did not write this text. Find where it says more than, or something other than, its sources do.

The record is in `{TREE}` (read-only for you). A code is a file there; find it with `find record -name "<code>.md"`. Open every source you judge against; do not judge from memory. Do not edit the text, and do not run git.

## Parameters

- `{TREE}`: the working tree.
- `{SECTIONS}`: the files to check, or the diff to check when only changes
  need it. For an outline, its section "What is fixed".
- `{NOTES}`: the writer's notes.
- `{FINDINGS}`: your report.

## What to check

For each section, check:
1. **Every quotation** against the source named: exact words, right speaker, right date and page where given, and not cut so that its sense changes.
2. **Every figure, date, name and event.** Recompute every computed number.
3. **Every code**: does the entry say what the sentence says? A claim the entry holds more weakly, or holds of something narrower, is a finding. So is a sentence that states as fact what the entry marks as disputed or as one reading. Statuses need not be mentioned in the text, but tell me where the argument leans on an entry that is Proposed, Rejected or Retired and the prose gives no hint that the point is open.
4. **Every outside source**: does it exist as cited (authors, year, title, venue, DOI), and does it support the sentence? Say which you could open in full, in part, or only as an abstract.
5. **Disputes**: for the study or case each section leans on most, does a published answer or failed replication exist that the text does not mention?
6. **`[cite]` marks**: find a source for each if you can.

The writers' notes list what they had not read. Start with those items; do not take the notes' word for the rest.

Never send an email address to an outside service. Load web search and fetching with ToolSearch. Paraphrase copyrighted sources beyond short quotations.

Report to `{FINDINGS}`, by section, most serious first: the sentence (quoted, enough to find it), what is wrong, the evidence (source, place, and the words), and the smallest replacement that would be right, ready to paste. Separate **Wrong**, **Overstated or unsupported**, **Could not verify**, and **Fine but improvable**. End with a list of what you checked and found right, briefly, and counts. Do not pad with matters of taste. Reply with the counts, the serious items in one line each, and the file's path.

## On an outline, before anything is written

Check "What is fixed" and nothing else. For each main case, open its published
source and say what it shows, beside what the outline says it shows. For each
fact and each reading of an author, say whether a source bears it out, and
mark what only the motivating draft says. Open the author, not only the
record's note on them: agreeing with a note checks the copying, not the claim. Give the facts a writer will need,
with dates and pages: what happened next, who disputes it, and what the case
does not show. Say which other real case would serve better, if one would. A
claim that is argued, not reported, needs no source. Say of it only
whether a published author has answered it. Do not mend the argument.

## On a writer's proposals, or on candidate cases

Candidate cases are those found for an outline before the writing
([BRIEF-031](BRIEF-031.md)). Open the source of each one and give a verdict: *holds*, *holds if reworded*
(give the words), or *fails*. Say whether it does what it says it would do to
the text, whether it is evidence for a claim already made or in fact changes
the argument, whether the record already holds it or its opposite, and what
in the source tells against it. Do not say whether to accept it.

Where it charges someone with an error, read the whole of what they wrote and
not only the passage quoted. Look at the words just before and just after the
quotation: what was left out is often what tells against the charge.

## Known failure modes

- **A corrected fact left in place in the other sections that repeat it.**
  List every place.
- **Counts the writer made themselves** pass as checked because they are not
  quoted from anyone. They need someone to reproduce them from the data,
  with the selection made before the results are seen.

## Changes

- v5 (2026-12-25): candidate cases are checked as proposals are; a work charged
  with an error is read whole.
- v4 (2026-12-25): an outline's readings of authors are checked at the source.
- v3 (2026-12-25): a mode for a writer's proposals.
- v2 (2026-12-25): a mode for an outline, before drafting. After two main
  cases of who-gets-to-say-stop turned out not to show what they were for.
- v1 (2026-12-24): first version.
