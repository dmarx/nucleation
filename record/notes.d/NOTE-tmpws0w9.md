---
status: Read
paper: LIT-tmptacb5
title: 'Weinberger — Homeostasis and causal control'
version: 1
history:
- version: 1
  date: '2026-12-22'
  note: >-
    Read on 2026-12-22 by the filer, not a delegated reader, from the
    publisher's open-access HTML (CC BY 4.0). Read in full: every section,
    the equations and the footnotes. The figures were read from their
    captions and the text, not looked at. The cited works were not opened,
    Beltrami's and Pontryagin's derivations among them. Checked by the
    filer: the equilibria of equations 13, 19 and 20, by algebra and by
    simulation at three workloads, with and without an integral term.
    Every quotation below checked by script against the text.
date: '2026-12-22'
summary: >-
  The Watt governor, modelled causally at two time scales, does not hold
  engine speed constant. Its feedback loop makes steam supply match
  workload, a relation that intervening on engine speed would destroy.
  The filer's check: the matching follows from equilibrium alone, so an
  integral controller has it too while holding speed at its setpoint, and
  the paper's contrast of matching with fixing is narrower than stated.
bears_on:
- THEORY-138
- CLAIM-478
- QUESTION-440
- THEORY-1706
- THEORY-2221
- CLAIM-528
- CLAIM-tmp0x046
---
<!-- pattern-ok-file: retired-citations, THEORY-1706, THEORY-2473 — Proposed; this reading's own filing and accounts it bears on or names, nothing here rests on them -->

# NOTE-tmpws0w9: Weinberger — Homeostasis and causal control

## Contribution

The paper derives a dynamic causal model of the Watt governor from its
differential equations, and an equilibrium model from that. The equilibrium
model shows an arrow from workload to steam supply that the textbook
treatment leaves implicit. From it the paper argues that control is not a
kind of intervention, and that homeostasis is not the holding of quantities
at fixed values.

## Key insight

A loop that settles fast leaves behind a relation between the things it
connects, and that relation is what the device is for. The governor lets
engine speed move so that steam can follow load. Hold the speed still from
outside and the relation is gone. "Higher-scale causal control is not about
keeping lower-scale conditions constant, but rather enabling them to adjust
as necessary to yield the higher-scale relationship."

## Assumptions

- **Causal ordering (Simon 1953; Iwasaki and Simon 1994).** What causes what
  is the order in which a set of equations can be solved, given which
  variables are exogenous. The choice of exogenous variables is an input.
- **The system reaches a stable equilibrium.** The equilibrium model applies
  only under that condition.
- **Separated time scales.** The arm angle θ is taken to settle before the
  engine speed ω, which equilibrating them in that order requires.
- **A proportional controller.** Steam torque depends on arm angle alone.

## Key results

- **The bathtub.** Away from equilibrium the drain size K causes outflow. At
  equilibrium outflow depends only on inflow, and K changes depth and
  pressure instead. "Nevertheless, both models accurately represent the
  causal relationships at their respective timescales."
- **Where the equilibrium model fails.** "Fixing the value of any variable
  on the self-regulating loop" stops the system from equilibrating. The
  paper keeps the model and drops Dash and Druzdzel's manipulation
  postulate, that a causal model be valid under interventions on all its
  variables. That argument is from Weinberger (2021).
- **The governor.** I ω′ = P₁ − P (equation 19), with P the load torque and
  P₁ the steam torque, which depends on θ, which depends on ω. At
  equilibrium P causes P₁, which determines θ and ω. Only P, g and l are
  suitable targets of intervention.
- **Speed is not constant.** Equilibrium ω falls as P rises. "[S]table ≠
  constant", in the paper's words.
- **Fixing against matching.** "[T]he governor should be understood not as
  fixing a quantity, but as creating a matching relationship."
- **Setpoints.** A proportional controller settles at a speed that depends
  on load, and "there is nothing internal to the governor corresponding to
  its “desired” speed". An integral controller accumulates past error, can
  reach its setpoint, and must "somehow internally track" it.
- **Allostasis.** Matching supply to demand is the role proponents of
  allostasis (Sterling) stress, and the governor already plays it.
- **An engineering approach to causal inference.** Existing methods
  represent systems that are found; these models could guide building
  systems that have a wanted causal relation. This is a proposal.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Equilibrium engine speed depends on workload under a Watt governor | strong | the model's equations; the filer's algebra and simulation agree |
| C2 | Clamping a variable on the loop destroys the workload-to-steam relation | strong | equation 19: a clamped ω no longer responds to P₁ − P |
| C3 | Control and intervention can be mutually exclusive | moderate | C2, if "intervention" means a lasting clamp |
| C4 | The governor's matching role requires that it lack a setpoint | weak | asserted; true of a proportional device, false of control in general (see Limitations) |
| C5 | Homeostasis coordinates energy needs and does not hold values fixed | moderate | by analogy with the governor and from Sterling, and Bechtel and Bich; no physiological system is modelled |

## Concepts

- **Dynamic causal model** — a causal graph that includes time derivatives,
  with integration drawn as an arrow. Not the "dynamic causal modelling" of
  neuroimaging.
- **Equilibration** — setting a variable's derivatives to zero, deleting the
  equations into it, and solving again for the causal order.
- **Clamp intervention** — one that "holds a variable's value fixed
  indefinitely through time".
- **Fixing / matching** — using a feedback loop to keep a quantity fixed,
  against using it to make a stable longer-scale relation.

