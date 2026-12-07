---
number: 1669
status: Active
formerly:
- CLAIM-tmp39xfz
title: 'Technical and justificatory significance are not correlated'
statement: >-
  How much explanation a change needs for later agents to reason about it is
  not correlated with the change's technical size or significance: it
  tracks the epistemic dependence the change creates, so a one-line
  configuration change resting on inaccessible history may need more than a
  new component whose rationale is inferable from shared professional
  knowledge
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
warrant: empirical
defeated_if: >-
  In a change history where both can be measured, a strong positive
  correlation between a change's technical size (lines, files, components
  touched) and its justificatory need (how often its rationale is later
  sought, how long reconstruction takes, or how often it is wrongly
  reverted), with small changes resting on inaccessible history no more
  often under-explained or wrongly reverted than large ones.
tags:
- design-rationale
- software-engineering
date: '2026-12-02'
line:
- organizational-normativity
- records-of-inquiry
works:
- organizational-origins-of-misalignment
complements:
- CLAIM-1670
summary: >-
  A's, A5 §8 of the exchange "Philosophical Discourse on Care Transfer"
  (ChatGPT, 2026-12-02), bounding the proportionality of [CLAIM-1672](CLAIM-1672.md)'s
  duty. A asserts it from one example; it is filed empirical because it is
  a claim about how two measurable quantities co-vary, and it is untested.
  [LEAD-346](../leads.d/LEAD-346.md) would test it. The wording is A's (ChatGPT, at A5 of the
  exchange "Philosophical Discourse on Care Transfer"); adopting it is the
  owner's call.
---

# CLAIM-1669: Technical and justificatory significance are not correlated

## The claim

A5 §8, on the scope of the duty: "A routine decision whose rationale is
readily inferable from shared professional knowledge may require little or
no explicit documentation. A seemingly minor decision whose rationale
depends on inaccessible historical evidence may require considerable
documentation. This is particularly important because **the technical
significance of a decision and its justificatory significance are not
necessarily correlated.** A one-line configuration change may warrant more
explanation than an entire new component. The relevant measure is not the
magnitude of the action but the epistemic dependence it creates."

[CASE-445](../cases.d/CASE-445.md) is the kind of change it has in mind: a small delay whose
warrant its success hid ([CLAIM-1670](CLAIM-1670.md)).

## What it does not say

A writes "not necessarily correlated", a possibility; the statement is the
stronger empirical form, that in practice they are not correlated, since
only that form is testable and makes size a poor guide to what to
document. If the owner prefers the modal form, it is interpretive and
follows from [CLAIM-1670](CLAIM-1670.md) without a study.
