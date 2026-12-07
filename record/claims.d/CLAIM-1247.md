---
number: 1247
status: Active
formerly:
- CLAIM-tmp97pg4
title: 'Luria was extracted from a webapp project'
statement: >-
  Luria did not originate in Nucleation: it was extracted from the process
  the owner used to steer an LLM pair-programming collaboration on a webapp,
  and Nucleation is the first project outside that webapp and luria itself
  governed by it, which makes Nucleation evidence that luria is a reusable
  library and not an application's core split off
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
  A showing that what Nucleation needed from luria was mostly code written for
  it alone, so that luria as extracted did not govern a second project without
  being rebuilt for it; or that Nucleation was not developed under the
  machinery extracted from the webapp.
tags:
- software-engineering
- design-rationale
- philosophy-of-technology
date: '2026-11-25'
line:
- record-as-apparatus
works:
- organizational-origins-of-misalignment
complements:
- CLAIM-469
summary: >-
  The owner's correction at U14 of the exchange "Hyper article interpretation" (2026-11-22) to
  a draft that had luria born in Nucleation's research: "Nucleation isn't
  actually where luria was born, which is part of what makes it a good
  illustration that it's  a generally useful library and not just
  unnecessarily modularized core that isn't actually reusable. luria evolved
  from the process I was using to steer a pair programming collaboration with
  an LLM to develop a webapp." The origin is the owner's testimony; the record
  held it nowhere before, and luria's own record does not mention the webapp.
  The inference from it is interpretive; [CLAIM-1234](CLAIM-1234.md) checks it against
  luria's decision record.
---

<!-- inactive-ok-file: CLAIM-1234 CLAIM-1300 — Proposed; filed with this claim from the same exchange -->

# CLAIM-1247: Luria was extracted from a webapp project

## The claim

The owner, at U14: "luria evolved from the process I was using to steer a pair programming collaboration with an LLM to develop a webapp. I encapsulated that process in luria to  facilitate reproducing that process, and Nucleation is the first thing outside of that webapp and luria itself to be developed via luria's governance."

Two things are said. A history: the governance process came first, in a
software collaboration; luria is its extraction; Nucleation is its first
use outside the webapp and luria. And an inference: because Nucleation is
not where luria came from, Nucleation's being governed by it is evidence
that the extraction found a reusable abstraction, "not just unnecessarily
modularized core that isn't actually reusable". A library used only by the
project it was split from cannot show that; a second project of a different
kind can.

## What it does not say

- Not that luria needed no change to govern Nucleation. [CLAIM-1234](CLAIM-1234.md)
  finds that it needed many, and reads what kind they were.
- Not that one second project establishes generality for every kind of
  inquiry; [CLAIM-1300](CLAIM-1300.md) reads Nucleation as a test, not a proof.
