---
status: Proposed
title: 'An expected reading may be built on, and its Proposed standing carries to what rests on it'
version: 1
tags:
- record
date: '2026-12-02'
summary: >-
  An expected reading, a THEORY filed from the assistant's prior knowledge
  of a work the record has not read (at the owner's directions of
  2026-11-26 and 2026-12-02), is a dependency like any Proposed reading:
  the record's claims may name it in `grounds`, cases and terms may draw on
  it, and what rests on it carries its Proposed standing. Its Proposed
  status is the disclaimer, and a dependence on it marks the work as one
  to read sooner. Rejected: the convention that an expected reading
  "grounds nothing until" read, which left the ideas mined from a work
  unusable and hid which unread works the argument leans on. The owner's
  decision, in the owner's words; adopting it as written is the owner's
  call.
---
<!-- inactive-ok-file: THEORY-2312 — Proposed; the expected reading whose wording carried the rejected convention -->

# ADR-tmpfw3p8: An expected reading may be built on, and its Proposed standing carries to what rests on it

## Context

On 2026-11-26 the owner directed that works registered Deferred could
still carry "the theories we expect to draw from them". The first such
THEORYs ([THEORY-2312](../theory.d/THEORY-2312.md) and its batch) said each "grounds nothing until"
the work is read. That clause was the assistant's, not the owner's, and
the brief `expected-readings` v1 copied it into 44 more on 2026-12-02.
Reading the result, the owner said:

> the point of mining for ideas like this is to build off of them.
> Allowing prospective theories to become dependencies strengthens
> downstream theory as well as helping to identify future readings to
> prioritize. The THEORY's "Proposed" status should be sufficient
> disclaimer that the idea is not strongly supported and downstream
> dependents will necessarily carry that weakness along as well.

## Decision

- An expected reading is a THEORY like any other Proposed one. A claim may
  name it in `grounds`, a case or term in `draws_on`, and a reading in
  `presupposes`. Its status is Proposed until the work is read and a
  reading confirms its `promote_when`.
- What rests on it carries its standing: a claim grounded on an expected
  reading is no better supported than that reading, and the record's
  chains show it.
- A dependence on an expected reading is a reason to read the work: the
  works whose expected readings carry most of the argument are the ones to
  read first.
- An expected reading still says what it is: filed from prior knowledge,
  unverified until read, nothing quoted.

## Alternatives considered

- **Expected readings ground nothing until read** (the convention of
  2026-11-26 to 2026-12-02). It kept unverified accounts out of the
  argument, at the cost of making the ideas mined from a work inert and
  hiding which unread works the argument would lean on. Rejected by the
  owner.
- **A separate status for expected readings.** Proposed already says the
  record does not yet believe the account; a new status would add a word
  without adding a distinction the chains need.

## Consequences

- First application, in the same pull request: the "grounds nothing"
  clause is replaced in all 55 expected readings (the 44 of 2026-12-02 and
  the 11 of 2026-11-26); seven claims filed from the exchange
  "Philosophical Discourse on Care Transfer" name expected readings in
  `grounds` ([CLAIM-tmpvayd6](../claims.d/CLAIM-tmpvayd6.md), [CLAIM-tmpxrinu](../claims.d/CLAIM-tmpxrinu.md), [CLAIM-tmpdoodk](../claims.d/CLAIM-tmpdoodk.md), [CLAIM-tmpkb1yi](../claims.d/CLAIM-tmpkb1yi.md),
  [CLAIM-tmpeb2tg](../claims.d/CLAIM-tmpeb2tg.md), [CLAIM-tmpr75ah](../claims.d/CLAIM-tmpr75ah.md), [CLAIM-tmpxq83q](../claims.d/CLAIM-tmpxq83q.md)), and [CASE-tmprgul5](../cases.d/CASE-tmprgul5.md) draws
  on one; the brief `expected-readings` is v2.
- A reading review can rank Deferred works by how much rests on their
  expected readings.
- Relations to held entries: at the owner's further direction the same
  day ("go ahead and add any relations that are merited. don't remove
  existing relations"), the expected readings now corroborate the held
  claims they bear on ([CLAIM-678](../claims.d/CLAIM-678.md), [CLAIM-681](../claims.d/CLAIM-681.md), [CLAIM-682](../claims.d/CLAIM-682.md), [CLAIM-722](../claims.d/CLAIM-722.md),
  [CLAIM-727](../claims.d/CLAIM-727.md), [CLAIM-739](../claims.d/CLAIM-739.md), [CLAIM-743](../claims.d/CLAIM-743.md), [CLAIM-1198](../claims.d/CLAIM-1198.md)), [THEORY-1844](../theory.d/THEORY-1844.md) extends the
  Braverman reading, and the exchange's new claims and cases complement or
  illustrate the held entries their prose already named. No relation was
  removed.
