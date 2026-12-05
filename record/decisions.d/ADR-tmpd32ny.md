---
status: Proposed
title: "A lead's tier is its urgency, and its priority is a number that orders the backlog"
version: 1
tags:
- record
date: '2026-12-05'
summary: >-
  At the owner's request of 2026-12-05, a LEAD's coarse tier (high, medium,
  low), called `priority` since ADR-111, is renamed `urgency`, with its
  vocabulary `lead-urgencies`. `priority` becomes a whole number from 0 to
  100, lower sooner, read as 50 when unset, which orders the backlog within
  and across tiers. The backlog is generated: a page per lead method
  (reading, empirical, formal and the rest) listing the Open leads by
  priority, then urgency, then code, and a front page with the ten most
  pressing of each. The number is declared, typed and checked once luria
  supports typed fields (luria's pull request 422); until then the views
  read an unset priority as 50 and no lead carries one. Rejected: keeping
  the tiers alone, a second numeric field beside `priority`, and higher
  meaning sooner. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: ADR-111 — the decision that added the tier this renames -->

# ADR-tmpd32ny: A lead's tier is its urgency, and its priority is a number that orders the backlog

## Context

ADR-111 gave each LEAD an optional `priority`: high, medium or low, for
triage. By 2026-12-05, 289 leads carried one, most of them medium, and
the backlog had no order finer than the tier. The owner asked, on
2026-12-05, for a numeric priority with a fixed default, so that views can
list the most pressing leads of each kind: experiments, readings and the
rest. A's research audit of 2026-12-04 had just proposed a P0 to P2
shortlist over held leads, which the tiers could not express: its one
experimental P0, LEAD-252, carries no priority at all.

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
- **The number is typed once luria can type it.** Luria's fields had no
  numeric type: a vocabulary's values are names, and a plain field has no
  default and reads 0 as absent. Luria's pull request 422 adds `type:
  integer` with `min`, `max` and `default`. When it is released, this
  record declares `priority` with `type: integer`, `min: 0`, `max: 100`
  and `default: 50`, and bumps its pin. Until then `priority` is
  undeclared, no lead sets it, and the views read its absence as 50.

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
  nobody chose.

## Consequences

- Every lead that had `priority:` now has `urgency:`, and the record
  description lists `urgency` where `priority` was. Prose in earlier
  entries that speaks of a lead's priority, ADR-111's included, means the
  tier; it is not rewritten.
- A brief or skill that sets a lead's tier writes `urgency:`. None of the
  current briefs or skills sets one.
- Setting a lead's `priority` waits for luria with typed fields to be
  pinned, since an undeclared field with no type cannot be checked.
- The backlog pages are views and are never edited.
