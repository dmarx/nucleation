---
status: Read
paper: LIT-tmpxfjpx
title: 'Weinberger — Intervening and Letting Go'
version: 1
history:
- version: 1
  date: '2026-12-22'
  note: >-
    Read on 2026-12-22 by the filer, not a delegated reader, at the owner's
    "read Weinberger 2021", from the publisher's open HTML. Read in full:
    §§1–8, the appendix and the footnotes. The figures were read from their
    captions and the text, not looked at. Dash's dissertation, whose results
    the paper relies on, was not opened. Checked by the filer: the piston of
    equations 5–12, simulated with and without friction and with the volume
    pinned, at two loads. Every quotation below checked by script.
date: '2026-12-22'
summary: >-
  One dynamic model of a gas under a piston yields two causal models at
  equilibrium, one if the volume is pinned and one if it is let go. The
  paper argues neither is more adequate, so a causal model need not predict
  interventions on all its variables. The filer's check: the dynamic model
  has no friction and never settles, so letting go needs an assumption the
  paper does not state.
bears_on:
- THEORY-tmp8pl4u
- CLAIM-tmp0x046
- THEORY-138
- THEORY-1289
---

# NOTE-tmp61mug: Weinberger — Intervening and Letting Go

## Contribution

Dash (2003) showed that for some systems the causal model inferred from
equilibrium data gives false predictions about interventions, and concluded
that only the dynamic model is adequate. The paper keeps the result and
rejects the conclusion. The dynamic model does not choose between the two
equilibrium models; it shows when each applies.

## Key insight

An intervention can do two jobs. It can test a relation within a system, or
it can turn the system into another one to which a different model applies.
Pinning a self-regulating variable does the second. Taking the pin out is
just as much an action, and the do-operator has no way to write it down.

## Assumptions

- **Causal ordering** (Simon; Iwasaki and Simon), as in [LIT-tmptacb5](../literature.d/LIT-tmptacb5.md). Which
  variables are exogenous is an input.
- **Interventions as clamps.** They "fix the variable indefinitely and
  determine a new equilibrium", and are not passing shocks.
- **The system equilibrates when let go.** See Limitations.
- **Dash's class.** Systems with an indirectly self-regulating variable,
  one that influences its own higher derivatives through other variables.

## Key results

- **The example.** With volume pinned, volume and temperature cause
  pressure. With the piston free, pressure (set by the mass on top) and
  temperature cause volume. Both follow from one dynamic model, the first
  by the do-operator, the second by equilibration.
- **The operators do not commute, and need not** (§3). They bring the system
  to two different equilibria. That the orderings differ does not make one
  wrong, "as the models have different variables".
- **Against the manipulation postulate** (§5). Neither model tells you what
  the other action does. Only the free-piston model makes a false
  prediction, because only pinning has a formal operator: "this does not
  reflect a difference in the adequacy of the models, but rather a blind
  spot in the formalism".
- **What survives.** Adequate models must still predict interventions. The
  postulate errs in "requiring that one can intervene upon any variable in
  a causal model".
- **Interventions on parameters** (§6). Since no action is indisputably an
  intervention on the free gas's pressure, the arrow from pressure to
  volume is defended by varying temperature, set independently of pressure.
- **A use for dynamic models** (§7). They flag which variables of an
  equilibrium model must not be fixed, and which must not be let go.
- **Reach.** By Dash's results, harmonic oscillators, bodies in viscous
  media and inverting amplifiers belong to the same class.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | One dynamic model can yield two equilibrium models with different causal orders | strong | the piston, derived in the appendix; the filer's simulation agrees once friction is added |
| C2 | The two are on a par in adequacy | moderate | the symmetry argument of §5; see Limitations |
| C3 | The manipulation postulate should be rejected as an adequacy condition | moderate | follows from C2 |
| C4 | The free piston's pressure causes its volume at equilibrium | moderate | §6, by independence of temperature and pressure; the paper calls the matter subtle |

## Concepts

- **Manipulation postulate** — manipulating a variable will "at most break
  the arrows going into the manipulated variable".
- **Letting go** — ceasing to fix a variable and allowing it to reach steady
  state; what the equilibration operator represents.
