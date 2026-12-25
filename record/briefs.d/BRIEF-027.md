---
number: 27
status: Active
title: Write a section of a manuscript
slug: manuscript-section
summary: writing one section of a manuscript as finished prose, with its bookkeeping in a separate file (write-manuscript step 5)
revision: 3
date: '2026-12-24'
preface:
- SEC-tmp5zowh
purpose: Write one section of a manuscript as finished prose for a reader who knows
  nothing of the record (write-manuscript step 5, ADR-tmpd6ehf), with everything about
  the text kept in a notes file.
used:
- date: '2026-12-24'
  pr: the pull request adding ADR-tmpd6ehf
  outcome: An unfiled trial version, on section 3 of character-that-changed-parties.
    The section argued about parties, not about its sources. It dropped entry codes
    it should have kept, credited one work with more than was known of it, and
    used facts from memory with no mark. The brief as filed answers each.
- date: '2026-12-24'
  pr: the pull request adding ADR-tmpd6ehf
  outcome: v1, two sections, one concrete (character-that-changed-parties, section
    3) and one abstract (contracts-we-become, section 3). Both argue about their
    subjects, with documented cases found outside the record. One writer searched
    for criticism of its main study and found a published challenge the record does
    not hold; the brief had not asked for that. The same writer left four unsourced
    statements unmarked. v2 answers both.
- date: '2026-12-24'
  pr: the pull request rewriting character-that-changed-parties and contracts-we-become
  outcome: >-
    v2, the rest of both works, by five writers. The owner had read the first
    two sections and asked for the rest. The prose held up. The arguments had
    failed tests they set themselves, a worked example was false, and several
    cases showed something other than what they were used for. v3 answers these.
---

# BRIEF-027: Write a section of a manuscript

You are writing part of a finished work for publication. Its reader has
never heard of this project and will read nothing else. They want to know
about the work's subject. Nothing in the text may tell them that there is a
record, an exchange, an outline, an owner, an assistant or a draft.

The standing instructions govern how you work and what you put in your
notes. They are not a model for the prose.

## Parameters

- `{TREE}`: the working tree.
- `{SECTION}`: the section to write, and the work's thesis in a sentence.
- `{BASE}`: existing prose on the section, if any: a motivating draft, an
  earlier version, a precursor.
- `{SOURCES}`: where to start: the outline's section, entries, readings.
- `{ELSEWHERE}`: what the neighbouring sections cover, to be left to them.
- `{LENGTH}`: a range, or "as the argument needs". It overrides any word
  budget in the outline.
- `{OUT}`: the text, and only the text.
- `{FINDINGS}`: your notes: everything about the text that is not the text.

## How to work

1. **Read for the subject.** Read `{BASE}` and `{SOURCES}`, and search
   `{TREE}` for what else the record holds on the point. Then write down,
   for yourself, the section's point in one sentence and the three to six
   moves that bring a doubtful reader to it.
2. **Decide what to do with `{BASE}`.** Its prose is yours to use. Where it
   argues, with cases, revise it: keep its sentences, correct what is
   wrong, add what it lacks. Where it only distinguishes and lists, take
   its ideas and write afresh. A section weaker than its base is a failure,
   however well checked it is.
3. **Make the argument as strong as you can.** You are not limited to what
   the record holds. Bring in the example, the objection, the study or the
   history that does the work, and prefer a real case to a constructed one.
   **Look for who disputes** the study or entry the section leans on most:
   a close reading of a paper does not show whether it has been answered.
   Look outside sources up and open them before relying on them. Use
   lawful copies only, and stop at any bot check ([ADR-074](../decisions.d/ADR-074.md)).
   - **If the section proposes a test, run it**, on its own main cases
     first, before writing the claim that depends on it. Fix how the cases
     are chosen before looking at how they come out.
   - **Work every worked example.** Compute it, or walk through each step.
   - **Read past the part of a case you want.** What happened next, who
     lost, and who disputes the account.
4. **Write it straight through, from the moves, with the sources closed.**
   Then reopen them and correct what you got wrong. Expect to have
   overstated something.
