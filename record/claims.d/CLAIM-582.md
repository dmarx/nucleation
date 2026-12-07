---
number: 582
status: Active
formerly:
- CLAIM-tmpr4sof
title: 'Hard constraints cannot enlarge reach'
statement: >-
  Under a fixed dynamical model an added hard constraint cannot enlarge the
  set of admissible trajectories, so it cannot enlarge what some admissible
  path reaches or lower the least cost of reaching it; what it can improve
  is a property required of every path a disturbance or a given process may
  take, such as robustness or reliability, and a constraint that does more
  has changed the mechanism
version: 6
history:
- version: 2
  date: '2026-11-06'
  note: >-
    The robustness witness repaired and the claim promoted at the status
    review of 2026-11-06, at the status review's ruling (the owner
    delegated these rulings), under ADR-057. Against w ≡ 1 the feedback
    "u = −sign(y), with u = 0 at y = 0" has no Carathéodory solution from
    y = 0, so the witness held only for Filippov solutions, which the claim
    does not state. The Lipschitz feedback u = −sat(10y) keeps |y| ≤ 0.1
    under every |w| ≤ 1; the conclusion is unchanged. The new witness is
    checked in scratch/formal/claim582_witness.py, with the control w ≡ 2,
    re-run by the coordinator before the ruling. The claim has no premise,
    no objection is filed, and nothing in the record meets its defeater.
- version: 3
  date: '2026-11-19'
  note: >-
    Joins the work cost-structure-of-possibility (ADR-106), the
    owner's manuscript from the exchange "Topological protection
    explained": A43 §4.2 states its proposition, and §11 its third
    limit. No other change.
- version: 4
  date: '2026-11-22'
  note: >-
    A dated note: the regulatory corollary, filed as a claim resting on
    this one, from the exchange 'Explain First Contact RL' (2026-11-22).
    No other change.
- version: 5
  date: '2026-11-23'
  note: >-
    Joins the work governance-of-possibility (ADR-144), the owner's
    manuscript from the exchange "Explain First Contact RL": A48 §2 states
    its proposition, and §9.3 uses it for the redesigned route. No other
    change.
- version: 6
  date: '2026-11-25'
  note: >-
    Gains the line governing-possibility (atlas scope 14) under ADR-
    tmpd3ckn: the entry is in that scope's core fiber in the hyperarticle
    atlas v0.3 (scratch/atlas/atlas-v0.3.md), and each atlas scope is
    documented as a line. No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the inclusion or the witnesses: a fixed model and constraint
  sets K' ⊆ K under which some history admissible under K' is not
  admissible under K; a property that asks only that some admissible
  history exist (a reach, a viable reach) that is gained, or a least cost
  over admissible histories that falls, when K' replaces K in the same
  model; or a showing that the capped-disturbance or blocked-branch
  witness fails under the definitions stated. Not defeated by a redesigned
  mechanism that does better with fewer degrees of freedom, nor by an
  ideal constraint whose reaction forces lower a cost, both of which the
  claim counts as a change of model.
