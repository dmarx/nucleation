---
number: 153
status: Active
title: 'Self-incoherence as monodromy over three contexts'
short_label: "Self fails round a cycle"
statement: >-
  Failure of a self to hold together across contexts is a monodromy around a
  cycle of contexts: any two locally consistent contexts glue, and the
  minimal model of the obstruction needs three
version: 1
history:
- version: 1
  date: '2026-10-11'
  note: >-
    Dual-filed from MOM-CLM-165 under ADR-037. Active here, in the
    abelian (circle-valued) case only, because the check was re-run
    independently on 2026-10-11. Gradient descent on the frustrated XY
    energy, from 60 random starts, matched the closed form
    min_k 3(1 − cos((2πk − Φ)/3)) to six decimals in all eight of MOM's
    settings, including the case 2π/3 that a careless branch choice
    gets wrong. On two contexts (one edge) the minimum was 0 for every
    random offset tried.
role: thesis
warrant: demonstrated
defeated_if: >-
  Two locally consistent contexts that agree on their overlap and still
  fail to glue (in the abelian setting), or a three-context cycle with
  zero monodromy whose frustrated energy has a positive minimum.
  Cover-dependence and nonabelian targets are named limits, not defeaters.
tags:
- mathematics
- self
- phenomenal-unity
date: '2026-10-11'
line: distributed-agency
works:
- organizational-origins-of-misalignment
uses:
- TERM-046
- TERM-045
summary: >-
  Dual-filed from [MOM-CLM-165](https://github.com/dmarx/mathematics-of-meaning/blob/main/record/claims.d/CLM-165.md) ([ADR-037](../decisions.d/ADR-037.md)). Model contexts (roles, personas,
  sub-agents) as a cover, and the offsets that reconcile neighbours as a
  cochain. A global section, one coherent self, exists exactly when the
  monodromy Φ around a cycle vanishes. Two contexts always glue, so
  compartmentalization needs a loop. The frustrated XY or Kuramoto energy
  finds the obstruction: its minimum is 0 exactly when Φ ≡ 0. Abelian
  case only; re-checked here.
complements:
- CLAIM-197
- CLAIM-198
- CLAIM-196
- CLAIM-347
- CLAIM-368
- CLAIM-534
- CLAIM-618
---
<!-- pattern-ok-file: retired-citations CLAIM-163 — Proposed; the open objection this result partly answers -->

# CLAIM-153: Self-incoherence as monodromy over three contexts

## The claim

