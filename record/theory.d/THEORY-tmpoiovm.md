---
status: Active
title: 'A graph of variables alone leaves interventions ambiguous'
statement: >-
  Blom, van Diepen and Mooij (2021) show that for a system described by a
  set of settled equations, what fixing a variable does depends on which
  equation the intervention replaces; a graph over variables alone, the kind
  discovery algorithms learn from conditional independences, does not say
  which, and for some systems with feedback it mispredicts, while a graph
  that also has the equations gives the effects of fixing its clusters,
  wherever the equations have a unique solution before and after
version: 1
warrant: demonstrated
defeated_if: >-
  An error in the proofs; or a rule that reads the effect of fixing the
  bathtub's depth, by gravity and by hose alike, off the graph over
  variables with nothing added about equations.
tags:
- causality
- probabilistic-modeling
date: '2026-12-23'
source:
- LIT-tmp5yqv1
corroborates:
- CLAIM-tmp0x046
summary: >-
  Blom, van Diepen and Mooij (2021), [LIT-tmp5yqv1](../literature.d/LIT-tmp5yqv1.md), read in [NOTE-tmplyj31](../notes.d/NOTE-tmplyj31.md). Active
  because the proofs were read and the worked case was reproduced. The sharp
  edge: settled equations do carry causal claims. It is the step to a graph
  over variables that loses them.
---
<!-- pattern-ok-file: retired-citations THEORY-tmp3gzvz, THEORY-tmpvvxcf — Proposed; the two accounts this one narrows -->

# THEORY-tmpoiovm: A graph of variables alone leaves interventions ambiguous

## Source

Blom, van Diepen and Mooij (2021), [LIT-tmp5yqv1](../literature.d/LIT-tmp5yqv1.md), read in [NOTE-tmplyj31](../notes.d/NOTE-tmplyj31.md).

## What was actually shown

- **By proof.** From the graph with equations one can read which variables
  an intervention on a cluster leaves alone.
- **By example.** A bathtub's depth can be held by adjusting gravity or by a
  hose. The first leaves the settled outflow equal to the inflow. The second
  makes outflow follow the drain. The graph over variables predicts only the
  first.
- **By the filer's check.** Solving the equations, and integrating the
  dynamics with each way of holding the depth, gave the same two results.

It could have come out otherwise: for the drain and the inflow, the graph
over variables is right.

## What this does not say

- **That equilibrium models are not causal.** The equations are read
  causally throughout.
- **That learned graphs always mislead.** For systems without such feedback
  they need not.
- **That the equations suffice from data.** Which equation belongs to which
  variable comes from the dynamics.

## Connections

- **[THEORY-tmpvvxcf](THEORY-tmpvvxcf.md).** The same failure, placed elsewhere. Dash says fixing and
  settling do not commute. Here they do for the equations, and the graph is
  what fails.
- **[THEORY-tmp3gzvz](THEORY-tmp3gzvz.md).** No `rivals`: that account can keep its thesis about
  graphs. What it loses is the claim that no one equilibrium model covers
  both cases ([NOTE-tmplyj31](../notes.d/NOTE-tmplyj31.md)).
- **[THEORY-tmp8pl4u](THEORY-tmp8pl4u.md).** The longer-scale relation is causal here too. Whether
  holding a loop's variable destroys it depends on the equation replaced.