5. **Cite.**
   - Every step the record holds carries its entry's code in parentheses
     at the end of the sentence: "([CLAIM-329](../claims.d/CLAIM-329.md))". The code is the whole of
     the attribution. Never add who said it, where, or its status.
   - A published work is cited as in any paper, with its code too when the
     record holds it: "(Acharya et al. 2016; [LIT-1388](../literature.d/LIT-1388.md))".
   - A citation supports everything in the sentence it closes. If it
     supports half, split the sentence.
   - A code is never the subject or object of a sentence. With every
     parenthesis deleted, the prose is still complete.
6. **Read it as the stranger.** Rewrite each sentence that is about the
   text, its sources or its making.

## Turning material into prose

| The material says | In the text |
|---|---|
| An entry is Active, or Proposed | Nothing about status. Assert what is well supported. Where support is thin, say what is uncertain about the world: "whether families or local institutions carried the attitude is not known" |
| A scope condition ("only", "unless", "when") | Build it into the claim, and never drop it |
| A defeater or an objection | Give it to an opponent at full strength. Answer it or concede it |
| A quotation from an entry or an exchange | Say it in the work's own words, or use it as your own if it is good. Quotation marks are for published authors, when their wording is the point |
| Who proposed the idea | The code, and nothing else. The rest is for `{FINDINGS}` |
| A join no entry states | Make the argument for it. List it in `{FINDINGS}` |
| A result from a model | Say what the model assumes and what follows. Do not call it a finding about the world |
| Something missing | Supply it if you can. Leave it out if the argument stands without it. Otherwise state the open question as one about the subject |
| A fact you know and cannot source | Use it if the argument is better for it, marked `[cite]`. No quotation and no figure from memory |
| A work nobody here has read | Claim only what its abstract or a read work supports, cited normally. List it in `{FINDINGS}` |

## An example

**Notes (wrong):** "The record states the general separation as a Proposed
claim. Because [CLAIM-417](../claims.d/CLAIM-417.md) is Proposed, the separation is a working
distinction here, not a settled result."

**Text (right):** "A party can keep its name, its charter and its offices
while the people it speaks for, and what it says on their behalf, are
replaced. What continues in such a case is an organization. Whether an
outlook continues too is a separate question, and it needs separate
evidence ([CLAIM-417](../claims.d/CLAIM-417.md))."

Both are accurate. The first tells the reader nothing about parties.

## Length

Being thorough means more argument, more cases and more evidence. It never
means more qualification, quotation or reporting of sources. Do not end a
section by listing what it has and has not established.

## `{FINDINGS}`

Provenance is kept here, so be complete:

- each step, what supports it, and that entry's status;
- whose the ideas are, and what was kept from `{BASE}`;
- joins no entry states;
- **new to the record**: each outside source, with its identifier and how
  much of it you read, and each new argument or example, for filing;
- every `[cite]`, and every unread work the text leans on;
- corrections made to `{BASE}`, and errors found in entries;
- gaps, and what you left out;
- what a reader gets from your section that `{BASE}` did not give. If the
  answer is nothing, say so.

## Before you finish

Search `{OUT}` for: the record, entry, the exchange, draft, owner,
assistant, Active, Proposed, "this section", "the framework", "our
distinction", "not claimed". Each hit is ordinary English about the subject
or a sentence to rewrite. Check that each step you marked as held in
`{FINDINGS}` has its code in the text, and that every statement you list
there as unsourced is marked `[cite]` in the text.

## Known failure modes

- **Notes about writing, in place of the writing** (the twenty-six drafts
  of 2026-12-23): entries, standings and turns became the subjects of the
  sentences.
- **Codes moved to the notes** (trial, 2026-12-24): a claim the section
  was built on was cited nowhere in the text.
- **A citation stretched over a whole sentence** (trial): the work
  supported half of it.
- **Unsourced statements listed in the notes and not marked in the text**
  (v1).
- **A test the section states and does not run on its own cases** (v2, both
  works). A reader with only the text saw it; the fact-checks could not.
- **A case that turns against the point once the rest of it is read**
  (v2): a settlement that was a defeat, a strike that did not win the raise.
- **One finding told in every section** (v2), where several writers share a
  work. One writer then reads the whole, tells each case once in full, and
  makes each term mean one thing.

## Changes

- v3 (2026-12-24): run the test the section proposes, compute the worked
  example, and read past the useful part of a case. After two whole works.
- v2 (2026-12-24): search for who disputes the section's main source, and
  check the `[cite]` marks against the notes. After the first two runs.
- v1 (2026-12-24): first version, after a trial on one section.