From [MOM-CLM-165](https://github.com/dmarx/mathematics-of-meaning/blob/main/record/claims.d/CLM-165.md). Take the ways of being as a torsor under a group G, with
α_ij ∈ G the offset that reconciles context i with context j. On a
three-context cycle whose triple overlap is empty, the monodromy
Φ = α₁₂ + α₂₃ + α₃₁ ([TERM-046](../terms.d/TERM-046.md)<!-- ref::uses: TERM-046 -->) is the Čech H¹ class. A global section, one coherent
self ([TERM-045](../terms.d/TERM-045.md)<!-- ref::uses: TERM-045 -->), exists if and only if Φ = 0. With a two-set cover the nerve is an
edge, so H¹ vanishes, and two locally consistent personas that agree on
their overlap always glue. Compartmentalization, where every pair is fine
and no whole is consistent, is a loop phenomenon.

The frustrated XY energy D(θ) = Σ[1 − cos(θ_j − θ_i − α_ij)] has a minimum
in closed form, min_k 3(1 − cos((2πk − Φ)/3)), which is 0 exactly when
Φ ≡ 0 mod 2π.

## Why this record holds it

It is re-checked (history note). It also answers, in part, an objection this
record left open. [CLAIM-163](CLAIM-163.md) says "synchronization" of a self's parts
lacks a coupling, an order parameter and transitions. Here a self's unity is
literally a phase-synchronization problem: phases θ_i, couplings with
offsets α_ij, and a global minimum that is zero or not. That holds within a
model of contexts, not of interests over time. That bearing is this record's.

## What it does not say

- **That the energy measures how dissociated someone is.** D_min depends on Φ
  only up to a half-turn and is capped at 1.5. The obstruction class is the
  invariant. The energy is a bounded readout of it. [MOM-CLM-165](https://github.com/dmarx/mathematics-of-meaning/blob/main/record/claims.d/CLM-165.md) says so.
- **Anything about nonabelian targets**, where the monodromy is
  order-dependent and there is no closed form.
- **That the result is cover-independent.** Only the cover-dependent readout
  has been computed, and refining three contexts into six can redistribute
  the frustration. MOM leaves this open, and so does this record.

## Note of 2026-10-18: the same minimal obstruction for update demands

The exchange of 2026-10-17 built an ordinal account of frustration among an
organization's demands ([CLAIM-347](CLAIM-347.md), [TERM-060](../terms.d/TERM-060.md)): demand i accepts a
set A_i of transformations, and the jointly satisfiable sets form a
downward-closed complex. A37 named this claim "the most direct existing
Nucleation connection". The shape is the same as here: pairs can be fine
and a whole not. For local improvement demands on a learner, A_i = {d :
g_iᵀd < 0}, three unit gradients at 120° are pairwise jointly improvable
(no two are antiparallel) while no d improves all three, since their sum is
zero. Pairwise non-conflict (every g_iᵀg_j ≥ 0) rules frustration out. So
among non-antiparallel demands the minimal obstruction needs three, as
here. This is the shape only. Set incompatibility supplies no torsor and no
cycle class, and A37: "Not every optimization conflict has a cohomology
class." The two senses of frustration are kept apart in [TERM-060](../terms.d/TERM-060.md).

## Note of 2026-11-07: the frustrated triangle in A12, from "Individuation, Possibility, and Disposition"

A12 §2.3 of the exchange (2026-11-06 to 07) studies three phase demands: A and B in phase, B and C in phase, C and A in antiphase (offsets 0, 0, π). That is this claim's three-context minimal obstruction at Φ = π. A's compromise configuration (0, π/3, 2π/3) has energy 3/2, which is this claim's closed form min_k 3(1 − cos((2πk − Φ)/3)) at Φ = π. The reader reran it: gradient descent from 60 random starts always ends at 1.5, with two mirror minima (k = 1, 2) and each edge violated by π/3. A did not cite this claim, and A12 §2.4 calls the circle-valued case "a natural next step", though the record holds it here and in [THEORY-1082](../theory.d/THEORY-1082.md). Supports; no status change.

## Note of 2026-11-07: two contexts can suffice outside a sheaf, from "Individuation, Possibility, and Disposition"
<!-- pattern-ok-block: retired-citations CLAIM-623, CASE-224 — filed from the same exchange, Proposed -->

In the exchange "Individuation, Possibility, and Disposition" (2026-11-06 to 07; https://chatgpt.com/share/6aee7a9b-f13c-83e9-a865-6a29c2c3ff7e), A29 §4 gives a presheaf of realizable observations in which two contexts that agree on their overlap fail to glue ([CASE-224](../cases.d/CASE-224.md), [CLAIM-623](CLAIM-623.md)). This claim's result, that two contexts always glue and an obstruction needs three, is for its torsor sheaf and stands. The case shows only that outside a sheaf two contexts can suffice. No status changes.

## Note of 2026-11-22: Bačić, Schaub, Kurths and Witthaut, read
<!-- pattern-ok-file: retired-citations THEORY-2247, CLAIM-935 — Proposed; filed by LEAD-023 -->

Bačić and colleagues ([THEORY-2247](../theory.d/THEORY-2247.md); [NOTE-2338](../notes.d/NOTE-2338.md); [LIT-2253](../literature.d/LIT-2253.md)) generalize the cycle condition this claim uses, "the accumulated phase differences around each independent cycle must be equal to an integer multiple of 2π", to phases on cells of any dimension, as A said at A12. Their couplings carry no offsets, so their case is this claim's Φ = 0. What they add bears on the energy readout: with zero monodromy, stable states of nonzero winding exist once a cycle has five or more units. [CLAIM-935](CLAIM-935.md) draws the consequence: this claim's statement about the minimum holds for the global minimum, and on five or more contexts a local minimization can stop at a twisted state of positive energy with no obstruction present (checked numerically). On three contexts, this claim's minimal model, the readout is safe. It also gives the cover-refinement point under "What it does not say" a concrete form. Qualifies the readout, not the claim; no status change.

## Note of 2026-11-22: Manik, Timme and Witthaut, read
<!-- pattern-ok-file: retired-citations THEORY-2248 — Proposed; filed by LEAD-023 -->

Manik, Timme and Witthaut ([THEORY-2248](../theory.d/THEORY-2248.md); [NOTE-2339](../notes.d/NOTE-2339.md); [LIT-2267](../literature.d/LIT-2267.md)) give the graph case of the Bačić reading above. They split phase locking as this claim splits coherence: a linear local condition (flow conservation at each node) whose solutions differ by cycle flows, and a global condition, "the phase differences over every simple cycle ... must add up to an integer multiple of 2π". Their rings with four or fewer nodes have one stable locked state, which corroborates [CLAIM-935](CLAIM-935.md)'s threshold. Their "geometric frustration" (Definition 8: conserved flows exist, consistent phases do not) has no offsets on the couplings and is a third sense beside this claim's monodromy and [TERM-060](../terms.d/TERM-060.md)'s; it is not this claim's obstruction. No status change.

## Note of 2026-11-22: Battiston and colleagues, skimmed

Background from Battiston and colleagues' review ([NOTE-2348](../notes.d/NOTE-2348.md), skimmed; [LIT-2239](../literature.d/LIT-2239.md)). Its higher-order counterpart of this claim's frustrated energy is the simplicial Sakaguchi–Kuramoto model, where "Frustration may also be introduced ... by adding phase lags"; and in the topological Kuramoto model synchronization lives on the harmonic modes localized on the complex's holes. Nothing in it tests this claim; no status change.

## Note of 2026-11-26: tautology, and where the content is

<!-- pattern-ok-block: retired-citations CLAIM-1435 — new; the claim this note points to -->

Applied to presented selves in [CLAIM-1435](CLAIM-1435.md): roles consistent on every
pairwise meeting occasion, with no global presentation around a cycle of
three contexts, checked on a parity toy
(scratch/studies/contextual-self/triangle.py). Opening any one overlap
restores a global presentation. That is this claim's "the minimal model of
the obstruction needs three", stated for social contexts. No status change.
