---
status: Read
paper: LIT-tmp5yqv1
title: 'Blom, van Diepen & Mooij — Conditional Independences and Causal Relations Implied by Sets of Equations'
version: 1
history:
- version: 1
  date: '2026-12-23'
  note: >-
    Read on 2026-12-23 by the filer, not a delegated reader. Source: arXiv
    2007.07183v2, 60 pp., read in full by pdftotext, appendices and proofs
    included; figures seen only as extracted labels. The JMLR version (62
    pp.) was compared by script and its new or reworded sentences read. The
    comparison was cut short before listing what the JMLR version dropped.
    The passages relied on here were looked up in it and stand. Checked by
    the filer: the bathtub's orders and which interventions commute, by
    enumerating all 31 sets of variables; Table 2, by solving; and two ways
    of holding the depth, by integrating the dynamic equations. The general
    proofs were read, not reworked. Every quotation checked by script.
date: '2026-12-23'
summary: >-
  Settled equations say what interventions do, provided one says which
  equation the intervention replaces. The graph over variables that
  discovery algorithms learn does not say, and so misleads. Holding a
  bathtub's depth by adjusting gravity leaves outflow following inflow;
  holding it with a hose does not. This reached a defeat condition of
  [THEORY-tmp3gzvz](../theory.d/THEORY-tmp3gzvz.md), since narrowed.
bears_on:
- THEORY-tmp3gzvz
- THEORY-tmp8pl4u
- THEORY-tmpvvxcf
- CLAIM-tmp0x046
- THEORY-138
---
<!-- pattern-ok-file: retired-citations THEORY-tmp3gzvz — Proposed; an account of the same pull request that this reading bears on -->

# NOTE-tmplyj31: Blom, van Diepen & Mooij — Conditional Independences and Causal Relations Implied by Sets of Equations

## Contribution

Simon's causal ordering takes a set of equations and finds the order in
which they can be solved. The paper proves what that order does and does not
say. It separates two graphs that earlier work, Iwasaki and Simon's and
Dash's included, ran together as "the causal graph".

## Key insight

In a set of equations no equation belongs to a variable. To hold a variable
fixed, some equation has to give way, and which one makes a difference. A
graph with variables alone cannot say which.

## Assumptions

- **Unique solvability**, cluster by cluster, before and after the
  intervention. For a dynamic system this means it settles to one
  equilibrium both times.
- **Which variables are exogenous is given.** It is the only causal
  knowledge put in, and it fixes the direction of the rest.
- **Exogenous variables are independent and random.**

## Key results

- **Two graphs.** The Markov ordering graph has variables only. Its
  separations imply conditional independences (Theorem 17). The causal
  ordering graph also has the equations, in clusters with the variables they
  settle. It gives the effects of changing an equation (Theorem 20) and of
  fixing a whole cluster (Theorem 23).
- **The learned graph is the first one.** Dash's simulation recovered the
  Markov ordering graph: "It is no surprise". The paper concludes that it
  "does not have such a straightforward causal interpretation".
- **Two ways to fix the depth** (Example 14, Table 2). Adjust gravity so the
  depth stays put, and pressure and outflow do not change. Add a hose that
  keeps the depth put, and both do. Only the first matches cutting the arrow
  into depth.
- **What fails to commute** (§6.3). Setting the derivatives to zero commutes
  with interventions, if each equation keeps its label. What fails is the
  further step to the graph over variables. For the bathtub, "exactly three"
  of the basic interventions Dash considers survive it: fixing the drain,
  the inflow, or the other three variables together.
- **Limits of the equations too.** Fix the outflow at a value other than the
  inflow, with the depth equation left in place, and there is no equilibrium.
- **An extension.** The algorithm is made to work for sets with more
  equations than variables, or fewer.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | The two graphs encode different things | strong | proofs; Table 2, reproduced by the filer |
| C2 | The graph over variables is not a causal graph | moderate | shown for the bathtub; as a general matter, that it need not be one |
| C3 | Equilibrating to labelled equations commutes with interventions | strong for the bathtub | checked by the filer; the general case is cited to other papers |
| C4 | Three basic interventions commute with the mapping to the graph | strong | the filer's enumeration of all 31 sets agrees |

## Concepts

- **Perfect intervention** — here, on a variable and an equation: the
  equation is replaced by one that sets the variable.
