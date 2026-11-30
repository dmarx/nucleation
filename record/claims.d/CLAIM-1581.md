---
number: 1581
status: Proposed
formerly:
- CLAIM-tmpeb87d
title: A deletion test separates assembly from co-location
statement: >-
  An account assembles its components, rather than co-locating them, when
  each of its steps is needed by a later one, so that deleting the step
  leaves a later step without its footing; a co-located account passes no
  such test, since each paraphrase stands alone; and this lets a synthesis
  integrate while adding nothing, because the dependencies it exhibits are
  the components' own relations, set out in the order the argument needs
  them
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  An account that every reader would call integrated in which some step
  can be deleted without loss to any other; or one whose every step a
  later one needs, which still reads as a mere list; or a showing that
  exhibiting the components' own dependencies adds to them, so that a
  synthesis passing the test would break the rule that it adds nothing.
tags:
- epistemology
- design-rationale
date: '2026-11-29'
line:
- records-of-inquiry
- record-as-apparatus
rests_on:
- CLAIM-1582
summary: >-
  The assistant's, filling the gap in the owner's [CLAIM-1582](CLAIM-1582.md): how to
  tell assembly from co-location, and how a synthesis can integrate
  without adding anything, which the record's rule for syntheses
  requires. The test was sent to the three workers piloting ADR-tmpgf3fk
  the same day, as "if you deleted it, which later step would lose its
  footing?". The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

# CLAIM-1581: A deletion test separates assembly from co-location

## The gap

The owner's [CLAIM-1582](CLAIM-1582.md) distinguishes assembling ideas from restating
them side by side. The record's rule for syntheses says a synthesis adds
nothing to its components ([ADR-084](../decisions.d/ADR-084.md)). That raises a question: what does
assembly add, if not new content? Without an answer, "integrate" and
"add nothing" pull against each other. A writer under both rules can
satisfy them only by restating, which is the co-location the owner
names.

## The test

Take an account as a sequence of steps. It **assembles** when every step
is needed by a later one. Deleting the step leaves some later step
without the premise, the term or the case it uses. It **co-locates** when
steps can be deleted without loss to the others: each paraphrases a
component and stands on its own.

Applied to a synthesis, the test sorts its components:

- one the argument needs is a step;
- one it does not need, but which belongs to the scope, is listed apart,
  as part of the integration but not of the argument.

## How assembly adds nothing

The dependencies the test looks for are the components' own: one claim's
`rests_on`, a case's `grounds`, an objection's `objects_to`. Assembly
sets out those relations in the order the scope's argument needs them,
and says where they meet. That is new as an arrangement, and adds no
proposition. So the two rules are compatible. What a synthesis may not
do is assert a link no component states; such a link goes under "Not
stated on the record", or, if it passes [ADR-075](../decisions.d/ADR-075.md)'s routes, into a claim of
its own.

## What it does not say

Not that every scope has an argument. A scope whose components share no
relations can only be co-located. The test then shows that, and the
honest synthesis says the scope is a collection, not an argument.

## Note of 2026-11-30: what holds it back

No held entry argues from it yet, and the pilot it was written for
(dmarx/nucleation#891) closed unmerged. It is to be the acceptance check
of the synthesis rework the owner asked for on [#889](https://github.com/dmarx/nucleation/issues/889), under [DP-004](../../docs/design-principles.md#dp-4) as
widened on 2026-11-30, and is ready for a ruling once that rework applies
it.
