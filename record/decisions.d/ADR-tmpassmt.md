---
status: Proposed
title: 'A reading names what it assesses in a relation on its NOTE, and the assessed entry is not written to'
version: 1
tags:
- record
- schema
date: '2026-12-22'
summary: >-
  A NOTE's `assesses` names each entry its "Bearing on the record" leads a
  bullet with. The entry's list of the readings that assess it is the
  derived converse, `assessed_in`, and what each reading found is that
  bullet's text. The dated note the filing briefs have written on each
  assessed entry stops once the site shows the bullet on the entry's page
  (dmarx/mantle#46). Until then the briefs still write it, so that the
  page does not lose what it showed. The owner, on 2026-12-22: "we should
  push this up into a relation field on the NOTEs".
---
<!-- pattern-ok-file: retired-citations ADR-200 — Proposed; the decision on upkeep this one extends -->

# ADR-tmpassmt: A reading names what it assesses in a relation on its NOTE, and the assessed entry is not written to

## Context

The `file-reading` brief's step 4, and the `read-and-file` skill, have a dated note written "on every entry the reading bears on". The NOTE's own "Bearing on the record" section already says the same, entry by entry, usually at greater length. So every bearing is written twice, by two writers ([DP-002](../../docs/design-principles.md#dp-2)), and the second copy is a projection kept by hand ([DP-003](../../docs/design-principles.md#dp-3)).

The record has 6,670 dated notes, and about 2,250 of them are these copies. They drift. The note-by-note pass on [CLAIM-478](../claims.d/CLAIM-478.md) (dmarx/nucleation#1144) found:
- [CLAIM-478](../claims.d/CLAIM-478.md)'s notes name about 30 readings, but 51 NOTEs assess it;
- three readings had said the claim's text should change, and the claim never learned of it.

Most bearing sections already have the shape a relation needs. Each bullet leads, in bold, with the code of the entry it is about.

## Decision

1. **NOTE gets the relation `assesses`**, to CLAIM, QUESTION, THEORY, TERM, CASE, ARG, SYNTHESIS, DISTINCTION, LEAD and ADR. Its derived converse is `assessed_in`.
   - It names each entry that a top-level bullet of the bearing section leads with.
   - It says that the reading weighed itself against the entry, not what it found. A bullet that says "none" still counts. What the reading found stays in the bullet's text.
   - LIT and NOTE codes in a lead are the works the bearing is read through, and are not named.
2. **Backfilled mechanically** by `scratch/tools/note_assesses.py write`: 7,533 edges from 1,857 of the 2,600 NOTEs. The script reads the structure the filers chose (the bold lead of each bullet) and makes no judgement.
3. **Kept in step by CI.** docs-check runs `note_assesses.py check`, which fails, naming them, on bearings the field lacks. `write` fills them. A NOTE filed by a brief lists the field itself.
4. **The copied note stops when the page can replace it.** dmarx/mantle#46 asks for the entry's page to group its in-links by relation and to show, for `assesses`, the source's own bullet.
   - Until that ships, the briefs still write the dated note on the assessed entry, because without it the page would lose what it showed.
   - Once it ships, the briefs stop, and the existing copies become candidates for removal under [ADR-200](ADR-200.md)'s point 4. Each is removed only where the reading's bullet carries what the copy says.
5. **A reading that changes what an entry should say is not a copy.** Writing that change into the entry is a separate matter, and is not decided here.

## Alternatives considered

- **Extend `bears_on` to NOTE.** On CLAIM, CASE and THEORY that relation reaches QUESTIONs only, and means "bears on it without answering it" ([ADR-060](ADR-060.md), [ADR-092](ADR-092.md)). Many bearing bullets say "none", so on NOTE the name would be false for many edges.
- **A relation per kind of verdict** (supports, qualifies, objects, parallels, none), as THEORY has `corroborates`, `bounds` and `objects_to`. That would be more useful, but the kind is a judgement on each of 7,533 bullets, and only a person or a careful worker can make it. The bulk sweep of 2026-12-21 showed what sorting by script costs. Kinds can be added later on top of this field, which is structure only.
- **Make the relation luria's own**, derived from a section's bullet leads. That might be right for luria's users generally, but this record has one such section. The script and a CI step are enough until another record needs the same.

## Consequences

- Every entry gains a derived list of the readings that assess it, including the 43 [CLAIM-478](../claims.d/CLAIM-478.md) never named.
- The dated notes still come from readings until dmarx/mantle#46 ships. The decision fixes the cause, but the stock stops growing only after that.
- A reading that writes no bearing section, or writes bullets with no bold lead, assesses nothing. 743 NOTEs have no such bullets. The `check` cannot see them.
