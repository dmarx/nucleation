---
number: 2700
status: Active
formerly:
- THEORY-tmpvvxcf
title: 'Causal order learned at equilibrium can mispredict manipulation'
short_label: "Equilibrium graphs err"
statement: >-
  Dash (2005) shows, for a simulated bathtub, that where a variable
  settles through a feedback loop by way of other variables, the causal
  graph learned from settled data can be right for the undisturbed system
  at that time scale and wrong about what follows when a variable on the
  loop is fixed so as to cut the loop; the failure lies in the graph over
  variables, since the settled equations, each kept with its variable,
  predict the fixing correctly (Blom, van Diepen and Mooij 2021)
version: 2
history:
- version: 2
  date: '2026-12-23'
  note: >-
    Proposed to Active and reworded, at the owner's "Make all three
    changes". What met the condition is Blom, van Diepen and Mooij (2021),
    LIT-4352, read in NOTE-2600: independent authors show the
    learned graph mispredicting what fixing the depth does. It is the same
    bathtub, so no second system has been shown. Dash's theorems are not
    part of the statement, and their proofs remain unread. The old
    statement said that "fixing a variable and letting the system settle
    do not always commute"; they do for the equations, and the failure is
    now placed in the graph. The promote_when deleted here read: The
    thesis's proofs of the two conditions are read and hold, with the
    first stated for the right variables; or an independent author proves
    or measures the same failure, a causal graph learned from settled data
    that mispredicts the effect of fixing one of its variables.
warrant: demonstrated
defeated_if: >-
  An error in the derivation for the bathtub, such that the settled model
  does predict what fixing the depth does to outflow.
tags:
- causality
- probabilistic-modeling
date: '2026-12-22'
source:
- LIT-4355
- LIT-4352
summary: >-
  Dash (2005), [LIT-4355](../literature.d/LIT-4355.md), read in [NOTE-2602](../notes.d/NOTE-2602.md) in place of his thesis, [LIT-4358](../literature.d/LIT-4358.md).
  Weinberger (2021) accepts the result and disputes what it says of a
  model's adequacy. The sharp edge: not every manipulation is mispredicted.
  Fixing a variable that is already exogenous is safe, and so is fixing any
  variable when the settling one acts directly on its own rate of change.
---

# THEORY-2700: Causal order learned at equilibrium can mispredict manipulation

## Source

Dash (2005), [LIT-4355](../literature.d/LIT-4355.md), read in [NOTE-2602](../notes.d/NOTE-2602.md).
Where the failure lies is from Blom, van Diepen and Mooij (2021),
[LIT-4352](../literature.d/LIT-4352.md), read in [NOTE-2600](../notes.d/NOTE-2600.md).

## What was actually shown

- **By derivation.** In the bathtub, fixing the depth after settling leaves
  inflow as the only cause of outflow. Fixing it first and then letting the
  rest settle makes pressure and drain size the causes.
- **By simulation.** A discovery algorithm run on settled data most often
  returns the first of these orders.
- **By the filer's check.** Integrating the equations with the depth
  clamped, outflow follows the drain and not the inflow, as the second
  order says.

It could have come out otherwise: when pressure or outflow is the settling
variable, the two orders agree.

## What this does not say

- **That settled causal models are false.** The paper calls each correct at
  its time scale.
- **That the failure is common.** That is argued, not measured.
- **That it holds for every variable.** The theorem's "for any Y" is too
  strong if read so ([NOTE-2602](../notes.d/NOTE-2602.md)).

## Connections

- **[THEORY-2697](THEORY-2697.md).** Takes this result as a premise and argues that it does
  not make the settled model inadequate.
- **[THEORY-2699](THEORY-2699.md).** Shows the same failure for the same bathtub, by another
  author, and places it in the step from equations to a graph ([NOTE-2600](../notes.d/NOTE-2600.md)).
