---
number: 1533
status: Active
formerly:
- CLAIM-tmpjzkiw
title: 'A producer charged only for its own verification verifies less than the organization needs'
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
  Evidence that producers rewarded for submitted output and not charged
  for downstream review and repair verify as much as producers who bear
  those costs, the task held fixed; or that downstream review and residual
  harm do not fall as upstream verification rises, so that there is no
  external cost to shift.
tags:
- economics
- software-engineering
- society-and-governance
date: '2026-11-28'
line:
- distributed-agency
- dependence-and-domination
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1530
statement: >-
  A producer whose private cost of submitting a candidate is its
  generation cost plus its own verification effort v, while the
  organization's cost adds the downstream review and correction burden
  R(v) and the expected harm of residual defects H(v), both falling in v,
  chooses less verification than the organization needs when it is
  rewarded for submissions and not charged for the rest; so the producer
  can capture the benefits of automation while another process absorbs
  its residual costs, a verification externality that needs no malicious
  or careless individual, since competent responses to local incentives
  can converge on a dysfunctional division of labour
summary: >-
  A5 §4 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), making the owner's U3 ([CLAIM-1530](CLAIM-1530.md)) a strategic game:
  C_P(v) = c_g + v against C_system(v) = c_g + v + R(v) + H(v). The step
  from the costs to under-verification is the textbook externality
  argument and needs R and H to fall in v, which A5 assumes. A5's
  illustration, checked: developer hours fall from 8 to 2 (75%) while the
  total rises from 11 to 13 (18%); with retained assurance it falls to 6.
  A calls it "a verification externality and potentially a moral hazard
  problem". The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1530 CLAIM-1528 — filed from the same exchange, Proposed, Open or Deferred -->

# CLAIM-1533: A producer charged only for its own verification verifies less than the organization needs

## The claim

A5 §4: "A producer rewarded for submitting artifacts but not charged for
downstream costs may rationally choose less verification than is
organizationally desirable." "The critical issue is that **the producer
can capture the benefits of automation while another process absorbs its
residual costs.**" "If everyone responds competently to local
incentives, the organization can still converge on a dysfunctional
division of labor."

## The illustration (A5 §4), checked

Hypothetical hours for one software task, developer, reviewer and later
repair: conventional 8 + 2 + 1 = 11; LLM with displaced assurance
2 + 6 + 5 = 13; LLM with retained assurance 4 + 1.5 + 0.5 = 6. A's
caption, that developer effort falls by 75% while total effort rises by
about 18%, is right (2/8 and 13/11). The numbers are stipulated.

## What it does not say

That the producer's choice is wrong for the producer. It is the
organization's loss; whether the producer bears any of it later (through
reputation, or the trust of [CLAIM-1528](CLAIM-1528.md)) is outside the model.

## Note of 2026-12-05: Krier (2026), read

Qualifies Krier, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), relies on "verifying observable behaviours" and on separating producing agents from "monitoring or adversarial auditor agents" (pp.8, 22), and names "verification bottlenecks" among the limits on centralization (pp.10, 12). He does not consider who bears the cost of verification. This claim's externality, a producer rewarded for submissions verifying less than the organization needs, is a reason his verification layer may be under-supplied with no one at fault.
