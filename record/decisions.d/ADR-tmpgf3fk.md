---
status: Proposed
title: 'Synthesis bodies read as one argument'
version: 1
tags:
- record
date: '2026-11-29'
summary: >-
  [ADR-148](ADR-148.md) made titles addresses and moved assertions to `statement:`, and
  this carries it to the SYNTHESIS scheme, body included. A synthesis's
  title names its scope in 30 to 50 characters, with no code, thesis or
  part count. Its statement gives the account's argument in one sentence.
  Its body has five sections in order: "In brief" (plain prose, no codes),
  "The argument" (numbered steps, each ending with the codes it uses),
  "Where it stands", "Not stated on the record", and "Also integrated"
  (components the argument does not use, so that `integrates` stays
  complete). A step stays only if a later step needs it (the deletion
  test), so the body assembles its components instead of restating them
  side by side. Status and voice are not restated in parentheses, since the
  views show them. Piloted on three syntheses before any sweep ([DP-007](../../docs/design-principles.md#dp-7)).
  Rejected: titles only, as [ADR-148](ADR-148.md) did elsewhere; generating the body
  from `integrates`; leaving the inventories.
---

# ADR-tmpgf3fk: Synthesis bodies read as one argument

## Context

[ADR-148](ADR-148.md) made titles addresses and moved each assertion to `statement:`,
and has been applied scheme by scheme. Syntheses are its hardest case:
- **Titles.** Their median title was 82 words on 2026-11-25. Several line
  accounts were then retitled with part counts ("seven parts, one
  thesis"), which go stale every time a part is added. Three had to be
  retitled for that reason on 2026-11-28.
- **Bodies.** The bodies are inventories. A typical paragraph names a
  dozen codes, each followed by its voice and status in parentheses, the
  information the generated current-account view already gives. A reader
  cannot follow the argument through them, which defeats [ADR-151](ADR-151.md)'s point
  that a synthesis is an integration, not an inventory.

The owner, on 2026-11-29: "both title and content of syntheses need to be
reworked to be useful, like we did for titles in other schemes". Asked for
a sample: "show, don't tell". And on what is wrong with the present form:
"there's a difference between assembling a bunch of ideas into a cohesive
whole, and restating them in the same span of text. the current shape of
the documents is an example of a 'shortcut'-esque misunderstanding of what
'tie it all together' means." The deletion test below is the check that
tells assembly from restatement.

## Decision

**Title.** An address for the scope, 30 to 50 characters, with no code,
no thesis and no count of parts. Examples: "Organizational affect: the
line account", or a part's topic.

**Statement.** The argument's spine, in about 50 words. It says what the
components together establish and how its moves depend on each other,
with standing in words where it matters ("proposed", "open"). It does not
list the parts. A statement that lists them is co-location in one
sentence.

**Body**, five sections in this order:

1. **In brief.** Three to six sentences of plain prose with no codes:
   what the scope asks, what the record holds, how firm it is, what is
   open.
2. **The argument.** Numbered steps, each one move in plain words ending
   with the codes it uses in parentheses. Each step says what it takes
   from an earlier step or supplies to a later one. **The deletion test:**
   a step stays only if deleting it would leave a later step without its
   footing, or if it is where earlier steps converge. A component that
   fails the test goes to "Also integrated", as a branch hanging from the
   step it uses. Where components pull against each other, the step says
   how the account holds them together, or "Where it stands" says it does
   not. Voice is named in words only where it matters to the argument.
   Status is not restated. The target is under about 600 words.
3. **Where it stands.** What is in force, what rests on proposals, what
   is contested, and which questions are open.
4. **Not stated on the record.** Each link the account needs that no
   component states ([ADR-075](ADR-075.md), [ADR-131](ADR-131.md)).
5. **Also integrated.** Every `integrates` code the argument does not
   use, grouped in a few words, so that the integration stays complete
   without cluttering the argument.

**What does not change.** What a synthesis is ([ADR-084](ADR-084.md), [ADR-151](ADR-151.md)): nothing
added, components keep their own status and voice, and `defeated_if`
states fidelity. `integrates` loses nothing. Rewriting a synthesis into
this form is a new version with a history note.

**Pilot, then sweep ([DP-007](../../docs/design-principles.md#dp-7)).** The first application is three syntheses
of different kinds, in this decision's pull request:
- [SYNTHESIS-039](../syntheses.d/SYNTHESIS-039.md), an older part account of will-organization;
- [SYNTHESIS-021](../syntheses.d/SYNTHESIS-021.md), the organizational-affect line account, over its parts;
- [SYNTHESIS-tmpix86o](../syntheses.d/SYNTHESIS-tmpix86o.md), a new part account filed on 2026-11-28.

The sweep of the other syntheses waits for the owner's review of these
three, and follows the form as the review leaves it.

## Alternatives considered

- **Titles only, as [ADR-148](ADR-148.md) did for the other schemes.** It fixes the
  stale counts but leaves the inventories, which are what the owner said
  are not useful.
- **Generate the body from `integrates`.** A generated list of
  components with their status is what the current-account view already
  is. The argument is the part only a writer can supply, and it is the
  part a synthesis exists for.
- **Status quo.** Each revision appends another inventory paragraph, and
  the syntheses grow ([SYNTHESIS-104](../syntheses.d/SYNTHESIS-104.md) is about 4,800 words) while staying
  unreadable.

## Consequences

- **Cost.** Each synthesis is rewritten by reading its components, not by
  a script: 127 syntheses, about the work of three readings each. The
  pilot measures it.
- **Fidelity is easier to check.** A step can be read against the codes
  it ends with. Under the inventory form, fidelity meant reading every
  code.
- **The skills change.** The synthesis-review skill's stage 4 and the
  read-and-file skill's step 9b describe the body. They are amended with
  the sweep, not before, so the pilot can still change the form.
