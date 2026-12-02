---
status: Proposed
title: 'The delay removed as unnecessary'
statement: >-
  An engineer adds a delay to a distributed system because a downstream
  service has a particular failure mode; the failure stops; months later
  another engineer, reasonably taking the delay for unnecessary, removes it,
  and the failure returns
version: 1
standing: stipulated
kind: thought-experiment
tags:
- software-engineering
- design-rationale
date: '2026-12-02'
line:
- organizational-normativity
illustrates:
- CLAIM-tmp90cjn
- CLAIM-tmpr75ah
- CLAIM-1266
summary: >-
  A's case, A5 §2 of the exchange "Philosophical Discourse on Care
  Transfer" (ChatGPT, 2026-12-02), the engineering counterpart of the
  owner's oxygen case ([CASE-tmpoek7v](CASE-tmpoek7v.md)), offered at the owner's U3. A calls
  it "structurally identical to the oxygen example". Stipulated, though it
  is a familiar kind of incident. The construction is A's (ChatGPT, at A5
  of the exchange); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1266 — Proposed; cited as the remover's side of the same situation -->

# CASE-tmp85mfw: The delay removed as unnecessary

## The case

A5 §2: "Consider an engineer who introduces a seemingly unnecessary delay
into a distributed system because a downstream service exhibits a
particular failure mode. The change works. The failure ceases to occur.
Months later, another engineer encounters the delay and, reasonably
regarding it as unnecessary, removes it. The original failure returns."

Held fixed: the first change was sound, and the second engineer acted
reasonably on what the system showed. What varies from a case of plain
error is that the first change's success removed the evidence for it ([CLAIM-tmp90cjn](../claims.d/CLAIM-tmp90cjn.md)). "The first engineer has
altered not only the technical environment but also the epistemic
environment of their colleagues."

It is a Chesterton's fence seen from the builder's side: [CLAIM-1266](../claims.d/CLAIM-1266.md) asks
the remover to find out why the fence is there; this case asks who should
have made that findable.

## What it can show

Stipulated: it shows the structure, not how often such removals happen or
what they cost. [CLAIM-tmp39xfz](../claims.d/CLAIM-tmp39xfz.md)'s lead ([LEAD-tmphp5nw](../leads.d/LEAD-tmphp5nw.md)) would look for real
instances in a change history.
