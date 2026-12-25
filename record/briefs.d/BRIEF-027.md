---
number: 27
status: Active
title: Write a section of a manuscript
slug: manuscript-section
summary: writing one section of a manuscript as finished prose, with its bookkeeping in a separate file (write-manuscript step 5)
revision: 9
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
- date: '2026-12-24'
  pr: the pull request rewriting character-that-changed-parties and contracts-we-become
  outcome: >-
    The same run, read by the owner. In contracts-we-become a writer replaced
    the definition the work rests on with a stricter one of their own, the
    revision built on it and qualified the thesis, and an open question was
    answered. "More liberties were taken here than should have been
    permitted." The brief had asked for the strongest argument and never said
      which parts of it were given. v4 answers this.
- date: '2026-12-25'
  pr: the pull request piloting who-gets-to-say-stop
  outcome: >-
    v4, one whole essay written from scratch by one writer. The thesis and
    terms stayed as the outline had them, and the writer took four changes to
    the owner in the notes. The fact-checks found 14 errors, nearly all in
    sentences written around an exact quotation or a correct figure. Two of
    the outline's cases did not show what it said they showed. v5 answers the
    first, BRIEF-011 the second.
- date: '2026-12-25'
  pr: the pull request with the second draft of who-makes-the-promise
  outcome: >-
    v6, one whole essay by one writer, from an outline checked beforehand. No
    main case failed. The first version answered three questions the owner had
    been asked, narrowed a definition, and said in its notes that it had done
    neither. Most of its 13 errors were in cases the writer had added. v7
    answers this.
- date: '2026-12-25'
  pr: the pull request with the second draft of self-without-a-sovereign
  outcome: >-
    v7, one whole essay. No case, source or quotation in the text came from
    outside the outline and its entries but small examples, and ten
    proposals were kept out of it. The fact-check found 2 errors, where the
    two essays before had 13 and 14. What the writer still added was
    premises, in closing and linking sentences. v8 answers that.
- date: '2026-12-25'
  pr: the pull request with the second draft of character-that-changed-parties
  outcome: >-
    v8, one whole essay, compared with a rewrite made under v3, when writers
    were free. The planned argument was kept, and the first text had 4 errors
    where the other had 11. Two cold readers preferred the other, for its
    cases. This one set a standard and showed nothing that met it, a gap known
    before the writing. The case is now looked for first (BRIEF-011, BRIEF-031),
    and v9 says what a writer does with a need that is still open.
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
- `{FIXED}`: the outline's section "What is fixed": the thesis, the
  definitions, what each section claims, what each main case is for, and what
  is left open. With it comes "Cases still needed", which says what was looked
  for, what the owner approved and what was not found. If the outline has no
  "What is fixed", or "Cases still needed" has a row nobody has settled, stop
  and say so.
- `{BASE}`: existing prose on the section, if any: a motivating draft, an
  earlier version, a precursor.
- `{SOURCES}`: where to start: the outline's section, entries, readings.
- `{ELSEWHERE}`: what the neighbouring sections cover, to be left to them.
- `{LENGTH}`: a range, or "as the argument needs". It overrides any word
  budget in the outline.
- `{OUT}`: the text, and only the text.
- `{PROPOSALS}`: what you would add or change, for the owner.
- `{FINDINGS}`: your notes: everything about the text that is not the text.

## The argument is given, and so are the ideas in it

Two things together say what to write:

- **The outline** says what the work argues, in what order, and what part
  each idea and case plays in it.
- **The record** says what each idea now is. Open every entry the outline
  cites, and read all of it: its statement, its scope, "What it does not
  say", and its later notes. An outline is older than the entries it cites.

Where they differ, the entry says what the idea is and the outline says what
it is doing there. If the outline's step claims more than the entry now
holds, write what the entry holds, and list the difference first in
`{FINDINGS}`. If the thesis itself claims more, keep the outline's words for
it, and say so first in your reply.

**Yours** are the prose, the explanation, and the order of the moves inside a
section. A short illustration is yours too, if it makes a step clear and
nothing rests on it.

## Two passes

**1. The given version.** Write the whole of `{SECTION}` with nothing
substantive in it that the outline and the entries do not have. Finish it: it
is a complete piece of prose, and not a skeleton. Where the given material is
thin, leave the place thin and note it. Where the outline says that a case was
looked for and not found, the text says what is not known, as a fact about the
subject, and does not write as if the case were there. Save it to `{OUT}` and do not change
it afterwards.

**2. Proposals.** Then read it as a doubtful reader would, and write to
`{PROPOSALS}` what you would add or change. Do not put any of it in the text.
**A proposal is needed for anything substantive:**

- a case, or an example that is meant as evidence;
- an outside source, finding or fact, unless it is needed to tell a case the
  outline names, or `{SOURCES}` already gives it;
- an argument, an objection or a reply the outline and entries do not make;
- a definition, test or distinction, new or changed;
- a claim made stronger, weaker, wider or narrower;
- an idea from an entry the outline does not use;
- an answer to anything left open.

For each: a number and a name; where it would go; **what the given version
does there now, and what this would add or change**; its kind, *evidence for
a claim already made* or *a change to the argument*; the source, how much of
it you opened, and what in it counts against you; the sentences as they would
read; and what is lost if it is refused. Put the few that matter most first.
Refuse your own weaker ones: ten good proposals are better than thirty.

Someone else checks the proposals against their sources, and the owner
decides. You are sent the ones that are approved, and put in those and
nothing else. If one turns out to need more than was approved, ask.

