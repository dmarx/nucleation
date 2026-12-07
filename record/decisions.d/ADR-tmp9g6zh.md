---
status: Proposed
title: "An entry's prose does not restate its status: the reason for a status goes in status_note, and a voice line names the voice without leaving adoption to the owner"
version: 1
tags:
- style
- record
date: '2026-12-07'
summary: >-
  An entry's summary and body say what it holds and whose wording it is.
  They do not say its status, why it has it, or who may change it. The
  reason for a status, where one is owed, goes in `status_note:`, which is
  written and cleared with the status. The voice line becomes "The wording
  is A's", without "adopting it is the owner's call". Amends [ADR-179](ADR-179.md)'s
  clause that a Proposed entry's summary or body says why. The owner, on
  the retrospective of 2026-12-07: "Promoting an item shouldn't
  necessitate changing prose." Tagged style.
---
<!-- inactive-ok-file: ADR-tmp0ao99 — Proposed; the promotion rule whose first review showed the cost -->

# ADR-tmp9g6zh: An entry's prose does not restate its status: the reason for a status goes in status_note, and a voice line names the voice without leaving adoption to the owner

## Context

The first promotion review under [ADR-tmp0ao99](ADR-tmp0ao99.md) promoted 709 entries on
2026-12-07. Many of them still say, in their summaries, "adopting it is
the owner's call", or give the reason they were Proposed ("Proposed: one
benchmark…", "Proposed until its promote_when is met"). Four were
corrected by hand in the change that promoted them; the rest still say
they are Proposed while their status says Active. The phrase "adopting it
is the owner's call" alone sits in 1,836 files under `record/`.

The retrospective of that day proposed sweeping promoted entries' text
after each promotion. The owner answered: "I'd prefer if we fixed this
upstream. Most of the examples here I think are text that shouldn't have
been added to those items to begin with", and "I think this is probably a
style guide thing. Promoting an item shouldn't necessitate changing
prose."

The text is there because the rules ask for it. The read-and-file skill
(steps 9 and 9a), the synthesis-review skill and the briefs
`exchange-filing` and `expected-readings` all end a filing's summary with
"adopting it is the owner's call". [ADR-179](ADR-179.md) says a Proposed entry's
"summary or body says which: what the doubt is, or which premise holds it
back". Every status-bearing scheme already has a field for that:
`status_note:`, which luria reads as the note to the status and renders
beside it.

## Decision

1. **Prose does not restate status.** An entry's summary and body say what
   it holds, what it rests on and whose wording it is. They do not say the
   entry's status, why it has that status, or who may change it.
2. **The reason for a status goes in `status_note:`.** Where a status owes
   a reason ([ADR-179](ADR-179.md)'s doubt or holding premise, a Deferred LIT's copy, a
   Rejected ARG's route), the reason is the `status_note`. It is written
   with the status and changed or cleared when the status changes. A
   status change that leaves a stale `status_note` is incomplete.
   Awaiting the owner's adoption is not a reason: it is what Proposed
   means. A Proposed entry whose only reason is that the owner has not
   adopted it carries no `status_note` and no sentence anywhere saying so
   (the owner, on this pull request: "if the only reason it's proposed is
   because the owner hasn't adopted it, that doesn't even merit
   restatement anywhere").
3. **The voice line names the voice and stops.** "The wording is A's
   (ChatGPT, at A<n> of the exchange "…")." or "The wording is the
   assistant's (Claude, in this session)." Voice is not status ([ADR-179](ADR-179.md));
   that the owner may adopt or demote an entry is what status means, and
   it needs no sentence in every entry.
4. **Dated notes are exempt.** A "Note of DATE" section is true about its
   day and may say what the entry's status was then. A history entry says
   what changed, statuses included.

On adoption, [ADR-179](ADR-179.md)'s clause "Its summary or body says which" reads "Its
`status_note` says which".

Existing prose is not swept by this decision. An entry whose summary
restates its status is corrected when it is next revised. A sweep of the
1,836 files is a change of its own, for the owner to ask for.

## Alternatives considered

- **Sweep promoted entries' text after each promotion** (the
  retrospective's recommendation 4). Treats the symptom: every promotion
  pays the cost again, and the owner preferred the upstream fix.
- **Keep the voice line whole and drop only the status reasons.** "Adopting
  it is the owner's call" is a statement about status. It is the line the
  1,836 files carry, and the one that goes stale when an entry is held.
- **Give every Proposed entry a `status_note`**, "awaiting the owner",
  where it has no other reason. Restates the status in another field; it
  says nothing a reader of the status does not already know.
- **Put the reason in a dated note instead of `status_note`.** A note is
  true about its day and is never cleared, so a reader cannot tell
  whether the reason still holds. `status_note` travels with the status.

## Consequences

The first application is this pull request:

- the read-and-file skill's steps 9a and 12 end a fill's summary with the
  voice line alone, and say the reason for Proposed goes in `status_note`;
- the synthesis-review skill's arm B does the same;
- the brief `exchange-filing` (v-next) gives the voice lines without the
  adoption clause, and puts a Proposed entry's reason in `status_note`;
- the brief `expected-readings` (v-next) does the same.

[ADR-179](ADR-179.md) is amended on adoption, as above. Linting for the phrase is
possible later, once existing prose has been corrected or swept; until
then it would only count the backlog.
