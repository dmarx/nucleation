---
number: 1627
status: Active
formerly:
- CLAIM-tmpalgym
title: 'A cycle class is an individuated obstruction while its offsets persist'
statement: >-
  On a graph of contexts whose overlaps carry preferred offsets, the class
  of the offsets in H¹ meets the criterion for an individuated obstruction
  wherever the offsets persist while the local assignments turn over: it
  generates every edge residual, every recentering leaves it unchanged
  while moving the mismatch among the overlaps, and identifying it
  predicts what a run of local repairs would miss, that only a change of
  the offsets outside the image of D, or of the tolerances, can relieve
  the incompatibility, while every local adjustment only redistributes it
version: 3
history:
- version: 2
  date: '2026-12-04'
  note: >-
    Joins the works identity-and-development-of-organization and
    mathematics-of-governable-organization (ADR-169) at their filing,
    under ADR-104's rule: the prospectus in ChatGPT's factorization of the
    research program, pasted 2026-12-04, states its proposition (for
    identity-and-development-of-organization, §6, the individuation of
    obstructions; for mathematics-of-governable-organization, its
    compatibility geometry). No other change.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: interpretive
defeated_if: >-
  A graph, offsets and tolerances in which the class is fixed while the
  assignments turn over, yet identifying the class predicts nothing about
  which interventions relieve the incompatibility that treating each edge
  residual separately would not; or a local adjustment (a recentering)
  that changes a cycle's holonomy. Not defeated by offsets that change as
  fast as the assignments: the claim is conditional on their persisting,
  and says the cycle is then no individuated object by this criterion.
tags:
- individuation
- mathematics
- complex-systems
date: '2026-12-02'
line:
- distributed-agency
- formal-apparatus
works:
- organizational-origins-of-misalignment
- identity-and-development-of-organization
- mathematics-of-governable-organization
rests_on:
- CLAIM-538
- CLAIM-1600
complements:
- CLAIM-588
bears_on:
- QUESTION-124
summary: >-
  A52 §4.10.4 and Proposition 4.11 of the exchange "Branch · Branch ·
  Propose Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01): the
  invariance of the cycle obstruction under recentering, which [CLAIM-538](CLAIM-538.md)
  holds, read as "a particularly transparent example of a distinction
  between a persistent obstruction and its local manifestations". It
  gives [CLAIM-1600](CLAIM-1600.md) its first formal instance; neither entry cites the
  other. The condition that the offsets persist while assignments turn
  over is the assistant's, since A's invariance is under recentering and
  not over time. The wording is A's (ChatGPT, at A52 of the exchange
  "Branch · Branch · Propose Executive Summaries"); adopting it is the
  owner's call.
---

# CLAIM-1627: A cycle class is an individuated obstruction while its offsets persist

## The claim

[CLAIM-538](CLAIM-538.md)'s setting: a finite oriented graph G of contexts, each with a
value x_v, whose overlaps carry preferred offsets a and tolerances δ, with
D the incidence (coboundary) map. A52 §4.10.4 recenters the local
descriptions by a vertex assignment h, so that "a′ = a + Dh" and
"x′ = x + h". Then "Dx′ − a′ = Dx − a", "The residual is unchanged", and
for any circulation c, "cᵀa′ = cᵀa + cᵀDh = cᵀa". "The cycle obstruction
is invariant under the recentering", and the compatibility condition
depends on a "only through its equivalence class modulo im D", the class
"[a] ∈ H¹(G;ℝ)". A then draws the reading this entry files: "Changing the
local assignments can redistribute the mismatch among the edges. It cannot
remove the accumulated cycle discrepancy. The relation generating the
incompatibility remains." Proposition 4.11: "Local adjustment can
redistribute an incompatibility's residual without relieving the
incompatibility when the generating obstruction is invariant under the
available adjustments." And: "The obstruction is not identified solely
with the edge currently displaying the largest mismatch. It is identified
through a relation that survives changes in the location of that
mismatch."

Against [CLAIM-1600](CLAIM-1600.md)'s three conditions:

1. **A distinguishable generating relation.** The class [a] generates every
   residual: for any assignment x, the residual Dx − a lies in −a + im D,
   so its cycle sums are fixed by [a].
2. **It persists while the manifestations turn over.** The manifestations
   are the edge residuals, and which edge shows the largest mismatch moves
   with x. The class does not move, under any x.
3. **Identifying it supports interventions that edge-by-edge handling
   misses.** Repairing the worst edge is a local adjustment, so by the
   invariance it moves the mismatch elsewhere on the cycle. Knowing the
   class predicts that before any repair is tried, and names the moves
   that can relieve: change the offsets by something outside im D (a
   change of requirements), or widen the tolerances until no cycle ratio
   exceeds one ([CLAIM-538](CLAIM-538.md)'s criterion). That is [CLAIM-588](CLAIM-588.md)'s split between
   relieving and redistributing, made exact on one construction.

## The gap filled

A's invariance is under recentering, a change of description at one
time, while [CLAIM-1600](CLAIM-1600.md) asks for a relation that "persists across
changes in particular manifestations". The assistant reads the turnover as
the assignments x changing (successive local repairs, each a recentering)
while the offsets a, the requirements on the overlaps, are held. Under
that condition the class persists by the algebra above. If the offsets
change as fast as the assignments, nothing persists and the cycle is no
individuated object by [CLAIM-1600](CLAIM-1600.md)'s criterion. So the claim is
conditional, and the condition is a rate difference between requirements
and repairs, which is the owner's U16 reading of how obstructions come to
be individuated ([CLAIM-1600](CLAIM-1600.md)'s summary).

## What it does not say

- **Not that every obstruction has a class.** A52 §4.10.5: "Not every
  compatibility complex supplies the additional correspondence maps
  required for a sheaf or cohomological interpretation", and "An
  arbitrary minimal non-face should not be described as a topological
  obstruction without establishing the relevant structure." [CLAIM-153](CLAIM-153.md)
  holds the same caution.
- **Not that the class is an agent or self-maintaining.** It is
  individuated descriptively and dynamically in [TERM-088](../terms.d/TERM-088.md)'s senses, as
  [CLAIM-1600](CLAIM-1600.md) says; A52 §4.11.4: "We do not imply that the obstruction
  thereby becomes an autonomous agent."
- **Not that redistribution is worthless.** A52 §4.18.2: redistributing
  "can be fairer, less costly or more compatible with other
  requirements", but "it is not equivalent to making the original demands
  jointly realizable".
