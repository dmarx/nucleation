---
status: Active
title: "A lead's tier is its urgency, and its priority is a number that orders the backlog"
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Adopted by the owner on 2026-12-05 ("adopt all four ADRs"), answering
    the choices listed on the promotion pull request after its batch
    merged into staging. Status Proposed → Active.
tags:
- record
date: '2026-12-05'
summary: >-
  At the owner's request of 2026-12-05, a LEAD's coarse tier (high, medium,
  low), called `priority` since [ADR-111](ADR-111.md), is renamed `urgency`, with its
  vocabulary `lead-urgencies`. `priority` becomes a whole number from 0 to
  100, lower sooner, read as 50 when unset, which orders the backlog within
  and across tiers. The backlog is generated: a page per lead method
  (reading, empirical, formal and the rest) listing the Open leads by
  priority, then urgency, then code, and a front page with the ten most
  pressing of each. The number is declared with luria 1.17's typed fields
  (`type: integer`, 0 to 100, default 50) and checked by the lint. Its
  first values are seeded from A's research shortlist of 2026-12-04, at
  the owner's word: P0 10, P1 25, P2 40, and 5 more for a lead that serves
  an entry A named rather than being named itself. Rejected: keeping
  the tiers alone, a second numeric field beside `priority`, and higher
  meaning sooner. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

# ADR-tmpd32ny: A lead's tier is its urgency, and its priority is a number that orders the backlog

## Context

[ADR-111](ADR-111.md) gave each LEAD an optional `priority`: high, medium or low, for
triage. By 2026-12-05, 289 leads carried one, most of them medium, and
the backlog had no order finer than the tier. The owner asked, on
2026-12-05, for a numeric priority with a fixed default, so that views can
list the most pressing leads of each kind: experiments, readings and the
rest. A's research audit of 2026-12-04 had just proposed a P0 to P2
shortlist over held leads, which the tiers could not express: its one
experimental P0, [LEAD-252](../leads.d/LEAD-252.md), carries no priority at all.

Leads already carry `tags` from the closed `topics` vocabulary, required,
and a `method` from `lead-methods`, which is the kind of work a view
groups by. Neither needed adding.

## Decision

- **The tier is `urgency`.** The field `priority` (vocabulary
  `lead-priorities`) is renamed `urgency` (vocabulary `lead-urgencies`),
  with the same terms and blurbs, in `luria.yaml` and on every lead. The
  owner chose the names: the number takes `priority`, the word for what
  orders the work, and the tier keeps its meaning under a new name.
- **`priority` is a whole number from 0 to 100, lower sooner, 50 when
  unset.** Lower sooner follows A's P0, P1 and P2. The range leaves room
  to slot a lead between two others without renumbering. Nobody has to
  set it: an unset lead sits at 50, and its urgency orders it among the
  others there.
- **The backlog is a view.** `backlog` renders one page per term of
  `lead-methods` (`docs/backlog/<method>.md`): the Open leads of that
  method, ordered by priority, then urgency (high, medium, low, none),
  then code. `backlog-index` renders `docs/backlog/README.md`, the ten most
  pressing of each method. A lead with two methods appears on both pages.
- **The number is typed.** Luria's fields had no numeric type: a
  vocabulary's values are names, and a plain field had no default and read
  0 as absent. Luria's pull request 422 added `type: integer` with `min`,
  `max` and `default`, released in luria 1.17.0. This record pins 1.17.0
  and declares `priority` with `type: integer`, `min: 0`, `max: 100` and
  `default: 50`, so a value outside the range, or not a whole number, is a
  lint finding, and an unset lead reads as 50 in the views.
- **The first values come from A's shortlist.** At the owner's word of
  2026-12-05 ("seed the priorities from A's shortlist"), the leads of A's
  research audit of 2026-12-04 are seeded: a lead A names at P0 gets 10,
  at P1 25, at P2 40; a lead that advances an entry A names, without being
  named itself, gets 5 more (15, 30, 45). A lead reached both ways takes
  the sooner value. [LEAD-249](../leads.d/LEAD-249.md) is counted as named: it is the second
  realizer A's P1 item asks for, though A cites [CASE-325](../cases.d/CASE-325.md) and [CLAIM-890](../claims.d/CLAIM-890.md)
  rather than the lead.

  | lead | value | why |
  |---|---|---|
  | [LEAD-252](../leads.d/LEAD-252.md) | 10 | named at P0, independent formal recomputation |
  | [LEAD-193](../leads.d/LEAD-193.md) | 15 | advances [CLAIM-470](../claims.d/CLAIM-470.md), P0 |
  | [LEAD-140](../leads.d/LEAD-140.md) | 15 | advances [QUESTION-388](../questions.d/QUESTION-388.md), P0 |
  | [LEAD-249](../leads.d/LEAD-249.md) | 25 | the second realizer of A's P1 item |
  | [LEAD-206](../leads.d/LEAD-206.md) | 25 | named at P1, independent census coding |
  | [LEAD-085](../leads.d/LEAD-085.md) | 25 | named at P1, governed schema comparison |
  | [LEAD-312](../leads.d/LEAD-312.md) | 25 | named at P1, owner capability trajectories |
  | [LEAD-343](../leads.d/LEAD-343.md) | 30 | named at P2, and advances [QUESTION-568](../questions.d/QUESTION-568.md), P1 |
  | [LEAD-077](../leads.d/LEAD-077.md) | 30 | advances [CLAIM-467](../claims.d/CLAIM-467.md), P1 |
  | [LEAD-tmp4yyu5](../leads.d/LEAD-tmp4yyu5.md) | 30 | advances [CLAIM-467](../claims.d/CLAIM-467.md), P1 |

  Seven items have no lead: [ARG-278](../arguments.d/ARG-278.md) (P0), [QUESTION-538](../questions.d/QUESTION-538.md) (P0), [QUESTION-566](../questions.d/QUESTION-566.md),
  [CLAIM-1700](../claims.d/CLAIM-1700.md) and Appendix Q (P1), [CLAIM-1639](../claims.d/CLAIM-1639.md) (P2), and [CASE-325](../cases.d/CASE-325.md) beyond
  [LEAD-249](../leads.d/LEAD-249.md). They stay unseeded until a lead is filed for them.

## Alternatives rejected

- **Keep the tiers alone.** Three values cannot order 289 leads, and the
  shortlist that prompted this ranks leads within a tier.
- **A second numeric field beside `priority`** (`rank`, `urgency`). Offered
  to the owner, who preferred to keep `priority` for the number and rename
  the tier.
- **Higher means sooner.** It reads naturally for "urgency", which is why
  the tier took that name. The owner kept lower-is-sooner for the number,
  after P0 to P2.
- **Convert the tiers into numbers** (high 20, medium 50, low 80). The two
  fields say different things, how much a lead would move the record and
  when to do it, and a conversion would put numbers on 289 leads that
  nobody chose. Only the shortlisted leads are seeded.

## Consequences

- Every lead that had `priority:` now has `urgency:`, and the record
  description lists `urgency` where `priority` was. Prose in earlier
  entries that speaks of a lead's priority, [ADR-111](ADR-111.md)'s included, means the
  tier; it is not rewritten.
- A brief or skill that sets a lead's tier writes `urgency:`. None of the
  current briefs or skills sets one.
- Every other Open lead sits at 50 until someone sets it. Its urgency
  orders it among the rest there.
- The backlog pages are views and are never edited.
