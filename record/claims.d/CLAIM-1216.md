---
number: 1216
status: Active
formerly:
- CLAIM-tmp18v1o
title: 'Expectations can be structural, not represented'
statement: >-
  An expectation can be structural rather than represented: a process can be
  organized so that its working presupposes another's behaviour, and the
  presupposition can be realized in a capacity it has stopped maintaining,
  so that it no longer needs, or no longer knows how, to do the thing for
  itself
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that what the claim calls a structural expectation is nothing
  over and above a dependence the record already holds as capability loss
  (CLAIM-603, CLAIM-605): that saying the lost capacity "embodies an
  expectation" predicts no response, to restored supply, to partial
  failure or to a substitute provider, that the description as capability
  loss does not; or that, in the cases the claim covers, a represented or
  dispositional expectation is always present and does the work.
tags:
- agency
- complex-systems
date: '2026-11-24'
line:
- dependence-and-domination
- transient-support
works:
- governance-of-becoming
- organizational-origins-of-misalignment
complements:
- CLAIM-1210
- CLAIM-603
- CLAIM-605
- CLAIM-600
summary: >-
  A20 §2 of the exchange "Memes, Contracts, and Systemic Normativity"
  (ChatGPT, 2026-11-24), on the owner's U16 ([CLAIM-1210](CLAIM-1210.md)). Three senses
  of expectation: represented ("explicitly predicts"), dispositional
  ("prepares ... without computing an explicit prediction") and structural
  ("its successful operation presupposes another's output"). A consumer
  that gave up its buffer against a reliable producer "now presupposes
  reliable delivery"; "**An expectation can be embodied in what an
  organization no longer needs—or no longer knows how—to do for itself.**"
  The wording is A's (ChatGPT, in the exchange 'Memes, Contracts, and
  Systemic Normativity'); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-603 CLAIM-1219 — Proposed; the owner's thesis this develops, the held capability-loss claim, and the identification claim filed with this from A20 -->

# CLAIM-1216: Expectations can be structural, not represented

## The claim

A20 §2 distinguishes three senses of expectation:

| Sense | A20's example |
|---|---|
| Represented | "A process explicitly predicts that another process will produce an output." |
| Dispositional | "A process prepares for another's output without computing an explicit prediction." |
| Structural | "A process is organized in such a way that its successful operation presupposes another's output." |

The third is the one the owner's U16 needs: an implicit contract between
processes that represent nothing. A20's case: a consumer keeps a buffer
against interruptions; after long dealings with a reliable producer the
buffer goes, "because maintaining it is costly". "Its organization now
presupposes reliable delivery. The assumption is not necessarily
represented anywhere. It has become materially realized through the
absence of a previously maintained capacity."

So the expectation is located in the organization's shape, and one place it
can be is a gap: what the process no longer maintains.

## Why it is more than capability loss

The record holds the loss itself: a capability given up because another
reliably supplies it is the Black Queen's loss ([CLAIM-603](CLAIM-603.md)), and support that
does the work can leave a party unable to recover the capacity once a
deadline passes ([CLAIM-605](CLAIM-605.md)). What the claim adds is a reading of the loss:
as the content of an expectation, with terms. The buffer's size fixes how
long an interruption the consumer still tolerates; its absence fixes that
none is tolerated. A loss read this way says which deviations by the
producer the consumer can absorb and which it cannot, which is what an
implicit contract's tolerances are (A20 §12's T). That is what the
defeater tests: the reading has to predict something the bare loss does
not.

A20 §6's discrete model shows the route, not the contract: with service
held at 1, learned expectation and reliance rise while independent
capacity falls toward 1 − r; when service is withdrawn, functioning drops
to what capacity remains. At A20's default settings (withdrawal at step
40), independent capacity at withdrawal is 0.42 and functioning falls to a
minimum of 0.34 (checked with `python3 -I`, rerunning A20's update rule).
A20 says of it: "It models unilateral dependency formation, not yet the
formation of a reciprocally maintained contract."

## What it does not say

- Not that every structural presupposition is an expectation of a
  particular party. A20 §14's substitution test, whether "reliance concerns
  the function or its particular provider", is what tells the two apart;
  [CLAIM-1270](CLAIM-1270.md) holds it among its probes (the substitute provider); it
  supersedes [CLAIM-1219](CLAIM-1219.md).
- Not that the process is at fault for the loss. Giving up a costly
  capacity that another supplies is favoured ([CLAIM-603](CLAIM-603.md)).

## Note of 2026-11-28: the exchange "Explain Questions Answer Game", U2–A3, U3–A5

<!-- inactive-ok-file: CLAIM-1237 CLAIM-1528 CLAIM-1530 — Proposed, Deferred or new; the entries this note of 2026-11-28 names -->

Two applications, in A's voice. A3 §7: through repeated exchange each
side stops maintaining what the other reliably supplies, so "The
expectation of continued supply ... is embodied in what each participant
has ceased to maintain", "almost exactly" this claim, with [CLAIM-1237](CLAIM-1237.md) for
the bargaining cost. A5 §5: a reviewer's workflow presupposes the
author's upstream assurance, and "the implicit contract can be violated
without any formal rule changing" when LLMs change production
([CLAIM-1528](CLAIM-1528.md), on the owner's [CLAIM-1530](CLAIM-1530.md)). Both apply the claim as
stated.
