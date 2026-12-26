---
number: 30
status: Active
title: Check that a manuscript argues what its outline says
slug: manuscript-argument-check
summary: 'comparing what a finished text argues with what its outline fixed (write-manuscript step 7)'
revision: 4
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
- date: '2026-12-25'
  pr: the pull request with the second draft of self-without-a-sovereign
  outcome: >-
    v3, a first version of 12,750 words. 42 of 56 items the same, 6 added.
    Step 1 was blind this time, and writing out the text's own definitions
    first is what showed its three most serious faults. Two faults came from
    the outline or the entries, and the report had no place for them. v4
    gives them one.
- date: '2026-12-25'
  pr: the pull request with the second draft of character-that-changed-parties
  outcome: >-
    v4, on two versions of one essay. In the first version written to the
    outline 38 of 65 items were the same and 13 added, 6 of them substantive.
    In the freer one 24 of 54 were the same, with 34 additions. Worked as
    written.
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
- `{APPROVED}`: for a later version, the proposals the owner approved.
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
paste. Rewording that says the same thing is *same*. Then the contradictions
from step 4. Mark apart any fault that the text inherits from the outline or
an entry: the owner mends those, not the writer.

**In a first version, everything substantive must come from the outline or
from an entry it cites.** List every case, source, argument, objection or
reply that does not, with the line: it is *added*, however good it is. Check
too that each cited idea is stated as its entry now has it. In a later
version, whatever was approved is allowed, and nothing else.

Do not weigh the writer's proposals. Check that the text does not already make
them, and do not take the notes' word for it.

Reply with the counts for each mark, the serious items in a line each, and
the file's path.

## Changes

- v4 (2026-12-25): faults inherited from the outline are reported apart.
- v3 (2026-12-25): in a first version anything substantive that is not given is
  *added*, and each idea is compared with its entry as it stands.
- v2 (2026-12-24): the outline comes after step 1; added cases are put to
  the text's definitions too. After the first run.
- v1 (2026-12-24): first version, after contracts-we-become was rewritten on
  a definition its outline did not have, and five fact-checks and a cold read
  did not say so.
