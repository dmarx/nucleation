---
number: 124
status: Open
formerly:
- QUESTION-tmp82n3z
title: 'When do conferral dynamics turn a transient conflict among an organization''s demands into a persistent regime of frustration, and can the condition be stated in an architecture-sensitive update geometry such as modular duality''s?'
version: 2
history:
- version: 2
  date: '2026-11-04'
  note: >-
    Vocabulary only, under ADR-070: "endorse" in TERM-053's sense now
    reads conferral (TERM-103) or grant (TERM-101). The
    content is unchanged.
tags:
- self-governance
- loss-landscapes
- complex-systems
date: '2026-10-18'
line: distributed-agency
summary: >-
  A33's proposed next result, U33 of the exchange of 2026-10-17, after the
  owner asked whether "the modular duality program might be useful to us
  here": "characterize frustration in a modular update geometry, then ask
  when the dynamics of endorsement convert a temporary optimization
  conflict into a persistent organizational regime." The record has the
  static parts, the residual and its certificate ([CLAIM-365](../claims.d/CLAIM-365.md)) and the
  structural/governance split ([CLAIM-357](../claims.d/CLAIM-357.md)), and a linear capture
  threshold ([CLAIM-330](../claims.d/CLAIM-330.md)). It has no dynamics joining them. An answer gives
  a condition on the coupling of conferral to demands under which
  governance-induced frustration persists after the conflict that started
  it is gone, and says whether the update geometry enters it.
---
<!-- inactive-ok-file: CASE-317 — Proposed or new; cited in the note of 2026-11-22 -->
<!-- inactive-ok-file: TERM-053 — Superseded by ADR-070 (conferral, TERM-103; grant, TERM-101); cited as the term of its time -->

# QUESTION-124: When do conferral dynamics turn a transient conflict among an organization's demands into a persistent regime of frustration, and can the condition be stated in an architecture-sensitive update geometry such as modular duality's?

## Why it is a question

The owner, at U33: "also, I'm wondering if the modular duality program
might be useful to us here." A33 took it up through Bernstein and
Newhouse's modular duality ([ANTH-LIT-438](https://github.com/dmarx/anthology-of-the-sota/blob/main/record/literature.d/LIT-438.md), read in the anthology, where
[ANTH-THEORY-024](https://github.com/dmarx/anthology-of-the-sota/blob/main/record/theory.d/THEORY-024.md) holds that orthogonalizing an update is dualizing it). A
modular norm says which parameter changes are large, so it fixes the
budgeted residual Φ_r and which modules are bottlenecks. A33 kept the
dualities apart: "a gradient is not an update, and an update is not an
endorsement", and "the mathematical duality map is not itself an
endorsement relation". A34 repeated it for the coupled update rule it
proposed, d = argmin [Σ w_i⟨g_i, d⟩ + (λ/2)‖d‖²_𝓜]: "the modular duality
map is not itself an endorsement mechanism".

A33's next result has two halves:

1. **Frustration in a modular geometry.** The static half is largely in
   hand. [CLAIM-365](../claims.d/CLAIM-365.md) gives Φ_r and its dual for any norm, a modular one
   included, and [CLAIM-366](../claims.d/CLAIM-366.md) says which parts survive a change of
   chart. What is open is A33 §3B's localization: whether frustration can
   be assigned to a layer or module, "whether a particular layer or
   subnetwork becomes a bottleneck through which several competing
   learning demands must pass".
2. **Persistence through conferral.** A33 §8: "a system may become
   trapped in a self-reinforcing frustration regime even though better
   alternatives remain available." In [CLAIM-357](../claims.d/CLAIM-357.md)'s terms, Γ stays
   positive while Φ ≤ 0, and stays so because the allocation of influence
   w_t is updated on outcomes the frustration itself produces.

The record holds the pieces of the second half but not the result.
[CLAIM-297](../claims.d/CLAIM-297.md) says authority updated on the interpretation it helped make
dominant can amplify without fidelity. [CLAIM-330](../claims.d/CLAIM-330.md), in [CASE-099](../cases.d/CASE-099.md)'s
linearization, gives the threshold βγ > (1 − α)(1 − δ) beyond which the
symmetric state is unstable, with no demands in the model. [TERM-020](../terms.d/TERM-020.md) names
the regime that generates the conditions for its own continuation.
[QUESTION-117](QUESTION-117.md) asks whether such coupled models do anything that opinion
dynamics with evolving influence cannot. A39's case study 2 proposed
adding demands and a feasible-update oracle to [CASE-099](../cases.d/CASE-099.md).

## What would count as an answer

A model with demands g_i, an update geometry, and influence weights w_t
updated by a conferral rule, and a condition, in its parameters, under
which a conflict present at t₀ and absent later (Φ ≤ 0 from some t₁)
leaves Γ bounded away from zero. Better still if the condition shows a
dependence on the norm: that a modular geometry and a Euclidean one give
different persistence for the same demands and the same conferral rule.
A negative answer would also count: that persistence is fixed by the
conferral rule alone and the update geometry never enters, which would
make modular duality irrelevant to this half.

## Note of 2026-11-22: A39's case study 2 run

[CASE-317](../cases.d/CASE-317.md) adds demands and a feasible-update oracle to [CASE-099](../cases.d/CASE-099.md), as [LEAD-081](../leads.d/LEAD-081.md) asks. It gives half of what this question counts as an answer: a model with demands g_i, a Euclidean update geometry and weights updated by a conferral rule, in which scoring by agreement captures influence and holds Γ ≈ 0.15 while Φ ≤ 0. It does not give the condition in the parameters, beyond a sweep showing capture set in between γ = 1 and 2 at every memory tried. Nor does it give a dependence on the norm. No status changes.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", U16 and A32-A34

The owner, at U16 of the exchange "Propose Executive Summaries" (ChatGPT,
2026-11-30), named "individuation (e.g. of obstructions) as a consequence
of rate differences", in a service that must "operate on a long enough
timescale to accumulate a portfolio of diverse consumers with competing
demands" ([CLAIM-tmp9vzzs](../claims.d/CLAIM-tmp9vzzs.md)). That is this question's transition, from
transient conflict to a persistent regime, set among a producer's consumers
rather than under conferral dynamics. A32 §3 and A34 §7.3 give a criterion
for when the persistent regime is one obstruction: a generating relation
that outlasts its manifestations and buys an intervention
([CLAIM-tmp9xli3](../claims.d/CLAIM-tmp9xli3.md)). [LEAD-tmpyqrq2](../leads.d/LEAD-tmpyqrq2.md) would measure where that crossover falls
against consumer turnover. None of this supplies the condition in an
update geometry that the question's second half asks for. The note is the
assistant's (Claude, in this session). No status change.
