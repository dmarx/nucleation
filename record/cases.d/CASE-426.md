---
number: 426
status: Active
formerly:
- CASE-tmphtt17
title: 'Google SRE''s cap on operational work'
statement: >-
  Google SRE's cap on operational work: operational work for SREs is capped
  at half their time, and the excess is redirected to the product
  development teams, by reassigning bugs and tickets and bringing developers
  into on-call rotations, until the load drops back, a safety valve the book
  calls an effective feedback mechanism
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: documented
kind: specimen
tags:
- software-engineering
- society-and-governance
date: '2026-11-24'
line:
- readiness
- dependence-and-domination
illustrates:
- CLAIM-1288
- CLAIM-690
- CLAIM-760
reported_in:
- LIT-3222
summary: >-
  The SRE book's Introduction ([LIT-3222](../literature.d/LIT-3222.md)), which A34 §7 and §8 of the
  exchange "Memes, Contracts, and Systemic Normativity" (ChatGPT,
  2026-11-24) read as a "constitutional constraint" protecting the
  capacity for transformation and as giving the operating team "a form of
  standing concerning the terms under which it continues to supply its
  service". The facts are the book's, checked on 2026-11-24; the readings
  are A's (ChatGPT, in the exchange "Memes, Contracts, and Systemic
  Normativity"); adopting them is the owner's call.
---

<!-- inactive-ok-file: CLAIM-713 CLAIM-731 CLAIM-1288 LIT-3222 TERM-122 — Proposed, Deferred or new; filed or registered with the exchange 'Memes, Contracts, and Systemic Normativity', cited whatever their standing -->

# CASE-426: Google SRE's cap on operational work

## The case

From the SRE book's Introduction ([LIT-3222](../literature.d/LIT-3222.md)), checked against the web
edition on 2026-11-24:

> Google caps operational work for SREs at 50% of their time. Their
> remaining time should be spent using their coding skills on project
> work. In practice, this is accomplished by monitoring the amount of
> operational work being done by SREs, and redirecting excess operational
> work to the product development teams: reassigning bugs and tickets to
> development managers, [re]integrating developers into on-call pager
> rotations, and so on. The redirection ends when the operational load
> drops back to 50% or lower. This also provides an effective feedback
> mechanism, guiding developers to build systems that don’t need manual
> intervention.

And: "This approach works well when the entire organization—SRE and
development alike—understands why the safety valve mechanism exists".

## The readings (A's)

A34 §7: "The protected engineering allocation is consequently a
constitutional constraint: it preserves resources for the continuing
transformation of the organization." A34 §8 reads the return of
operational work as ending a hidden subsidy: "Development produces
changes. Operations absorbs the consequences of those changes. Successful
correction can conceal the regulatory burdens introduced by development."
Returning the pager "provides the operational team with a form of
standing concerning the terms under which it continues to supply its
service". A34 maps it to [CLAIM-760](../claims.d/CLAIM-760.md) (work transferred rather than saved),
[CLAIM-713](../claims.d/CLAIM-713.md), [CLAIM-690](../claims.d/CLAIM-690.md) (control over terms), [CLAIM-731](../claims.d/CLAIM-731.md) and [TERM-122](../terms.d/TERM-122.md).

A34 also says: "In extreme cases, an SRE team can ask developers to
resume exclusive on-call responsibility until a service meets appropriate
operating standards." The Introduction checked here supports the
redirection of excess work, not exclusive handback; where the book or
workbook says the stronger thing was not checked.

## Bearing

It illustrates [CLAIM-1288](../claims.d/CLAIM-1288.md)'s remedy, both halves: the reservation and
the return of overflow. It illustrates [CLAIM-690](../claims.d/CLAIM-690.md), the operating team
holding a term of the support relation (the cap) and an exit-like
response when the term is breached, and [CLAIM-760](../claims.d/CLAIM-760.md), the return making
visible work that the development side's metrics did not carry. A34
cautions: "A particular division of engineering work is not automatically
exploitative." The hidden subsidy itself was introduced at A22 of the
exchange and is filed by another group.
