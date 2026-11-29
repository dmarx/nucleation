---
status: Proposed
title: 'Synthesis titles carry no part counts'
version: 1
tags:
- record
date: '2026-11-29'
summary: >-
  A synthesis title is an address for its scope ([ADR-148](ADR-148.md)) and carries no
  count of the parts or accounts it is over, since a count goes stale every
  time a part is added; a count, where it matters, goes in the statement,
  which is versioned. First application: the eleven line accounts whose
  titles carried a count are retitled, their statements unchanged. Piloted
  and withdrawn in the same pull request: rewriting synthesis bodies into a
  fixed five-section form. The owner kept the bodies as they are and asked
  instead for an executive summary written for a human reader, which is a
  decision of its own. Rejected: leaving counts and updating them on each
  revision.
---

# ADR-tmpgf3fk: Synthesis titles carry no part counts

## Context

[ADR-148](ADR-148.md) made titles addresses and moved each assertion to `statement:`.
When the synthesis scheme was retitled under it, line accounts took titles
of the form "<line>: N parts, <gist>". On 2026-11-28, one filing added part
syntheses to three lines. Their titles ("three accounts on valence", "five
accounts, one thesis", "six parts, no more") became false and had to be
retitled. The next filing that adds a part will do the same to whichever
line it touches. On 2026-11-29 eleven line accounts carried a count.

This pull request first piloted a wider change: synthesis bodies rewritten
into five fixed sections, the argument cut to the steps a later step needs
(the owner's diagnosis: "there's a difference between assembling a bunch
of ideas into a cohesive whole, and restating them in the same span of
text"). The owner reviewed the three samples and decided otherwise:

> "maybe instead of completely overhauling the synthesis scheme, we adopt
> your ADR … about avoiding putting numbers in titles, and then leave
> synthesis as they are since you clearly find them useful, and we'll add
> an "executive summary" object for me"

The syntheses stay the record's working accounts. The prose for a human
reader of a line goes in a new object, which is a decision of its own,
filed in a separate pull request.

## Decision

- **No counts in synthesis titles.** A title names the scope, as [ADR-148](ADR-148.md)
  says. It carries no number of parts, accounts or components, and no word
  that stands for one ("seven parts", "four accounts").
- **The count, if wanted, goes in the statement.** The statement is
  versioned, so a stale count is caught when the synthesis is revised.
- **The gist stays.** A title may keep the account's gist ("parts around
  one thesis", "sparsely linked parts"); only the count goes.
- **First application, all eleven.** The count was the only change, and
  the owner had already seen three of these titles reworded in
  dmarx/nucleation#889. So this is the whole sweep, not a pilot:
  - [SYNTHESIS-016](../syntheses.d/SYNTHESIS-016.md), -021, -031, -035 and -038;
  - [SYNTHESIS-043](../syntheses.d/SYNTHESIS-043.md), -049, -066 and -088;
  - [SYNTHESIS-095](../syntheses.d/SYNTHESIS-095.md) and -118.

  Bodies and statements are unchanged. As under [ADR-148](ADR-148.md), a retitle that
  changes no assertion takes no version bump.

## Alternatives considered

- **Keep counts and update them on each revision.** That is a
  hand-maintained projection of the `integrates` list, which [DP-002](../../docs/design-principles.md#dp-2) says
  will drift, and it did.
- **Rewrite synthesis bodies into a fixed form** (piloted here on
  [SYNTHESIS-039](../syntheses.d/SYNTHESIS-039.md), -021 and -tmpix86o, and withdrawn). It would have made
  the syntheses readable, at the cost of rewriting 127 accounts that work
  as the record's internal maps. The owner chose to keep them and add a
  separate summary for a human reader.

## Consequences

- Line-account titles stop going stale when parts are added.
- A writer revising a line account keeps the title count-free, and states
  any count in the statement.
