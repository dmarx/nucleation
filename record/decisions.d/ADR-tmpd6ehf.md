---
status: Active
title: 'A manuscript is written as the finished text: it may build on its motivating draft and on sources the record does not hold, it cites entries by code alone, and standing and voice stay in its notes'
version: 1
tags:
- record
- style
date: '2026-12-24'
summary: >-
  At the owner's word of 2026-12-24: the drafts "all sound like they are
  notes describing a writing process in preparation of writing a thing
  instead of actually producing the thing", and are "even further from
  useful than the material the writing agents are starting from". Four
  rules change. A writer may build directly on the motivating draft's
  prose. An entry's code in parentheses is the whole of its attribution in
  the text: no standing, voice or provenance beside it. A writer first
  writes the whole text from the outline's argument and each idea as its
  entry now has it, and then proposes additions, which go in only when the
  owner approves them; they may use sources the record has not taken in.
  The argument itself (thesis, definitions, what each section claims, what
  is left open) is the outline's, and only the owner changes it. What is new is listed in the section's notes and goes back to
  the record after the draft, not before it. This replaces parts of
  invariants 2 to 5 of [ADR-143](ADR-143.md). A brief for the writer is kept
  ([BRIEF-027](../briefs.d/BRIEF-027.md)). Rejected: repeating [ADR-151](ADR-151.md)'s rule more firmly, a
  clean-up pass over drafts written as before, and removing codes from the
  text.
influenced_by:
- ADR-143
- ADR-151
- ADR-163
- ADR-166
---

# ADR-tmpd6ehf: A manuscript is written as the finished text: it may build on its motivating draft and on sources the record does not hold, it cites entries by code alone, and standing and voice stay in its notes

## Context

[ADR-151](ADR-151.md) ruled on 2026-11-25 that a manuscript argues for a reader outside
the record, with standings, voices and process in its README. Eight
articles were rewritten to it. A month later the first drafts of
twenty-six works (pull request 1177) had the old fault again. The section
of character-that-changed-parties on carrier, character and lineage says
"Because [CLAIM-417](../claims.d/CLAIM-417.md) is Proposed, the separation is a working distinction
here, not a settled result." ChatGPT's version of that section, which its
writer started from, is about parties.

The ruling did not hold because the instructions around it still asked for
the opposite:

- [ADR-143](ADR-143.md) asked every step to cite its entry "with its standing"
  (invariant 2), every join to be announced (3), and every thesis to be
  named as its author's (4).
- The write-manuscript skill's step 5 asked for the same in the text, and
  let the motivating draft be quoted "only as the draft". A writer with
  good prose in hand could only report on it.
- The outlines give each step a standing and a voice, and writers copied
  them into sentences.
- Nothing in a manuscript was to be new, so what a writer could add was
  mostly a qualification.
- The brief the twenty-six drafts were written from was not kept
  ([ADR-163](ADR-163.md)), so it could not be corrected.

The owner ruled on 2026-12-24: "yes writers can build on chatgpt prose
directly. statuses and attribution can leave the text, but item codes
should still be cited at least parenthetically (no text other than the code
should be needed for attribution, the code is sufficient), writers are
encouraged to use content on the record as they are able to locate it, but
absolutely are welcome to strengthen the argument however they deem fit,
including pulling in external sources or facts we haven't previously
integrated into the inquiry already."

## Decision

- **The text is the thing itself.** It is about its subject, never about
  the record, the exchange, the draft or its making.
- **The code is the attribution.** A step the record holds cites its entry
  by code, in parentheses. Nothing else is needed: no standing, no owner or
  assistant, no turn. What is uncertain is said as a fact about the
  subject. Published works are cited as in any paper, with their code too
  where the record holds them.