## Connections

It applies Weinberger (2021), [LIT-tmpxfjpx](../literature.d/LIT-tmpxfjpx.md), on when an equilibrium model applies,
and Weinberger (2020) on near-decomposability, not held. Its models are
Iwasaki and Simon's (1994), [LIT-tmpeeq0a](../literature.d/LIT-tmpeeq0a.md). It takes its history of
homeostasis from Bechtel and Bich (2024), [LIT-tmpo2b64](../literature.d/LIT-tmpo2b64.md), and its call to look at
a mechanism within its organism from Bich and Bechtel (2022), [LIT-3535](../literature.d/LIT-3535.md),
registered and unread, whose expected account is [THEORY-2473](../theory.d/THEORY-2473.md). Simon's
architecture ([LIT-905](../literature.d/LIT-905.md)) is the ancestor of both the ordering method and the
time-scale argument.

## Bearing on the record

- **[THEORY-138](../theory.d/THEORY-138.md) (a limit it draws out, not an objection).** On Woodward's
  account X causes Y if some intervention on X would change Y. The paper
  adds that a true causal model can fail under interventions on its own
  variables, and that a model of the shorter time scale says which. It says
  the discussion "does not rebut any interventionist commitment", since the
  account already restricts itself to a range of interventions.
- **[CLAIM-478](../claims.d/CLAIM-478.md) (an instance, not independent evidence).** The governor is a
  worked case of a fast loop whose settled relation, P₁ = P, constrains the
  system at the longer scale. The mechanism is the same reduction the claim
  already rests on, so nothing is written as support. What it adds is a
  condition: the relation lasts only while the fast variables stay free to
  move.
- **[QUESTION-440](../questions.d/QUESTION-440.md) (bears on what gives a slow relation its direction).** The
  settled relation P₁ = P is symmetric. On this paper it runs from load to
  steam because load is exogenous, not because load is slow. That is a
  reason to look for authority in what a process is independent of, and not
  in its rate. The paper leaves open what fixes the direction: the
  conditions "call for future research".
- **[THEORY-1706](../theory.d/THEORY-1706.md) (a condition on its proposal).** Levin would have medicine
  rewrite the setpoints tissues pursue. On this paper only a controller that
  tracks its error, as integral control does, has a setpoint to rewrite. A
  proportional one settles where load and gain put it, and one changes that
  by changing the mechanism. Which kind a tissue is becomes a prior
  question. Applying it to tissues is the filer's step.
- **[THEORY-2221](../theory.d/THEORY-2221.md) (a contrast).** Bich and colleagues put feedback in the
  constitutive regime and keep "regulation" for a decoupled second-order
  subsystem. This paper finds in plain feedback part of what allostasis is
  meant to add. The two agree that negative feedback is not the whole of
  regulation and draw the line in different places. The governor has no
  second-order subsystem, so on [THEORY-2221](../theory.d/THEORY-2221.md) it does not regulate.
- **[CLAIM-528](../claims.d/CLAIM-528.md) (a neighbour, consistent).** That claim makes the line between
  causation and constitution depend on time resolution. Here the causal
  order itself depends on it: K causes outflow at one minute and not at ten.
  The paper says its scales do not raise the overlap of variables that
  drives the constitution debate, so it is not evidence for the claim.

- **[CLAIM-tmp0x046](../claims.d/CLAIM-tmp0x046.md) (supports its third step; its second limits this paper).** The
  claim was filed from this reading. The paper argues independently that a
  clamp ends the matching. Its statement that matching requires the lack of
  a setpoint is what the claim denies.

## Limitations

The first two are the filer's findings, not the author's.

- **Matching does not need the lack of a setpoint.** The paper says the
  governor's steam-regulating role "requires that it does not have a
  setpoint in the way that integrated governors do". But matching is
  equation 19 at rest: ω′ = 0 gives P₁ = P for any controller that
  stabilizes the engine. Add an integral term, as in equation 23, and at
  equilibrium P₁ = P still holds while ω returns to its setpoint. In
  simulation at P = 3, 5 and 7, the proportional governor settled at ω =
  11.07, 9.90 and 9.04, and with the integral term at 10.00 each time, with
  P₁ = P in all six runs. So one loop can fix and match together, and
  matching does not distinguish the governor from cruise control. What
  stands is that ω must be free to move during the transient, which is why
  a clamp destroys the relation and a setpoint does not.
- **The weak dependence is not due to the square root.** The text says ω
  depends inversely on the square root of P. By equation 21 it is the
  square root of F, which is P plus a constant, α cos θ₀ − P̄₁. How flat ω
  is depends on the size of that constant against P, and so on the gain α.
- **The puzzle over θ₀ may not be one.** The paper takes θ = θ₀ at every
  equilibrium and concludes that θ₀ and P̄₁ must shift with workload. Read
  as one fixed reference point on the line of equation 20, they can be true
  constants: then θ = θ₀ only at the load where P = P̄₁, and equation 21 is
  unchanged. The simulation used them so. Whether Beltrami meant that was
  not checked.
- **No biological system is modelled.** The step to homeostasis is an
  analogy, and the paper says feedforward control may not fit it.
- **"Intervention" is narrowed to a lasting clamp.** Changing the load, or a
  brief push on ω, is also an intervention and leaves the loop working.

## Open questions

- What decides which way a settled symmetric relation can be used? The paper
  names this for future work.
- Do physiological regulators track their error, as integral control does?
  That would decide which of them have setpoints in the paper's sense.
