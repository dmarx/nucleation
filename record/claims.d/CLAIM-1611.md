---
number: 1611
status: Proposed
formerly:
- CLAIM-tmpyignp
title: "No memory schema is right for every user: the right one follows the user's demands and evolves with them"
statement: >-
  In steering an individual LLM, no perfect schema for memory exists: the
  structure fit for persisting information follows from the demands of the
  person using the system, and should evolve with that person's needs as
  they engage with the system and with the system's own evolving
  capabilities and constraints; so a memory organized by an ontology that
  evolved under the pressures of solving someone else's problem is likely
  inadequate
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A memory schema fixed in advance, without reference to its user, shown to
  do as well as schemas developed with each user, in the resources spent
  reconstructing missing distinctions and in the acceptable responses
  reached, across users whose demands differ and develop over time; or a
  showing that users' requirements on what memory must distinguish do not
  change through their use of the system, so that a schema customized once
  at the start never goes stale. A lossless archive that keeps every
  distinction does not defeat it, since the thesis is about the operational
  organization of memory under resource bounds, not about storage.
tags:
- design-rationale
- epistemology
- databases
date: '2026-12-02'
line:
- record-as-apparatus
- learning-and-inquiry
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-535
- CLAIM-475
bears_on:
- QUESTION-458
summary: >-
  The owner's, U21 of the exchange "Propose Executive Summaries" (ChatGPT,
  2026-11-30), filed in the owner's voice. The owner gives it as part of
  the motivation underlying luria. A41 and A43 §9 develop it with
  [CLAIM-535](CLAIM-535.md) and [CLAIM-475](CLAIM-475.md); the route is [ARG-278](../arguments.d/ARG-278.md). The record held that
  governed schema change pays where categories fail ([CLAIM-667](CLAIM-667.md), Proposed)
  and that no coarse-graining is normatively adequate per se ([CLAIM-348](CLAIM-348.md)),
  but not that no memory schema is task-independently right.
---
<!-- inactive-ok-file: CLAIM-667 — Proposed; the held neighbour on governed schema change -->

# CLAIM-1611: No memory schema is right for every user: the right one follows the user's demands and evolves with them

## The claim

The owner, U21, quoting A39's "An inadequate representational grammar can
obstruct the effective realization of standing" ([CLAIM-1605](CLAIM-1605.md)):

> at the level of steering an individual LLM: this manifests as the likely
> inadequacy of adopting a memory structured around an ontology that was
> evolved under the pressures of solving someone else's problem. part of
> the motivation underlying luria is a fundamental argument that a
> "perfect schema for memory" does not exist and the appropriate structure
> for persisting information is necessarily a consequence of the demands of
> the person using the system and it should be expected to evolve with the
> needs of the person as they engage with the system and its evolving
> capabilities and constraints over time.

Four parts:

1. **Scale.** The point holds at the level of one person steering one LLM,
   not only for institutions.
2. **Inherited ontology.** A memory ontology evolved for someone else's
   problem is likely inadequate for this one.
3. **No perfect schema.** The right structure is a consequence of the
   user's demands, so there is no schema right independently of them.
4. **Co-evolution.** The structure should change as the user's needs
   change, and as the system's capabilities and constraints change: a
   schema customized once, at the start, goes stale.

## How A developed it

A41 §1 reads a schema as stored inquiry: "A memory schema is itself an
accumulated product of inquiry. Adopting someone else's schema means
inheriting some of the organizational consequences of their inquiry",
which applies [CLAIM-475](CLAIM-475.md)'s "a stabilized specification is past inquiry
stored so that later questions become cheaper to ask", and can make other
questions harder.

A41 §2 applies [CLAIM-535](CLAIM-535.md)'s criterion to a schema M over histories: an
acceptable policy working through M exists only if, for each class M(h),
the acceptable responses of the histories it merges intersect. A user
whose requirements differ can need distinctions the schema merges, and
[CLAIM-535](CLAIM-535.md)'s policy-relativity bullet shows that even for one fixed problem
the coarsest sufficient partitions can be several and incomparable.

A41 qualifies the strong reading, and the claim is filed in the qualified
form: "A sufficiently rich, lossless representation could retain all the
distinctions required by a declared collection of tasks. The problem is
that retention alone does not establish that those distinctions are
accessible, operationalized or economically available to subsequent
inquiry." And: "We should not claim to have proved the impossibility of
every universal representation. What we have established is a compelling
argument against a task-independent notion of the *optimal operational
organization* of memory." The thesis is about the operational
organization of memory under resource bounds, not about what can be
stored.

A41 §4 carries part 4: "The user may not yet know which distinctions their
future activities will require", so "the problem cannot necessarily be
solved by allowing the user to customize their schema once, at
initialization."

## What its premises do and do not say

- **[CLAIM-535](CLAIM-535.md) does not speak of memory.** Its own "What it does not say"
  excludes "Anything about memory, the cost of observing, or limits on
  action". The criterion carries over to a schema read as an observation
  map; the resource-bounded part (retention is not accessibility) does
  not, and rests on [CLAIM-475](CLAIM-475.md) and [CLAIM-761](CLAIM-761.md) and on A41's argument. The
  dated note of 2026-12-02 on [CLAIM-535](CLAIM-535.md) records the stretch.
- **Cross-user incomparability is shown by example only.** A41's figure
  (one user needs {A, B} | {C, D}, another {A, C} | {B, D}) is a
  construction of the kind [CLAIM-535](CLAIM-535.md) licenses, not a result the record
  holds.
- **Neighbours that corroborate without being premises.** [CLAIM-348](CLAIM-348.md) holds
  the normative counterpart: no coarse-graining "may be treated as
  generally normatively adequate solely because it preserves
  organizational stability, predictive accuracy, or aggregate
  performance". [CLAIM-667](CLAIM-667.md) (Proposed) proposes that governed schema change
  helps where inherited categories fail, and designs the comparison that
  would test part 4. Neither is needed for the claim to stand.

## Luria's motivation

The owner states part 3 as "part of the motivation underlying luria". That
is a statement of design intent, not a finding about luria's performance.
It answers in part [QUESTION-458](../questions.d/QUESTION-458.md)'s question of what distinguishes luria from
ontology and metamodel evolution: the owner's reason for coupling schema
change to governance is that no schema can be fixed in advance. The note of
2026-12-02 on [QUESTION-458](../questions.d/QUESTION-458.md) records it.