- **The motivating draft is material.** A writer may keep, revise or
  replace its prose. Its origin is stated in the README. Its claims are
  still checked ([ADR-143](ADR-143.md)'s fifth invariant, as to the audit).
- **The argument is the outline's.** Its section "What is fixed" gives the
  thesis, the definitions, each section's claim, what each main case is for
  and what is left open. Writers and reviewers propose changes to these in
  their notes and never make them in the text. The owner decides. An
  independent reader compares the text with the outline after every version
  ([BRIEF-030](../briefs.d/BRIEF-030.md)).
- **The cases the argument needs are looked for before the writing.** The
  outline lists each place where its argument has nothing real to show.
  Someone looks, someone else checks what is found, and the owner chooses
  what goes into the outline. A place left empty is said to be empty
  ([BRIEF-031](../briefs.d/BRIEF-031.md)).
- **The given version comes first.** A writer writes the whole text from
  the outline's argument and from each idea as its entry now characterizes
  it, and adds nothing substantive.
- **The case for it may outgrow the record, by approval.** After the given
  version, the writer proposes arguments, examples, facts and outside
  sources, each with what it would add to that version or change in it. The
  proposals are checked against their sources, and the owner decides which go
  in. A source relied on is one that was opened. A fact that could not be
  sourced is marked `[cite]` until it is.
- **The bookkeeping is in the notes.** Each section has a notes file, or
  its part of the README: what supports each step and its standing, whose
  each idea is, the joins, the gaps, and what is new to the record. What is
  new is filed after the draft, by the skill's step 6. It does not hold the
  draft up.

These replace the parts of [ADR-143](ADR-143.md)'s invariants 2 to 5 that said
otherwise. Its invariants 1 and 6 to 8 stand, and so does [ADR-151](ADR-151.md).

The bullet on the argument was added the same day, before this decision was
merged. Its first form said only that "the argument may outgrow the record".
Contracts-we-become was then written throughout from it, and the owner found
that "the main thesis may have been changed to something the record doesn't
even hold", and "more liberties were taken here than should have been
permitted". A writer had replaced the definition with a stricter one, which
excluded several of the essay's own cases. The revision qualified the thesis
and answered a question the record holds open. No check compared the text
with the outline. The owner then asked for instructions "more true to the
shape of the argument as already outlined".

The two bullets on the given version and on approval replaced one that let
writers add as they went. Three essays were written under it. In the third
the text answered three questions the owner had been asked, while its notes
said it had not, and nearly all its errors were in cases the writer had
added. The owner, on 2026-12-25: "I'm probably being too lenient on letting
the writer's take creative liberties. change the briefs to have them try to
write up the argument according to the combined intent of the argument
outline and current state of the record's characterization of the ideas, and
to propose potential substantive changes/additions before integrating them,
and only after writing up the version without them first to help clarify what
they add or change." This narrows the ruling of 2026-12-24 quoted above.

The bullet on looking for cases came from the second use of that rule. Two
versions of character-that-changed-parties were compared, one written freely
and one written to the outline. The second kept the argument and had fewer
errors. Two readers, given both without names, preferred the first, for its
cases. The second set a standard and had nothing that met it. That gap had
been listed since the first draft, and the writer was not allowed to fill it.
The owner, on 2026-12-25, of the lead's proposal to "list the cases an outline
still needs, and look for them before the writing starts": "integrate these
changes to the process".

## Alternatives considered

- **Let the writers change the argument and report it.** Tried on
  contracts-we-become. The report came after 30,000 words had been built on
  the change.
- **Hold writers to the record's own content**, so that nothing can drift. It
  would keep out sources that help. The given version is held to the record,
  and may be thin in places. The proposals are for those places.
- **Have proposals before the writing.** A list made before there is a text
  cannot say what each item changes in it. Missing cases are the exception:
  the outline alone shows where they are missing, and the owner approves them
  as they approve proposals.

- **State [ADR-151](ADR-151.md)'s rule more firmly.** It was already stated, and the
  other instructions outvoted it. The fix is to take those away.
- **Draft as before and clean the text up afterwards.** Removing the
  bookkeeping leaves a section with little argument in it, since the
  bookkeeping was what the writer spent the section on.
- **Take the codes out of the text.** The owner wants them kept, and they
  are what lets a check trace a step to its entry.
- **File everything new before drafting on it**, as invariant 3 was
  applied. It keeps the record ahead of the text, and keeps the text from
  containing anything a writer thought of while writing it.

## Consequences

- [BRIEF-027](../briefs.d/BRIEF-027.md) is the writer's brief. The write-manuscript skill's steps 2a,
  5, 6, 7 and 8 change to match, and so does the outline brief ([BRIEF-011](../briefs.d/BRIEF-011.md)),
  which now gives standings and voices in one table at the end and not
  beside each step.
- Review starts with a reader who gets only the text (the skill's step 7).
- It has been applied in pull requests of their own, kept apart from this
  decision at the owner's word of 2026-12-28 ("integrate those improvements on
  their own before integrating their consequences"): two sections (1191), two
  works written freely (1193), who-gets-to-say-stop (1194) and
  who-makes-the-promise (1196) with the argument fixed, and
  self-without-a-sovereign (1197) and character-that-changed-parties (1198)
  with the given version first. Looking for cases before the writing has not
  been tried yet.
- The other drafts of pull request 1177 stay as they are until the owner
  says which to redraft.
- Citations stay checkable, but a reader of the text alone no longer sees
  which steps the record only proposes. The notes say so, and the
  fact-check reads them.
