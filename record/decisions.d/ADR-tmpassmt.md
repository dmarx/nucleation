---
status: Proposed
title: 'A reading names the entries it bears on in its NOTE''s `bears_on`, and the entry it bears on is not written to'
version: 4
tags:
- record
- schema
date: '2026-12-22'
history:
- version: 4
  date: '2026-12-22'
  note: >-
    Point 5 is replaced, and a point 6 added, at the owner's word of
    2026-12-22: "If the entry owes a change, we should just make the
    change instead of documenting that it is owed beneath the content
    that owes it", and of "that it was checked": "this is information
    that should stay local to the agent performing the reading and
    doesn't need to be logged on the record." Point 5 had a reading that
    showed an entry's text should change write a dated note saying so.
- version: 3
  date: '2026-12-22'
  note: >-
    The field is `bears_on`, extended to NOTE, not a relation of its own.
    The owner, on 2026-12-22: "rather than adding a new relation kind here,
    it would make more sense to just extend the bears_on relation ... if
    the issue with bears_on is that it's too ambiguous, I don't think
    'assesses' solves that." The 1,857 NOTEs' `assesses` became
    `bears_on`; the script is note_bearings.py. Former title: "A reading
    names what it assesses in a relation on its NOTE, and the assessed
    entry is not written to".
- version: 2
  date: '2026-12-22'
  note: >-
    The copied note stops now, not when dmarx/mantle#46 ships. The owner,
    on 2026-12-22: "let's just change the briefs now and let mantle catch
    up later". The converse `assessed_in` already lists the readings on
    the entry; mantle#46 adds the bullet beside each, which is better but
    not needed. Point 5 is decided: a reading that shows an entry's text
    should change still gets a dated note saying what and why.
summary: >-
  A NOTE's `bears_on` names each entry its "Bearing on the record" leads a
  bullet with; `bears_on`, which reached only questions, now reaches every
  scheme a reading weighs itself against from a NOTE. The entry's list of
  the readings that bear on it is the derived converse, `bearing`, and
  what each reading found is that bullet's text. The filing briefs stop
  writing a dated note on each such entry. Where the reading shows the
  entry's text should change, the filer makes the change, or files a LEAD
  where it is the owner's call; a bearing of "none" gets no bullet.
  dmarx/mantle#46 asks for
  the bullet beside each reading on the entry's page. The owner, on
  2026-12-22: "we should push this up into a relation field on the
  NOTEs", "let's just change the briefs now and let mantle catch up
  later", and "just extend the bears_on relation".
---
<!-- pattern-ok-file: retired-citations ADR-200 — Proposed; the decision on upkeep this one extends -->

# ADR-tmpassmt: A reading names the entries it bears on in its NOTE's `bears_on`, and the entry it bears on is not written to

## Context

The `file-reading` brief's step 4, and the `read-and-file` skill, have a dated note written "on every entry the reading bears on". The NOTE's own "Bearing on the record" section already says the same, entry by entry, usually at greater length. So every bearing is written twice, by two writers ([DP-002](../../docs/design-principles.md#dp-2)), and the second copy is a projection kept by hand ([DP-003](../../docs/design-principles.md#dp-3)).

The record has 6,670 dated notes, and about 2,250 of them are these copies. They drift. The note-by-note pass on [CLAIM-478](../claims.d/CLAIM-478.md) (dmarx/nucleation#1144) found:
- [CLAIM-478](../claims.d/CLAIM-478.md)'s notes name about 30 readings, but 51 NOTEs assess it;
- three readings had said the claim's text should change, and the claim never learned of it.

Most bearing sections already have the shape a relation needs. Each bullet leads, in bold, with the code of the entry it is about.

## Decision

1. **`bears_on` reaches from NOTE** to CLAIM, QUESTION, THEORY, TERM, CASE, ARG, SYNTHESIS, DISTINCTION, LEAD and ADR. Its derived converse is `bearing` ("Bearing on it"). From the other schemes it still reaches questions only.
   - From a NOTE it names each entry that a top-level bullet of the bearing section leads with.
   - It says that the reading weighed itself against the entry, not what it found. A bullet that says "none" still counts. What the reading found stays in the bullet's text.
   - LIT and NOTE codes in a lead are the works the bearing is read through, and are not named.
2. **Backfilled mechanically** by `scratch/tools/note_bearings.py write`: 7,533 edges from 1,857 of the 2,600 NOTEs. The script reads the structure the filers chose (the bold lead of each bullet) and makes no judgement.
3. **Kept in step by CI.** docs-check runs `note_bearings.py check`, which fails, naming them, on bearings the field lacks. `write` fills them. A NOTE filed by a brief lists the field itself.
4. **The copied note stops now.** The entry already lists its readings through `bearing`, the converse luria derives and the site renders among the entry's in-links. dmarx/mantle#46 asks for the page to group in-links by relation and to show each reading's own bullet beside it. That improves the page, but nothing waits on it.
   - The existing copies become candidates for removal under [ADR-200](ADR-200.md)'s point 4. Each is removed only where the reading's bullet carries what the copy says.
5. **A change the entry owes is made, not noted.** Where a reading shows an entry's own text should change, the filer changes it, in the same contribution, with a version and a history item naming the reading. Where the change is the owner's call, the filer files a LEAD that `advances` the entry. No dated note records that a change is owed.
6. **"None" is not a bearing.** That a work was checked against an entry and bears on it not at all stays in the reader's report and the curation entry. It gets no bullet in the NOTE and so no `bears_on` edge. Existing "none" bullets are left for a later sweep.

## Alternatives considered

- **A relation of its own, `assesses`** (version 1 and 2). It was chosen because `bears_on` from a claim means "bears on this question without answering it" ([ADR-060](ADR-060.md), [ADR-092](ADR-092.md)), and many bullets say "none". But "assesses" is no less ambiguous: it, too, says only that the reading weighed itself against the entry, and leaves what it found to the bullet. A second name for the same edge would make readers and tools learn two. Rejected at the owner's turn.
- **A relation per kind of verdict** (supports, qualifies, objects, parallels, none), as THEORY has `corroborates`, `bounds` and `objects_to`. That would be more useful, but the kind is a judgement on each of 7,533 bullets, and only a person or a careful worker can make it. The bulk sweep of 2026-12-21 showed what sorting by script costs. Kinds can be added later on top of this field, which is structure only.
- **Make the relation luria's own**, derived from a section's bullet leads. That might be right for luria's users generally, but this record has one such section. The script and a CI step are enough until another record needs the same.

## Consequences

- Every entry gains a derived list of the readings that assess it, including the 43 [CLAIM-478](../claims.d/CLAIM-478.md) never named.
- New readings stop adding copied notes. The about 2,250 already written stay until a document-by-document pass takes them off.
- Until dmarx/mantle#46 ships, a reader of the entry sees which readings assess it, but must open each reading for its verdict.
- A reading that writes no bearing section, or writes bullets with no bold lead, assesses nothing. 743 NOTEs have no such bullets. The `check` cannot see them.
