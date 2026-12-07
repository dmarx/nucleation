---
number: 1370
status: Active
formerly:
- CLAIM-tmp6u4yn
title: 'Consequentiality can need jointly acquired capacities'
statement: >-
  A distinction can become consequential to an organization only through
  several capacities held together, to detect a phenomenon, to interpret
  its significance and to intervene on its conditions, none of which
  makes a difference alone, so the enabling conditions form a hypergraph
  of sufficient combinations with alternative routes, and an optimizer
  that adds one capacity at a time by its marginal effect can neglect all
  of them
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
  A showing that, for the cases the claim describes, each capacity has a
  positive marginal effect on whether the distinction affects outcomes
  when the others are absent (so that greedy acquisition would find
  them); or that the organizations in question do not in fact acquire
  capacities by marginal evaluation, so the neglect does not arise.
tags:
- operations-research
- economics
- agency
date: '2026-11-26'
line:
- realizability
- governing-possibility
works:
- organizational-origins-of-misalignment
uses:
- TERM-185
summary: >-
  A23 §7 of the exchange "Alignment consequences brainstorm" (ChatGPT,
  2026-11-26): "Possessing any two might be insufficient for the
  distinction to affect outcomes through this particular route." "Building
  capacity A may have almost no immediate value. The same could be true
  of B and C. Nevertheless, their joint organization can produce a
  substantial transformation. A marginal optimization process might
  systematically neglect all three." Its proposal: "a hypergraph of
  enabling conditions", whose "hyperedges identify combinations of
  organizational capacities sufficient to make a distinction
  consequential". The wording is A's; adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1771 TERM-236 THEORY-2455 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: CASE-237 — Proposed; filed, registered or cited in the filing of 2026-11-26 from the exchange "Alignment consequences brainstorm" -->

# CLAIM-1370: Consequentiality can need jointly acquired capacities

## The claim

A23 §7: "The underlying geometry therefore needs to represent
complementarities, not just distances." The hypergraph {A, B, C} → d
"would generalize the idea of a transition bottleneck to include
distributed prerequisites, coordination and the formation of new causal
channels".

## Scope (the assistant's)

The neglect A23 describes is a property of the search, not only of the
structure. If whether d is consequential is the conjunction of A, B and
C, each capacity's marginal value from a state lacking the others is
zero, and a greedy step that adds the capacity with the largest marginal
gain has no reason to add any of them; an optimizer that values bundles,
or looks two or three steps ahead, does. The claim is therefore that a
marginal optimizer can neglect jointly sufficient capacities, not that
every optimizer does. The enabling structure is a monotone Boolean
function of the capacities, of which the hypergraph's hyperedges are the
minimal sufficient sets.

## How it stands to the record

- [CLAIM-347](CLAIM-347.md)'s compatibility complex records which demands can be met
  together; this hypergraph records which capacities together make a
  difference matter, a dual structure: sets closed upward, not downward.
- [CLAIM-1093](CLAIM-1093.md) holds that reserve and redesign are complementary
  requirements of readiness, not independently sufficient alternatives,
  a case of the same structure for crossing a transition.
- [CASE-237](../cases.d/CASE-237.md) is a warning on the other side: two complementary capacities
  can each become more reliable while their joint success falls.
- [LEAD-285](../leads.d/LEAD-285.md) includes A23's test: "Joint acquisition produces
  consequential distinctions not available through separate
  acquisitions."

## Note of 2026-12-04: readings from the exchange on developmental active learning

Golovin and Krause ([THEORY-2455](../theory.d/THEORY-2455.md)) give the formal case. Where the
expected marginal benefit of an item can rise with what is already held or
observed, greedy loses its guarantee. In the worst case no efficient policy
approximates the optimum, even for linear objectives with informational
synergies. The exchange builds on this claim ([CLAIM-1771](CLAIM-1771.md)). Its
interaction matrix ([TERM-236](../terms.d/TERM-236.md)) shows such joint enabling only through
its state dependence.
