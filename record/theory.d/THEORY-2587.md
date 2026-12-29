---
number: 2587
status: Proposed
formerly:
- THEORY-tmp5qru2
promote_when: >-
  A reading of the journal version (Mathematical Biosciences 210, 2007),
  or an independent reading of the preprint, confirms that Angeli, De
  Leenheer and Sontag prove, for reaction networks with monotone
  real-analytic kinetics and without assuming conservation, that the set
  of species vanishing at a limit point of a positive trajectory is a
  siphon, and that a set is a siphon exactly when its zero face is
  forward-invariant. Whether the theorem is true is not what this asks:
  that is for the warrant and its defeater.
warrant: demonstrated
defeated_if: >-
  An error in the proofs of Propositions 5.4 and 5.5: a reaction network
  meeting the paper's kinetic hypotheses (rates real-analytic, depending
  only on and nondecreasing in their reactants, zero when a reactant is
  absent and positive when all are present) with a positive trajectory
  whose limit set contains a point whose zero set is not a siphon, or a
  siphon whose zero face a trajectory leaves. Not defeated by a model with
  basal inflow or time-varying rates, which the paper does not treat.
title: 'The species that vanish together at a limit of a reaction network form a siphon, which once emptied stays empty'
short_label: "Extinct sets are siphons"
statement: >-
  Angeli, De Leenheer and Sontag prove that in a chemical reaction network
  whose rates are real-analytic, depend only on their reactants, rise with
  them and vanish when one is absent, the species that are zero at any
  limit point of a trajectory started with every species present form a
  siphon, a set every reaction producing a member of which consumes a
  member, and that a set is a siphon exactly when the face on which it is
  absent is forward-invariant; with these, a conservative network whose
  every siphon contains the support of a conservation law is persistent,
  and a conservative persistent network is consistent
version: 1
tags:
- mathematics
- natural-sciences
- complex-systems
date: '2026-12-08'
source:
- LIT-3567
bears_on:
- QUESTION-580
summary: >-
  Angeli, De Leenheer and Sontag (2007), [LIT-3567](../literature.d/LIT-3567.md), read in [NOTE-2536](../notes.d/NOTE-2536.md)
  from the arXiv preprint q-bio/0608019v2. The account adds to the
  expected reading [THEORY-2507](THEORY-2507.md), whose sufficient condition it confirms,
  the necessary side that holds without conservation (Props. 5.4 and
  5.5), which is the part that applies to networks with turnover. The
  wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1969 — Proposed or new; the expected reading this one adds to, and the claim that applies it -->

# THEORY-2587: The species that vanish together at a limit of a reaction network form a siphon, which once emptied stays empty

Angeli, De Leenheer and Sontag (2007), [LIT-3567](../literature.d/LIT-3567.md); read in [NOTE-2536](../notes.d/NOTE-2536.md).

## The account

For Ṡ = ΓR(S) with monotone real-analytic rates that vanish when a
reactant is absent (pp. 6-7), the authors prove:

- if the limit set of a trajectory meets the face where exactly the
  species of Z are zero, "Then Z is a siphon" (Prop. 5.4, p. 13);
- Z is a siphon if and only if the closure of that face is forward
  invariant: "once emptied a siphon will never be full again" (Prop. 5.5,
  p. 14);
- a conservative network in which "each siphon contains the support of a
  P-semiflow" is persistent (Theorem 2, p. 11);
- a conservative persistent network is consistent, some strictly positive
  flux vector being balanced (Theorem 1, p. 10).

The first two need no conservation law and no bound on solutions.

## Bearing on the record

Applied to [CLAIM-516](../claims.d/CLAIM-516.md)'s model written as a reaction network
([CLAIM-1969](../claims.d/CLAIM-1969.md)): the capacities that vanish at a limit point form a
siphon, and with production that vanishes only as every producer does,
siphons are the ancestor-closed sets. So extinction can only take a set of
capacities together with all their producers. [CLAIM-516](../claims.d/CLAIM-516.md) proves the other
direction, that a capacity with no cycle among its ancestors vanishes. The
sufficient condition never applies to a model with turnover, since decay
leaves no conserved quantity.

For [QUESTION-580](../questions.d/QUESTION-580.md) it gives the formal sense of a loss that cannot be undone
from inside: an emptied siphon, refillable only by a reaction from outside
it.

## What it does not show

- That a cycle among the ancestors suffices, or anything else about which
  siphons are emptied; that is the rates' business.
- Anything for time-varying rates or rates that are only continuous, which
  [CLAIM-516](../claims.d/CLAIM-516.md) allows.
- Anything about catalysis as distinct from consumption: a catalyst is
  simply a reactant that is also a product.
