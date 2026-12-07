---
number: 1870
status: Proposed
formerly:
- CLAIM-tmp2xzxw
title: 'Quality assurance governs an optimizer only as an admissibility threshold, not as a compensable cost in its objective'
statement: >-
  Automated allocation and local quality assurance are compatible when the
  local criterion fixes which candidates are admissible and the optimizer
  maximizes only over those; when the criterion is instead a predicted cost
  inside the objective, a sufficiently profitable candidate can outweigh
  its violation, so the optimizer has acquired jurisdiction over its own
  constraints: what separates the arrangements is threshold against
  compensable cost, not who computes the allocation
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that for every penalty formulation there is a weight at which
  it serves exactly the admissible set the threshold would, and that
  allocators in practice set that weight, so that the two arrangements do
  not differ in what they admit; or an argument that no local adequacy
  criterion should bind an allocator absolutely, any criterion being
  rightly tradeable against enough value.
tags:
- society-and-governance
- economics
- ethics
date: '2026-12-06'
line:
- organizational-normativity
- rightful-power
uses:
- TERM-202
- TERM-181
complements:
- CLAIM-1252
- CLAIM-1287
- CLAIM-1921
summary: >-
  A7 §7 of the exchange "Contemporary Advertising Ecosystem" (ChatGPT,
  2026-12-06), "A formal connection to Nucleation's directed tolerances",
  on the owner's U6 request to "double click on the proposed distributed
  quality assurance mechanism". A's admissible set is [TERM-202](../terms.d/TERM-202.md)'s
  formalization; the threshold-against-cost split is not stated elsewhere
  in the record. Why a publisher's criterion should bind rather than weigh
  A does not argue; [CLAIM-1252](CLAIM-1252.md) supplies it for standing. The wording is
  A's (ChatGPT, at A7 of the exchange "Contemporary Advertising
  Ecosystem"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1252 CLAIM-1287 TERM-181 TERM-202 — Proposed; the held neighbours -->

# CLAIM-1870: Quality assurance governs an optimizer only as an admissibility threshold, not as a compensable cost in its objective

## The claim

A7 §7, with Q_i(a) the publication's evaluation of ad a, θ_i its
threshold and J(a, i) the intermediary's estimate of the value of placing
it. The local rule is A_i = {a : Q_i(a) ≥ θ_i}, and allocation within it
a_i* = argmax over a ∈ A_i of J(a, i). "There is no inherent
incompatibility between automated advertising and distributed quality
assurance under this arrangement. The publisher determines admissibility;
the intermediary optimizes allocation."

"The problem emerges when the publisher's evaluative criterion ceases to
constitute a binding constraint and is instead incorporated merely as one
consideration within an economic objective", a_i* = argmax over all a of
[J(a, i) − λ_i R_i(a)], R_i(a) the predicted reputational or other cost.
"A sufficiently profitable advertisement could compensate for the
predicted cost of violating the publisher's preferences." "The distinction
between a threshold and a compensable cost is the formal center of the
problem." "Quality assurance is supposed to determine what is eligible
for optimization. If it becomes something the optimizer can trade away,
the optimizer has acquired jurisdiction over its own constraints."

## Where the record stands

- The threshold set is [TERM-202](../terms.d/TERM-202.md)'s X_A = {x ∈ X_P : Q(x) ≥ θ}.
- [CLAIM-1252](CLAIM-1252.md) makes the same cut for standing: claims "that can constrain
  what it is entitled to optimize, not only to enter its objective". A7 §7
  cites it.
- Jurisdiction over its own constraints is [TERM-181](../terms.d/TERM-181.md)'s jurisdiction
  turned on the constraints, the erosion [CLAIM-1287](CLAIM-1287.md) says a narrow optimizer
  values.

## The gap

A gives no reason why a publisher's adequacy criterion, as against any
preference, should bind. The filing takes [DISTINCTION-009](../distinctions.d/DISTINCTION-009.md)'s criterion for quality
assurance, "a standard of adequacy a failure of which cannot be excused by
its other merits", as the premise: if the criterion is one of
adequacy, a penalty form misdescribes it. Whether the creator's
associational preferences ([TERM-253](../terms.d/TERM-253.md)) are adequacy criteria in that
sense is open. This paragraph is the assistant's (Claude, in this
session).
