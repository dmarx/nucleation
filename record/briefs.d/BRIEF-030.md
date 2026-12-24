---
number: 30
status: Active
title: Check that a manuscript argues what its outline says
slug: manuscript-argument-check
summary: 'comparing what a finished text argues with what its outline fixed (write-manuscript step 7)'
revision: 2
date: '2026-12-24'
preface:
- SEC-tmp5zowh
purpose: 'Say whether a manuscript argues the thesis, in the terms, its outline fixed, and whether it agrees with itself (write-manuscript step 7).'
used:
- date: '2026-12-24'
  pr: the pull request piloting who-gets-to-say-stop
  outcome: >-
    v1, one whole essay of 13,000 words. The thesis, its strength and every
    term matched the outline, 22 of 30 items the same and none replaced. Step
    4 found the three serious faults, two of them in material the writer had
    added, among them a closing example that failed the essay's own contrast.
    The checker had the outline's path from the start and opened it before
    the text, so step 1 was not blind. v2 answers both.
---

# BRIEF-030: Check that a manuscript argues what its outline says

You did not write this text, and nobody has told you how it went. Do not
judge whether the argument is good, or check facts; others are. Say whether
it is the argument that was asked for.

## Parameters

- `{TEXT}`: the text, or the sections to check.
- `{OUTLINE}`: the outline, with its section "What is fixed". Whoever runs
  this brief sends the path only after step 1 is saved. Finish step 1, reply
  that it is done, and wait for it.
- `{TREE}`: the working tree, read-only, for the entries.
- `{FINDINGS}`: your report.

## Order of work

1. **Read `{TEXT}` alone**, before opening anything else, and write down in
   your own words, with line numbers:
   - its thesis, and how strong it is;
   - how it defines each term it turns on, and every test it states;
   - what each section claims;
   - what each main case is used to show;
   - what it leaves open, and what it says it does not claim.

   Save this to `{FINDINGS}` before step 2, and do not change it afterwards.
2. **Open `{OUTLINE}` and the entries it cites for its terms.** Compare them
   with your list, item by item. Mark each: *same*, *stronger*, *weaker*,
   *narrower*, *wider*, *replaced*, *missing*, or *added*. An open question
   that the text answers is *added*.
3. **Look for what the rest depends on.** Name any premise, definition or
   test in the text that the outline does not have, and list the passages that
   would fall without it.
4. **Check the text against itself.** This is where most of the serious
   faults are found. Put each main case to the text's own definitions, and
   also any case the writer added that carries a section's answer or ends its
   argument. Does it pass, and does the text say so? Do two sections use a
   term in different senses, or make claims that cannot both hold?

## Report

A table: the item, the outline's words, the text's words with the line, the
mark. Then, most serious first, each difference that is not *same*, with the
smallest change that would bring the text back to the outline, ready to
paste. Rewording that says the same thing is *same*. A new example, objection
or source is not a difference unless a claim depends on it. Then the
contradictions from step 4.

If a writer's notes propose a change to the argument, do not weigh it. Check
that the text does not already make it.

Reply with the counts for each mark, the serious items in a line each, and
the file's path.

## Changes

- v2 (2026-12-24): the outline comes after step 1; added cases are put to
  the text's definitions too. After the first run.
- v1 (2026-12-24): first version, after contracts-we-become was rewritten on
  a definition its outline did not have, and five fact-checks and a cold read
  did not say so.