- **Soft intervention** — an equation is changed and keeps its variables.
- **Cluster** — variables that must be solved together, with the equations
  that settle them.

## Connections

It builds on Iwasaki and Simon ([LIT-tmpeeq0a](../literature.d/LIT-tmpeeq0a.md), unread) and corrects how Dash
(2005), [LIT-tmprnf3f](../literature.d/LIT-tmprnf3f.md), describes his result. Weinberger (2021), [LIT-tmpxfjpx](../literature.d/LIT-tmpxfjpx.md),
cites it as denying a causal reading to equilibrium and dynamic models
alike. This paper denies one to the graph over variables. It gives settled
equations a causal reading, and nowhere denies one to dynamic models.
Weinberger cites Blom and Mooij (2021) for the same view; that paper was not
read.

## Bearing on the record

- **[THEORY-tmp3gzvz](../theory.d/THEORY-tmp3gzvz.md) (reached a defeat condition, and narrowed it).** Version 1 of that
  account named as a defeat condition "a single equilibrium model that is right under both holding
  and letting go". One set of labelled settled equations is. Solved as it
  stands it gives the let-go bathtub, and with the depth equation replaced
  it gives the held one. Weinberger's piston goes the same way: replace the
  balance of forces with a fixed volume, and pressure follows from the gas
  law. That application is the filer's. Three things limit it. The labels
  come from the dynamics and not from settled data. No single graph over
  variables does it, and those are the models Weinberger discusses. And the
  equations also fail where fixing a variable leaves no equilibrium, so a
  demand to be right about every intervention still cannot be met. The
  thesis in the title survives. The argument that one must choose between
  two models, each for its own case, does not survive for equations.
- **[THEORY-tmp8pl4u](../theory.d/THEORY-tmp8pl4u.md) (supports it, and showed its statement too broad).** Fixing
  the inflow changes the settled outflow in the causal ordering graph, so
  the longer-scale relation is causal on this account too, and without the
  argument of [THEORY-tmp3gzvz](../theory.d/THEORY-tmp3gzvz.md). But the statement then said that holding a loop
  variable fixed destroys the relation. Held by the hose, it does. Held by
  gravity, it does not: in the filer's integration, raising inflow from 0.5
  to 0.8 left the depth at 1.0 and raised outflow to 0.8. The loop is then
  rerouted and not cut. The account's `defeated_if` already asked for the
  loop to be cut, and its statement now does.
- **[THEORY-tmpvvxcf](../theory.d/THEORY-tmpvvxcf.md) (an independent author's case; met its promote_when).**
  Table 2 and Figure 13 show the learned graph mispredicting what fixing the
  depth does. It is the same bathtub, so this confirms the derivation and
  adds no second system. The account's first wording placed the failure in
  settling, which this paper rejects. Fixing and settling do commute for the equations,
  and the graph is where the prediction is lost.
- **[CLAIM-tmp0x046](../claims.d/CLAIM-tmp0x046.md) (the same line, drawn from the other side).** Gravity that
  adjusts until the depth returns to a set value is integral control: the
  depth is constant at rest and the matching holds. The hose is that claim's
  clamp. The claim derives this for a controller, and here it falls out of
  which equation is replaced.
- **[THEORY-138](../theory.d/THEORY-138.md) (an objection it appears to survive).** If fixing a variable
  is ambiguous, so might be "an intervention on X". Woodward's conditions
  settle this case. Gravity acts on pressure by a route that avoids depth,
  which M2 forbids, so it is not an intervention on depth with respect to
  pressure. The hose acts on depth first. The application is the filer's,
  and one case does not show that M1–M4 always pick one equation.

## Limitations

The first is the filer's point, not the authors'.

- **The order depends on how the equations are written.** Add the depth
  equation to the pressure equation and the set has the same solutions, but
  depth now has inflow and outflow among its parents. The graph is therefore
  read off a chosen form, in which each equation stands for a mechanism. The
  paper says that soft interventions assume feasible actions, and does not
  discuss rewriting.
- **"May" have an effect.** The theorems prove absence of effects. That an
  effect is present is shown for the bathtub, not in general.
- **Only whole clusters.** Other interventions need the equations changed
  and the order found again.
- **One worked physical system**, the same as Dash's.

## Open questions

- Can the labels that say which equation belongs to which variable be
  learned from settled data together with experiments?
- Do Woodward's conditions always single out one equation to replace?
