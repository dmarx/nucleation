---
status: Active
title: 'A lead says whether an agent could carry it out alone'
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
  At the owner's request of 2026-12-05, a LEAD may carry `delegation`:
  `agent` when an LLM agent could carry it out alone, start to finish, with
  what it can reach itself (a reading of works it can lawfully fetch, a
  derivation, a simulation, a computation, coding entries the record
  holds), or `human` when a step needs a person (a copy only the owner can
  supply, an owner's ruling, a human coder or participants, work in the
  world). Unset is not yet judged. The backlog's front page lists the most
  pressing agent leads first, and each method page shows the field. First
  applied to the ten leads seeded from A's shortlist. Rejected: a boolean,
  which luria cannot type, and inferring it from `method` or `blocked_on`.
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---

# ADR-tmpgofzs: A lead says whether an agent could carry it out alone

## Context

The backlog ([ADR-tmpd32ny](ADR-tmpd32ny.md)) orders leads by when to take them up. The
owner asked, on 2026-12-05, for a flag saying whether a lead can be
"tractably completely delegatable to an LLM agent, e.g. a lead suggesting
reading deferred work, a numerical simulation". Such a lead can be handed
to a worker with the run-lead skill and come back done. Any other lead
waits on the owner at some step, and knowing which is which says what can
proceed without them.

## Decision

- **The field.** `delegation`, optional, from the closed vocabulary
  `lead-delegation`:
  - `agent`: an agent can do all of it with what it can reach itself. That
    covers reading works it can lawfully fetch, a derivation or proof, a
    simulation, a computation, and coding entries the record holds.
  - `human`: a step needs a person. That covers a copy only the owner can
    supply, an owner's ruling, a human coder or participants, and work in
    the world.

  Unset means nobody has judged it yet. It does not mean no.
- **The judgement is of the whole lead.** A lead is `agent` only if every
  step is. A lead that is mostly computation but ends with an owner's
  ruling is `human`; splitting it into two leads is the way to delegate the
  rest.
- **A lead already partly run is judged by what remains.** When nothing
  remains but the owner's choice between alternatives a run filed, a
  promotion, or closing the lead, it is `human`. When work an agent could
  do remains, it is `agent`, even if the owner will also choose among the
  results: adopting a result is not a step of the lead, and counting it
  would make every lead `human`.
- **A reading-only lead is `agent`** (the owner's review comment of
  2026-12-05: "reading-only LEADs get 'agent' delegation"). Reaching a
  lawful copy is part of the work; a worker that reaches none asks the
  owner for one, and that request does not make the lead `human`. A lead
  that also has another method is judged by that method's steps.
- **The views use it.** The backlog's front page opens with the most
  pressing Open leads marked `agent`, across methods. Each method page has
  a delegation column.
- **First application.** The ten leads seeded from A's shortlist
  ([ADR-tmpd32ny](ADR-tmpd32ny.md)) are judged from their plans:
  - [LEAD-206](../leads.d/LEAD-206.md) is `human`: it asks for a human second coder.
  - The other nine are `agent`:
    - [LEAD-252](../leads.d/LEAD-252.md), a recomputation in another session;
    - [LEAD-193](../leads.d/LEAD-193.md), [LEAD-140](../leads.d/LEAD-140.md), [LEAD-085](../leads.d/LEAD-085.md), [LEAD-077](../leads.d/LEAD-077.md) and [LEAD-tmp4yyu5](../leads.d/LEAD-tmp4yyu5.md), simulated
      or agent-run studies;
    - [LEAD-249](../leads.d/LEAD-249.md), a model of a second realizer;
    - [LEAD-312](../leads.d/LEAD-312.md), coding the census and the devlog;
    - [LEAD-343](../leads.d/LEAD-343.md), a survey of literature, so far as its works can be fetched
      lawfully.

## Alternatives rejected

- **A boolean** (`agent_delegable: true`). It is what "flag" suggests, but
  luria has no boolean type. A plain field would accept any value, and
  YAML reads `yes` and `no` as booleans in one place and as words in
  another. Two named values are checked and read the same everywhere.
- **Infer it from `method` or `blocked_on`.** A reading can need a copy
  only the owner has, and an empirical lead can be a simulation, so the
  method does not settle it. `blocked_on` records a present obstacle, not
  whether a person is needed in principle.
- **Leave the rest unjudged.** The owner asked on 2026-12-05 for the sweep
  ("file and sweep the leads"). It was done in its own pull request, by
  four workers under the brief `judge-delegation`: of the 361 Open leads,
  183 are `agent` and 178 `human`.

## Consequences

- A filer of a new lead may set `delegation`. The run-lead skill can take
  `agent` leads in order of priority.
- A lead judged `agent` that turns out to need a person is corrected to
  `human`, and the run that found out says why in the lead.
- Most leads are unjudged until a sweep, so the front page's agent table
  is short at first.
