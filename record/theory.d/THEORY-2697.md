---
number: 2697
status: Proposed
formerly:
- THEORY-tmp3gzvz
promote_when: >-
  An independent author defends or uses, for a stated system, an
  equilibrium causal model known to fail when one of its variables is held
  fixed, and answers the case for the manipulation postulate; or a survey of
  replies to this paper finds none that restores the postulate. Another
  system in which the two models differ does not settle it, since both sides
  accept that they do.
title: 'Failing some interventions does not make a causal graph inadequate'
short_label: "Causal graphs by regime"
statement: >-
  Weinberger (2021) argues that a causal model can be adequate though it
  makes false predictions about interventions on some of its variables.
  Taken of models that are graphs over variables: a system with a
  self-regulating variable has one causal order at equilibrium when that
  variable is held fixed and another when it is let go, no one such graph
  gives both, each holds for its own case, and to demand that a graph be
  right about interventions on all its variables arbitrarily favours the
  first
version: 2
history:
- version: 2
  date: '2026-12-23'
  note: >-
    Narrowed from causal models to graphs over variables, at the owner's
    "Make all three changes". This is a change of claim made after a
    defeat condition was reached. Version 1
    named as a defeat condition "a single
    equilibrium model that is right under both holding and letting go",
    and a set of labelled settled equations is one (NOTE-2600). The
    title said "model" where it now says "graph". The old statement spoke
    of "a causal model" throughout, and said "each model holds only for
    its own case". Status unchanged: the promote_when is not met.
warrant: interpretive
defeated_if: >-
  A reason, not itself the manipulation postulate, for holding that the
  graph of the let-go system misdescribes the causal relations of that
  system while it is let go; or a single graph over variables, for the
  settled system, that is right under both holding and letting go.
tags:
- causality
- philosophy-of-science
date: '2026-12-22'
presupposes:
- THEORY-2700
source:
- LIT-4357
summary: >-
  Weinberger (2021), [LIT-4357](../literature.d/LIT-4357.md), read in [NOTE-2599](../notes.d/NOTE-2599.md). Argued from a gas
  under a piston, against Dash and Druzdzel. The sharp edge: it does not say
  a model may be wrong about interventions within the system it applies to.
  An intervention that stops the system settling makes another system. The
  paper's dynamic model lacks the friction that settling needs, a gap that
  is easily filled.
---

# THEORY-2697: Failing some interventions does not make a causal graph inadequate

## Source

Weinberger (2021), [LIT-4357](../literature.d/LIT-4357.md), read in [NOTE-2599](../notes.d/NOTE-2599.md).

## What was actually shown

- **Two orders from one system.** Pin the volume of a gas and volume causes
  pressure. Free the piston and pressure, set by the load, causes volume.
  One dynamic model yields both.
- **The case against the postulate.** The free-piston model is wrong about
  pinning. The pinned model says nothing about release. The paper holds the
  difference to lie in the formalism, which has an operator for one action
  and not for the other.
- **What is kept.** A model must still predict interventions on the
  variables whose relations it states.

The difference of orders is derived. That the models are on a par is argued.
It would fail if there were a neutral ground for preferring one.

## What this does not say

- **That no equilibrium model covers both cases.** A set of settled
  equations does, once it is said which equation gives way ([NOTE-2600](../notes.d/NOTE-2600.md)).
  Weinberger does not make this restriction to graphs. It is the filer's.
- **That any failed prediction can be excused.** The excuse is for
  interventions that stop the system from settling, and the dynamic model
  says which those are.
- **That equilibrium data suffice.** They do not show which variables must
  be left free.
- **That every self-regulating system settles.** The paper's own equations,
  without friction, do not ([NOTE-2599](../notes.d/NOTE-2599.md)).

## Connections

- **[THEORY-2700](THEORY-2700.md) (presupposed).** Dash's result, which this account keeps, is
  what gives the settled model its false predictions. In the paper read for
  it Dash calls the settled order correct at its time scale, so the dispute
  is narrower than this paper's account of his thesis suggests.
- **[THEORY-2699](THEORY-2699.md).** Reads settled equations causally and denies that the graph over
  variables is a causal graph. One set of equations covers both of this
  account's cases, though not every intervention ([NOTE-2600](../notes.d/NOTE-2600.md)).
- **[THEORY-2698](THEORY-2698.md).** Presupposes this account: it treats the governor's
  equilibrium model as causal although fixing engine speed breaks it.
- **[THEORY-138](THEORY-138.md).** Consistent. The paper takes over the interventionist
  notion of a cause and denies a further demand on models.