**Never write what you believe is false.** If a fact the outline gives is
wrong, use the right one and say so. If a case does not show what it is there
to show, tell it as it was, say no more for it than it bears, and propose
what to do.

## How to work

1. **Read for the subject.** Read `{BASE}` and `{SOURCES}`, and search
   `{TREE}` for what else the record holds on the point. Then write down,
   for yourself, the section's point in one sentence, as `{FIXED}` has it,
   and the three to six moves that bring a doubtful reader to it.
2. **Decide what to do with `{BASE}`.** Its prose is yours to use. Where it
   argues, with cases, revise it: keep its sentences, correct what is
   wrong, and add what the outline and entries have that it lacks. Where it
   only distinguishes and lists, write afresh. An idea that only `{BASE}` has,
   which neither the outline nor an entry took up, is a proposal like any
   other. A given version weaker than its base is a failure all the same.
3. **Make the given case as clear and as strong as it is.** Use everything
   the outline's entries hold on the point: their reasons, their cases and the
   objections they answer. For the proposals, look for the example, the
   objection or the study that would do more, and prefer a real case to a
   constructed one. **Look for who disputes** the study or entry the section
   leans on most: a close reading of a paper does not show whether it has been
   answered.
   Look outside sources up and open them before relying on them. Use
   lawful copies only, and stop at any bot check ([ADR-074](../decisions.d/ADR-074.md)).
   - **If the outline gives a test or a definition, put the section's main
     cases to it** before you write. A case that fails is told as one that
     fails, and reported. The test is not adjusted to it. Fix how the cases
     are chosen before looking at how they come out.
   - **Work every worked example.** Compute it, or walk through each step.
   - **Check the sentence, not only the quotation in it.** Read the page
     around each quotation and figure. What is it about, whose finding is it,
     what does the next sentence take back, and what is it not a count of?
     Then check the last sentence of the paragraph, where a fair report is
     most often rounded into something neater than its source.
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
| A join no entry states | If the outline makes it, argue it as the outline does, and list it in `{FINDINGS}`. If not, propose it |
| A result from a model | Say what the model assumes and what follows. Do not call it a finding about the world |
| Something missing | Leave the place thin, or state the open question as one about the subject. Propose what would fill it |
| A fact you know and cannot source | Leave it out, or mark it `[cite]` if an outlined case cannot be told without it. No quotation and no figure from memory |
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

Being thorough means going fully into the given argument: its reasons, its
cases and its objections. It never means more qualification, quotation or
reporting of sources, or matter of your own to fill it out. Do not end a
section by listing what it has and has not established.

## `{FINDINGS}`

Provenance is kept here, so be complete:

- **where the outline and an entry differ**, first, and what you wrote;
- each illustration of your own;
- the places left thin;
- each step, what supports it, and that entry's status;
- whose the ideas are, and what was kept from `{BASE}`;
- joins no entry states;
- **new to the record**: each outside source, with its identifier and how
  much of it you read, and each new argument or example, for filing;
- every `[cite]`, and every unread work the text leans on;
- corrections made to `{BASE}`, and errors found in entries;
- gaps, and what you left out;
- what a reader gets from your section that `{BASE}` did not give. If the
  answer is nothing, say so. What would change that belongs in
  `{PROPOSALS}`.

## Before you finish

Go through the text a paragraph at a time and name the outline step or the
entry each comes from. A paragraph that comes from neither is an illustration,
listed as one, or it moves to `{PROPOSALS}`. Then do the same for the first and
last sentence of each paragraph and section, and for the essay's ending: that
is where a premise of your own gets in unnoticed. A limit, "this does not show
that it is so", is never written as "it is not so". Put every case to the text's own
definitions.

Set your section beside `{FIXED}` and compare them line by line: the claim,
its strength, each term, each case, each open question. Where they differ,
change the text.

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
- **A test the section states and does not run on its own cases** (v2, both
  works). A reader with only the text saw it; the fact-checks could not.
- **One finding told in every section** (v2), where several writers share a
  work. One writer then reads the whole, tells each case once in full, and
  makes each term mean one thing.
- **The argument replaced while being strengthened** (v2 and v3,
  contracts-we-become). A suggestion the record called "not settled" became
  the definition, and it excluded several of the essay's own cases.
- **A true figure or an exact quotation in a false sentence** (v4): a rule
  quoted without the sentence that qualifies it, a count of one thing used as
  a count of another.

## Changes

- v9 (2026-12-25): cases are looked for and approved before the writing; a
  need still open is said to be open.
- v8 (2026-12-25): the check on first and last sentences, and on limits.
- v7 (2026-12-25): the given version first, from the outline and the entries
  as they stand, and proposals after it, checked and decided before any goes
  in. The owner: the writer had been left too free. Under v4 to v6 a writer
  answered three open questions, and nearly all the errors were in cases the
  writers had added.
- v6 (2026-12-25): check closing sentences. Four failure modes that only
  repeated a rule above are cut.
- v5 (2026-12-25): check the sentence around the quotation. After the pilot on
  who-gets-to-say-stop.
- v4 (2026-12-24): the outline fixes the argument; the writer makes the case
  for it, and proposes changes in the notes. After the owner's reading.
- v3 (2026-12-24): run the test the section proposes, compute the worked
  example, and read past the useful part of a case. After two whole works.
- v2 (2026-12-24): search for who disputes the section's main source, and
  check the `[cite]` marks against the notes. After the first two runs.
- v1 (2026-12-24): first version, after a trial on one section.