tags:
- mathematics
- control-theory
- agency
date: '2026-11-05'
line:
- realizability
- formal-apparatus
- governing-possibility
works:
- governance-of-possibility
- cost-structure-of-possibility
- atlas
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
complements:
- CLAIM-354
- CLAIM-567
- CLAIM-576
- CLAIM-589
bears_on:
- QUESTION-378
summary: >-
  A's proposal, from the pasted synthesis on constraint architectures
  (pasted by the owner on 2026-11-04, continuing the exchange on emergency
  readiness whose share link could not be fetched): "If K' ⊆ K, then
  Traj(K') ⊆ Traj(K)". It guards against reading the thesis that
  constraints enable freedom as monotone. The inclusion is immediate, and with it
  every property that asks only for some admissible history. What a
  constraint can improve is a property quantified over what a disturbance,
  a distractor or a given process may do, since removing their options
  weakens the requirement; two constructions show it. Anything more, as
  in Juarrero's enabling constraints, Hopkins's serial stacking or Dollar
  and Howe's hand, is a change of mechanism. The construction of the
  second half is the filer's. The wording is A's; adopting it is the
  owner's call.
---

# CLAIM-582: Hard constraints cannot enlarge reach

## The claim

A: "Under a fixed dynamical model, imposing an additional hard constraint
cannot enlarge the set of admissible trajectories. If K' ⊆ K, then
Traj(K') ⊆ Traj(K). We should not claim otherwise. The more interesting
statement concerns changing the mechanism."

**The inclusion.** Fix a model: the histories of state, input and
disturbance it allows. A hard constraint K is a condition on histories,
and Traj(K) is the set of allowed histories that meet it. If K' ⊆ K,
every history meeting K' meets K, so Traj(K') ⊆ Traj(K). Nothing more is
needed.

**What follows at once.** Any property that asks only that some admissible
history exist is monotone under the inclusion:

- the reachable set, the set of end states of admissible histories, can
  only shrink;
- so can the viably reachable set, which is the same with a viability
  condition added to K;
- the least cost of reaching a target, an infimum over admissible
  histories, can only rise or stay.

So the reachability dimension of [CLAIM-354](CLAIM-354.md) cannot grow under an added
constraint in a fixed model.

**What need not follow.** A property that asks something of every history
some other party may produce is not monotone the same way. Removing that
party's options weakens the requirement.

- **Robustness.** Take ẏ = u + w with |u| ≤ 1 and a disturbance |w| ≤ 2,
  starting at y = 0. The task: keep |y| ≤ 0.1 on [0, 1] whatever w does.
  No policy achieves it: against w ≡ 2, ẏ ≥ 1 and y(1) ≥ 1. Add the hard
  constraint |w| ≤ 1, a barrier that caps the disturbance. Then the
  feedback u = −sat(10y), with sat clipping to [−1, 1], is Lipschitz, so
  every disturbance gives a solution; it sets u = −1 where y ≥ 0.1 and
  u = 1 where y ≤ −0.1, so ẏ ≤ 0 above 0.1 and ẏ ≥ 0 below −0.1, and from
  y = 0, |y| never exceeds 0.1. The robust property, ∃π ∀w, is gained,
  while what the controller alone can reach is unchanged. Checked in
  scratch/formal/claim582_witness.py, which asserts the bound against
  eight disturbance laws and asserts that w ≡ 2 exceeds it.
- **Reliability.** [CLAIM-567](CLAIM-567.md)'s fork: a flat state branches into a path
  to the target and a path to a distractor, and unbiased actuation ends at
  the target with probability 1/2. A constraint that blocks the
  distractor branch leaves one admissible continuation, and the same
  actuation reaches the target with probability 1. Stern, Pinson and
  Murugan's sheets are the physical form: a designed folding motion
  competes with "an exponential number of ‘distractor’ folding" branches
  ([NOTE-1571](../notes.d/NOTE-1571.md)).

The reluctant writer ([CASE-013](../cases.d/CASE-013.md)) is the robust case. Blocking the
distracting websites shrinks what the writer can do, and it removes what
the distraction can do, so finishing the article holds against more of
what may happen. [CLAIM-354](CLAIM-354.md) records that the precommitment shrinks the set
while making the endorsed project realizable. This claim says why the
two are consistent: the set that shrinks is existential, and the gain is
in a universal property.

**Anything more is a change of mechanism.** By the contrapositive, if a
constraint makes some history possible that was not, the model was not
fixed. A: "A redesigned physical system can have fewer degrees of freedom
while providing better precision, lower control effort, more reliable task
completion, or greater robustness." And: "Kinematic freedom versus
Task-effective capability. They need not coincide." The readings show the
change of mechanism each time.

- **Juarrero's enabling constraints** ([THEORY-1335](../theory.d/THEORY-1335.md); [NOTE-1532](../notes.d/NOTE-1532.md)) "irreversibly
  link and couple previously separate ... entities". The result is a new
  system with its own state space, not the old one with K shrunk. So the
  account is consistent with this claim, and is not a counterexample to
  it.
- **Freedom and Constraint Topologies.** In the reading of Hopkins (2013),
  "In FACT, new freedom comes from stacking bodies in series, not from
  adding constraints" ([NOTE-1580](../notes.d/NOTE-1580.md)). In parallel, constraint spaces add and
  freedom spaces intersect, which is this inclusion; the freedom gained in
  series comes from added bodies.
- **Dollar and Howe's hand** ([NOTE-1575](../notes.d/NOTE-1575.md)). "An adaptive, underactuated hand
  has fewer actuators than degrees of freedom." Coupling eight joints to
  one input shrinks the shapes that can be commanded, and success under
  positioning error rises, the reading says, because contact selects the
  shape. The joints
  stay free. What changed is the actuation, and the property gained is a
  robust one.

## What it does not say

- **That constraints never help.** They can help with robustness and
  reliability, as the two constructions show, and a redesign with fewer
  freedoms can beat the original on every task measure.
- **That an ideal constraint never lowers a cost.** If the constraint is
  modelled with reaction forces that cost nothing, it changes the dynamics
  and not only the admissible set. A mass resting on a table needs no
  effort to stay at height. The claim counts that as a change of mechanism.
- **That a robust gain is free.** The capped disturbance and the blocked
  branch each also remove histories the controller might have wanted.
- **Anything about organizations.** A's organizational reading, that
  structure can make an organization more capable while it has fewer
  options, is an analogy. This claim fixes only which version of it is a
  theorem.

## Note of 2026-11-05: the resource-bounded realizability readings

The reading of Raussen ([NOTE-1581](../notes.d/NOTE-1581.md)), filed beside the pasted synthesis on resource-bounded realizability, supports the claim in a model of concurrent programs that share resources of given capacities. An artificial resource added to cut out doomed regions only removes states, and the spaces of directed paths to targets outside those regions are unchanged. That is the reader's reading of the model as stated. No status changes.

## Note of 2026-11-22: the regulatory corollary

A31 §4 of the exchange "Explain First Contact RL" (ChatGPT, 2026-11-22)
states this claim of regulation: adding a hard constraint "cannot expand
what is feasible" when everything else is fixed, though real regulation
often changes the dynamics. [CLAIM-1121](CLAIM-1121.md) rests on this claim and derives
the consequence for the compatibility complex of public demands. A pure
hard constraint on fixed dynamics can only shrink the complex, so relief
of the original demands needs a change of model. No status change.

## Note of 2026-11-24: the exchange 'Memes, Contracts, and Systemic Normativity', A11 and A13

<!-- inactive-ok-file: LIT-3215 — Deferred; registered from the exchange of 2026-11-24, unread -->

The exchange's integrating principle comes in two wordings. A11 §18: "A
constraint does not merely prevent something from occurring. By
restricting possible activity, it can enable organization that would
otherwise be unrealizable." A13 §II: "A constraint eliminates certain
trajectories while making other trajectories more reliably realizable."
Under this claim A13's wording holds as stated, since reliability is what
an added constraint can improve. A11's "would otherwise be unrealizable" holds only
where the constraint has changed the mechanism, and the exchange's own
examples are of that kind: a heuristic frees resources a bounded agent
spends elsewhere (A11 §9, "A heuristic makes some cognitive trajectories
more realizable by making others less available"), and natural frequencies
change the representation in which an inference is computed ("The
representational conditions under which the inference becomes realizable
have changed", A11 §9; [LIT-3215](../literature.d/LIT-3215.md)). Bearing: this claim qualifies the
principle; no entry is filed for the principle. The claim is unchanged.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A50 §3.11.5

A50 §3.11.5 (ChatGPT, 2026-11-30 to 2026-12-01) reads a constraint at two
levels. Of an organization acquiring a scheduling apparatus: "At the level
of the activities being scheduled, the apparatus imposes constraints upon
when those activities may occur. At the level of the encompassing
organization, the apparatus supplies a mechanism through which schedules
can be developed, communicated and maintained." "They need not contradict
one another." And: "The resulting change is not represented adequately by
removing histories from a fixed set while leaving the mechanisms and
resource costs unchanged. It introduces a different organization of
activity." The same for memory: "A schema constrains the configurations
through which information can be represented directly. Its acquisition
can nevertheless make previously expensive intellectual operations
affordable." A closes: "The effects must be assessed at the level relevant
to the declared capability."

What it supports: this claim's last clause. At the level of the scheduled
activities the model is fixed and the apparatus only removes histories, so
the inclusion holds. At the level of the organization, the apparatus is a
new mechanism, and its gain is [CLAIM-761](CLAIM-761.md)'s stored work. A reaches the
claim's "changed the mechanism" by a change of boundary: widening the
boundary to take in the apparatus is what makes the model not fixed. The
two readings are one move seen from two levels, and they reconcile this
claim with [CLAIM-761](CLAIM-761.md) without a new entry.

What it leaves open: A gives no criterion for which level a capability
claim is to be assessed at, beyond "the level relevant to the declared
capability", so a reader can choose the level that makes a constraint look
enabling. The assistant would propose adding a line to "What it does not
say" (the claim fixes what holds at a fixed level, not which level a
capability claim belongs to); that wording change waits on the owner. The
quotations are A's; the note is the assistant's (Claude, in this
session). No status change.
