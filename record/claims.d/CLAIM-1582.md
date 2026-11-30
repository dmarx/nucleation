---
number: 1582
status: Active
formerly:
- CLAIM-tmpt7fwq
title: Integration is assembly, not co-location
statement: >-
  Assembling ideas into a cohesive whole is different from restating them
  in the same span of text, and the record's syntheses mostly do the
  second: they are a shortcut reading of "tie it all together", which
  takes putting the components side by side for showing how they hold
  together
version: 2
history:
- version: 2
  date: '2026-11-30'
  note: >-
    Promoted to Active at the status review the owner's go of 2026-11-30
    ("otherwise, go"), answering the assistant's recommendations of that
    day (ADR-057). It is the owner's own thesis (criterion 4); it has no
    premise and no objection; nothing on the record meets its defeated_if,
    and the owner acted on it by closing dmarx/nucleation#891 for a
    broader rework of the syntheses.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that the syntheses' bodies already say, for their components,
  what each takes from or supplies to the others, so that they assemble
  and do not only co-locate; or a showing that putting the components
  side by side is all that an account of a scope can do without adding
  to it, so that the distinction asks for something a synthesis may not
  give.
tags:
- epistemology
- design-rationale
date: '2026-11-29'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  The owner's, 2026-11-29 (this session, dialectic regime), on the
  record's syntheses: "there's a difference between assembling a bunch of
  ideas into a cohesive whole, and restating them in the same span of
  text. the current shape of the documents is an example of a "shortcut"
  -esque misunderstanding of what "tie it all together" means." Filed in
  the owner's voice. It is the diagnosis behind the pilot of ADR-tmpgf3fk
  in its own pull request.
---
<!-- inactive-ok-file: CLAIM-1581 — Proposed or new; the assistant's test for the distinction -->

# CLAIM-1582: Integration is assembly, not co-location

## The claim

The owner's words, above. Two things can be done with a scope's
components:

- **Co-location.** Restate each component in turn, in one document. The
  reader gets every piece and has to do the assembling.
- **Assembly.** Show how the pieces hold together: which supplies a
  premise to which, where two pull against each other and how the whole
  holds them, and what the whole would lose without each.

The syntheses mostly do the first. A typical paragraph names a dozen
components, each with its voice and status. The owner calls this a
"shortcut": it produces something with the outward form of an
integration, all the parts in one place, without doing the integrating.
That is the same structure as the record's other shortcut cases, where a
measure that can be met without the capability it was meant to track is
met that way.

## Against the record's rules for syntheses

The record's rules already say a synthesis is "an integration, not an
inventory" ([ADR-151](../decisions.d/ADR-151.md)). Its audit calls a synthesis that adds only labels
a "recap" ([ADR-075](../decisions.d/ADR-075.md)). This claim says why the rule has not been met: an
inventory written as prose passes for an integration. The assistant's
[CLAIM-1581](CLAIM-1581.md) proposes a test that tells the two apart.
