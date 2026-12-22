---
status: Proposed
title: "A reading can object to a claim of the record's own"
version: 1
tags:
- record
- mechanism
date: '2026-12-22'
summary: >-
  At the owner's word of 2026-12-22, on "Nothing lets a THEORY oppose a
  claim": "we should probably fix that ASAP". `objects_to`, which ran only
  between claims, now also runs from a reading (THEORY) to a claim the
  work's own finding tells against: the converse of `corroborates`. The
  `dialectic` view reads it unchanged, since it gathers every inbound
  `objects_to`. Where a reader of the claim must not miss the objection,
  the claim's body states it too, in the same contribution. First use:
  [THEORY-1471](../theory.d/THEORY-1471.md), the pooled cash-transfer trials, objects to [CLAIM-603](../claims.d/CLAIM-603.md).
---
<!-- pattern-ok-file: retired-citations CLAIM-603 — Proposed; the claim the relation was first fired on -->

# ADR-tmpobjth: A reading can object to a claim of the record's own

## Context

A reading can tell for a claim of the record's own, through `corroborates` (608 THEORYs carry it), or mark the edge of its scope, through `bounds` (98, [ADR-094](ADR-094.md)). It could not tell against one. The record can hold a reading false: a claim `denies` a THEORY ([ADR-175](ADR-175.md)). But the converse direction had no edge, where a work's finding is evidence against what the record claims.

So an objection from the literature lived only in prose. It sat in a NOTE's bullet, a THEORY's "What this does not say", or a dated note on the claim. A claim with only `corroborates` among its in-links looked unopposed, whatever its readings said ([LU-DP-015](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-15)). A crude count of the NOTEs' bearing bullets finds about as many that object or qualify as that support.

The owner, on 2026-12-22: a verdict on the evidence "should probably be mostly carried by a relation, but I could see this potentially meriting adding content to the target in certain circumstances e.g. a particularly damaging objection should probably be on the CLAIM object itself to be sure people who read that claim are aware of the objection."

## Decision

1. **`objects_to` runs from THEORY to CLAIM as well as between claims.** From a reading it names a claim of the record's own that the work's finding tells against. It is the converse of `corroborates`. The converse `objected_by` is derived, and lists claims and readings alike.
2. **One relation, not a second name.** [ADR-175](ADR-175.md) rejected widening `objects_to` to THEORY targets because a chain walks one scheme. [ADR-176](ADR-176.md) made the `dialectic` a templated view, which gathers every inbound `objects_to` whatever its source. A reading that objects therefore joins the claim's thread with no change to the view's query.
3. **A damaging objection is also in the claim's body.** The filer writes it into the claim's own text, with the reading's code, where a reader of the claim must not miss it: where it meets the claim's `defeated_if`, or where the claim's text would mislead without it. Otherwise the relation and the reading's bullet carry it.
4. **The filing brief writes it** (file-reading v7, step 2, and the read-and-file skill). Earlier readings are not backfilled here. Objections in prose are a sweep of their own, by readers, because telling an objection from a qualification or a scope limit takes judgement.

## Fired once

[THEORY-1471](../theory.d/THEORY-1471.md) (Banerjee, Hanna, Kreindler and Olken, the pooled cash-transfer trials) now `objects_to` [CLAIM-603](../claims.d/CLAIM-603.md). Its own "What this does not say" already said the finding "bears against carrying the Samaritan's-dilemma logic of [THEORY-1480](../theory.d/THEORY-1480.md) and [CLAIM-603](../claims.d/CLAIM-603.md) ... down to" households. [CLAIM-603](../claims.d/CLAIM-603.md)'s body already states the objection, in "What the counterpoint readings show". It is the case point 3 asks for, met before this decision. The THEORY still `corroborates` [CLAIM-600](../claims.d/CLAIM-600.md): one work can tell for one claim and against another.

## Alternatives considered

- **A new relation, such as `contradicts` or `tells_against`.** Rejected for the reason the owner gave for `bears_on`: a second name for the same edge is one more to learn. `objects_to` already means "denies" between claims.
- **An ARG concluding a counter claim**, the file-reading brief's step-9 route when the conclusion a reading rejects is held by no entry. It stays for that case. It is the record's own inference, with critical questions answered. But for a work's direct finding against a claim the record already holds, it adds a claim in another's voice to carry one edge.
- **A new scheme between the NOTE and the entry.** The owner raised it on 2026-12-22. It is not decided here; this decision gives readings the missing edge either way.

## Consequences

- An objection from the literature shows on the claim's page, among "Objected to by", and in the dialectic thread.
- The status review can find a claim's opposing readings by relation, not by reading prose.
- The many objections already written in prose stay without edges until a sweep reaches them.