- **Adequacy** — how a model must relate to its target system to count as
  "accurately describing the system’s causal relationships".

## Connections

It answers Dash (2003), [LIT-tmpxqxgz](../literature.d/LIT-tmpxqxgz.md), which could not be fetched, and Dash and
Druzdzel (2001), not held. What it says of Dash is its own report; his 2005
paper ([LIT-tmprnf3f](../literature.d/LIT-tmprnf3f.md), read in [NOTE-tmpyvtvx](NOTE-tmpyvtvx.md)) calls the settled model correct at its
time scale. The
framework is Iwasaki and Simon's ([LIT-tmpeeq0a](../literature.d/LIT-tmpeeq0a.md), unread). It notes that Blom
and colleagues ([LIT-tmp5yqv1](../literature.d/LIT-tmp5yqv1.md)) deny a causal reading to both kinds of model, and leaves the
dispute open. Read since, in [NOTE-tmplyj31](NOTE-tmplyj31.md), that paper denies it only to a graph
over variables.

## Bearing on the record

- **[THEORY-tmp8pl4u](../theory.d/THEORY-tmp8pl4u.md) (its author's premise, and a second worked system).** That account
  uses the equilibrium model of the governor as a causal model although it
  fails when engine speed is fixed. This paper is the argument that it may.
  The account no longer rests on it, since [NOTE-tmplyj31](NOTE-tmplyj31.md) found another route.
  The piston is also a second system with the structure the account
  describes: let go, pressure follows the load; pinned, it does not. That
  meets the letter of the account's `promote_when`, which accepts a second
  worked system. It is the same author's, and earlier, so the
  owner left the account Proposed until Dash's independent case was read.
- **[CLAIM-tmp0x046](../claims.d/CLAIM-tmp0x046.md) (supports its third step, and shows a condition at work).** The
  pinned piston is another loop that a clamp cuts. The claim's first step
  is conditional on the loop bringing the variable to rest, and the piston
  without friction shows why that condition is needed.
- **[THEORY-138](../theory.d/THEORY-138.md) (a limit it draws out, not an objection).** Woodward's
  account defines a cause by some intervention on it. This paper denies only
  the stronger demand, that a model be right about interventions on every
  variable in it, and calls itself "compatible with explicating causal
  relationships in terms of interventions".
- **[THEORY-1289](../theory.d/THEORY-1289.md) (a caution on how a clamp test is read).** That account
  infers from a clamp whether a part is needed for a phenomenon. Here a
  clamp on a self-regulating variable leaves a system with a different
  causal order. So relations seen under the clamp need not hold in the
  unclamped system. The inference to need is untouched. The application is
  the filer's.

## Limitations

The first two are the filer's findings, not the author's.

- **The dynamic model never settles as written.** Equations 5–12 give a
  mass on a gas spring, with acceleration set by the two forces alone and no
  friction. Its volume oscillates for ever. In simulation (kT = m = 1, unit
  area, start at V = 1.3) the volume kept swinging between 0.75 and 1.30 at
  a load of 1. With a friction term it settled at V = 1.00, and at V = 0.50
  for a load of 2, as the free-piston model says. The derivation sets the
  derivatives to zero and so assumes the settling. The paper notes that
  self-regulation is needed for a steady state; it does not say that it is
  not enough. The governor model of [LIT-tmptacb5](../literature.d/LIT-tmptacb5.md) does include resistance. The
  argument survives with friction added. Even without it, pressure matched
  the load on average over time.
- **A false prediction and a silence may not be on a par.** The symmetry
  of §5 sets a model that says something false about pinning beside one that
  says nothing about release. The better defence is the paper's own
  distinction in §1, between what a model says and which systems it applies
  to. On that distinction the free-piston model makes no false prediction
  about pinning either, because it no longer applies. Then the postulate
  fails for confusing scope with content, and the symmetry is not needed.
- **An equilibrium model does not flag its own limits.** The paper grants
  that this is a practical limitation: someone with equilibrium data alone
  cannot tell which variables to leave free.
- **One example is worked.** The generalization is taken from Dash.

## Open questions

- When is a physical action an intervention on a variable, and when a change
  of system? The paper treats this as mostly undiscussed.
- Are interventions on variables and on parameters interchangeable? Left
  open in §6.
