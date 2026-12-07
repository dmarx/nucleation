---
number: 445
status: Active
formerly:
- CASE-tmp85mfw
title: 'The delay removed as unnecessary'
statement: >-
  An engineer adds a delay to a distributed system because a downstream
  service has a particular failure mode; the failure stops; months later
  another engineer, reasonably taking the delay for unnecessary, removes it,
  and the failure returns
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: thought-experiment
tags:
- software-engineering
- design-rationale
date: '2026-12-02'
line:
- organizational-normativity
illustrates:
- CLAIM-1670
- CLAIM-1672
- CLAIM-1266
summary: >-
  A's case, A5 §2 of the exchange "Philosophical Discourse on Care
  Transfer" (ChatGPT, 2026-12-02), the engineering counterpart of the
  owner's oxygen case ([CASE-446](CASE-446.md)), offered at the owner's U3. A calls
  it "structurally identical to the oxygen example". Stipulated, though it
  is a familiar kind of incident. The construction is A's (ChatGPT, at A5
  of the exchange); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1266 — Proposed; cited as the remover's side of the same situation -->

# CASE-445: The delay removed as unnecessary

## The case

A5 §2: "Consider an engineer who introduces a seemingly unnecessary delay
into a distributed system because a downstream service exhibits a
particular failure mode. The change works. The failure ceases to occur.
Months later, another engineer encounters the delay and, reasonably
regarding it as unnecessary, removes it. The original failure returns."

Held fixed: the first change was sound, and the second engineer acted
reasonably on what the system showed. What varies from a case of plain
error is that the first change's success removed the evidence for it ([CLAIM-1670](../claims.d/CLAIM-1670.md)). "The first engineer has
altered not only the technical environment but also the epistemic
environment of their colleagues."

It is a Chesterton's fence seen from the builder's side: [CLAIM-1266](../claims.d/CLAIM-1266.md) asks
the remover to find out why the fence is there; this case asks who should
have made that findable.

## What it can show

Stipulated: it shows the structure, not how often such removals happen or
what they cost. [CLAIM-1669](../claims.d/CLAIM-1669.md)'s lead ([LEAD-346](../leads.d/LEAD-346.md)) would look for real
instances in a change history.
