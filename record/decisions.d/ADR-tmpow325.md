---
status: Proposed
title: "The dialectic is a templated view, not a chain"
version: 1
tags:
- record
- mechanism
date: '2026-12-05'
summary: >-
  At the owner's word of 2026-12-05, on luria's rule that a chain walks one
  scheme: "maybe we should swap out our chain invocations for templated
  views that support richer queries." The `dialectic` chain becomes a view,
  `record/views.d/dialectic.md.j2`, which reads a claim's replies across
  schemes directly: claims that object to it, that undercut an argument
  concluding it (through the ARG), and that deny a reading it rests on or
  is corroborated by (through the THEORY), plus a section listing each
  reading the record denies. The patterns that fed those steps into the
  chain (`undercuts_support_of`, and [ADR-tmpbbq8x](ADR-tmpbbq8x.md)'s `denies_ground_of` and
  `denies_corroboration_of`) are retired. The other chains stay chains:
  `argument`, `lineage` and `theory` declare an `invariant`, the
  line-crossing check, which only a chain can state. Rejected: swapping
  every chain, which would drop those checks; and keeping the dialectic a
  chain fed by a pattern per cross-scheme step.
---

# ADR-tmpow325: The dialectic is a templated view, not a chain

## Context

[ADR-tmpbbq8x](ADR-tmpbbq8x.md) let a claim deny a reading (`denies`, CLAIM to THEORY). luria
refused to widen `objects_to` to THEORY, because a chain walks one scheme,
so the denial reached the `dialectic` page only through two patterns that
translate "denies a reading this claim rests on" into a CLAIM-to-CLAIM step.
The undercut had needed the same workaround (`undercuts_support_of`,
[ADR-061](ADR-061.md)). Each new cross-scheme reply would need another.

The owner: "regarding chains staying within one scheme: maybe we should
swap out our chain invocations for templated views that support richer
queries."

luria's views already allow this. A Jinja template reads `inbound()` and
`outbound()` for any relation from either side, `docs()` for a scheme, and
`match()` for any path pattern, cross-scheme and variable-length included.
The line, work and backlog pages are views of this kind.

## Decision

`docs/dialectic.md` is rendered from `record/views.d/dialectic.md.j2`.

- A claim's replies are the claims that `objects_to` it; that `undercuts`
  an ARG which `concludes` it, noted "through" the ARG; and that `denies` a
  THEORY it `grounds` on or is `corroborated_by`, noted with the reading.
- Each thread starts from a claim that draws a reply and replies to nothing
  itself. A claim is expanded once; a later appearance names it and points
  back. Replies that form a circle with no first claim are listed in their
  own section.
- A closing section lists each reading the record denies, with the claims
  denying it and the claims it grounds or corroborates.

`chains.dialectic` is removed, and with it the patterns that only fed it:
`undercuts_support_of`, `denies_ground_of` and `denies_corroboration_of`.

The chains that declare an `invariant` stay chains: `argument` (line),
`lineage` and `theory` (tags). The invariant is a check, not a rendering:
it reports a run of the chain whose members share no value, which is how a
line set aside is seen to reach into one still standing ([ADR-032](ADR-032.md)). luria
states it only for a chain. `revisions` and `term-revisions` stay as well:
each walks one scheme by nature and gains nothing from a view.

## Alternatives considered

- **Swap every chain for a view.** It is what the owner's word suggests,
  taken whole. It would lose the `invariant` checks and the
  `broken-chains` lint, which no view states. A richer reading beside one
  of those chains can be added as a view next to it.
- **Keep the dialectic a chain, with a pattern for each cross-scheme
  reply.** Workable, as [ADR-tmpbbq8x](ADR-tmpbbq8x.md) showed, but each new kind of reply
  costs a pattern, and the pattern hides the reading or argument a reply
  went through unless the chain renderer names it.
- **Ask luria to let a chain cross schemes.** A change to luria's model of
  a chain as a sequence within one scheme, for one page the views already
  serve.

## Consequences

A rendering of the page from this branch, set beside the chain's page on
staging, keeps every claim and every reply the chain showed. It adds the
denial filed under [ADR-tmpbbq8x](ADR-tmpbbq8x.md), and it shows both sides of four mutual
objections ([CLAIM-866](../claims.d/CLAIM-866.md) and [CLAIM-867](../claims.d/CLAIM-867.md), [CLAIM-870](../claims.d/CLAIM-870.md) and [CLAIM-871](../claims.d/CLAIM-871.md), [CLAIM-873](../claims.d/CLAIM-873.md)
and [CLAIM-874](../claims.d/CLAIM-874.md), [CLAIM-876](../claims.d/CLAIM-876.md) and [CLAIM-877](../claims.d/CLAIM-877.md)), which the chain drew only one way.
Rendering takes about seven seconds.

The page is now a template the record maintains, so its layout is the
record's to keep working, and a new kind of reply is a line in it rather
than a pattern and a chain entry. A view declares no invariant, which the
dialectic never did.

<!-- inactive-ok-file: ADR-tmpbbq8x — Proposed; the decision whose patterns this retires -->
