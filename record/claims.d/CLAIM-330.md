---
number: 330
status: Active
formerly:
- CLAIM-tmpgnqqb
title: 'Only the meaning–influence loop breaks symmetry'
short_label: "Symmetry breaks by loop"
statement: >-
  In the coupled meaning–influence model linearized at its symmetric state,
  with each field stable alone and nonnegative couplings, the coupling
  destabilizes symmetry exactly when βγ > (1 − α)(1 − δ): only the loop can
  do it, and the direction that grows mixes meaning and authority
version: 3
history:
- version: 2
  date: '2026-11-04'
  note: >-
    Vocabulary only, under ADR-070: "endorse" in TERM-053's sense now
    reads conferral (TERM-103) or grant (TERM-101). The
    content is unchanged.
- version: 3
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-124, from the reading review of 2026-11-11, by
    question. The question lists it among "the pieces of the second
    half": the threshold βγ > (1 − α)(1 − δ) beyond which the coupled
    meaning–influence loop destabilizes the symmetric state, which is
    a condition on conferral dynamics for a persistent regime, without
    demands. No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation in CASE-099. Its bearing on CASE-092 is
  defeated by showing that the linearization does not describe that model
  near symmetry, for instance that γ is negative or zero in Regime A as
  built.
tags:
- complex-systems
- self-governance
date: '2026-10-16'
line:
- distributed-agency
works:
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
answers:
- QUESTION-241
grounds:
- CASE-099
complements:
- CLAIM-357
- CLAIM-408
- CLAIM-500
summary: >-
  A14 §2 of the exchange of 2026-10-16, checked. For J = [[α, β], [γ, δ]]
  with nonnegative entries and α, δ < 1, the leading eigenvalue exceeds 1
  iff βγ > (1 − α)(1 − δ). If either coupling is zero the eigenvalues are
  α and δ. The leading eigenvector is (β, λ+ − α), positive in both
  components. A partial answer to [QUESTION-100](../questions.d/QUESTION-100.md)'s "when the symmetric state
  is unstable", for the linearization only; it says nothing about the
  nonlinear attractors or about fidelity.
bears_on:
- QUESTION-124
---
<!-- pattern-ok-file: retired-citations TERM-053 — Superseded by ADR-070 (conferral, TERM-103; grant, TERM-101); cited as the term of its time -->


# CLAIM-330: Only the meaning–influence loop breaks symmetry

## The claim

The construction and its proof are [CASE-099](../cases.d/CASE-099.md). In brief: with
α, β, γ, δ ≥ 0 and α, δ < 1, λ+ = ½[(α + δ) + √((α − δ)² + 4βγ)] > 1
exactly when βγ > (1 − α)(1 − δ). When βγ = 0 the matrix is triangular
and its eigenvalues are α and δ. When β, γ > 0 the leading eigenvector
is (β, λ+ − α), with both components positive.

For [QUESTION-100](../questions.d/QUESTION-100.md) this says three things about the linearization of
[CASE-092](../cases.d/CASE-092.md). Capture, if it starts at symmetry, needs both arrows of
[CLAIM-297](CLAIM-297.md)'s circuit: authority shaping interpretation and interpretation
shaping conferral ([TERM-103](../terms.d/TERM-103.md)). Scoring operators independently of the dominant
interpretation (Regime B, γ ≈ 0) removes the coupling-driven
instability, whatever the memory of conferral. And the variable that
grows is neither a meaning nor an authority but a joint lean of both,
which is A14's "combined meaning–authority mode".

## What it does not say

- That the full model has this linearization: the signs and the size of
  γ in Regime A are assumptions about an unbuilt model.
- That the bounded nonlinear system has two captured attractors, or how
  far it hysteretically holds one.
- That capture costs fidelity, which is the rest of [CLAIM-297](CLAIM-297.md).
- That the mixed mode is an individual or a level. A14: "Feedback
  instability ⇏ Causal emergence ⇏ Historical individuality."
- That it is new mathematics. It is the standard instability condition for
  a nonnegative 2×2 linear map. Whether reflected-appraisal models
  already contain the circuit is [QUESTION-117](../questions.d/QUESTION-117.md).

## Note of 2026-11-07: a restatement that loosens the conditions, from "Individuation, Possibility, and Disposition"

A45 §VII restates the condition as "Under nonnegative coupling, with \(\alpha,\delta<1\), the symmetric state becomes unstable when" βγ > (1 − α)(1 − δ). The claim needs all four entries nonnegative. The reader's rerun (200,000 random draws) found no mismatch under the claim's conditions, and 33,115 under A45's wording; with α = δ = −0.9 and β = γ = 0.2 the map is unstable (spectral radius 1.1) though βγ = 0.04 < 3.61. A52 §9 states the conditions correctly. The claim stands; A45's restatement is wrong as worded.

## Note of 2026-11-22: the same form, one level up

[LEAD-015](../leads.d/LEAD-015.md) derived the two-institution version ([CASE-401](../cases.d/CASE-401.md), [CLAIM-1000](CLAIM-1000.md)). Coupling two of the built institutions, each stable alone, through nonnegative channels gives a 4×4 Jacobian whose symmetric state is unstable exactly when the round-trip gain of the loop between them exceeds 1: (θ + σ_E ω)(χ + σ_P ψ) > Δ_E Δ_P, the product of the cross-channel strengths against the product of the institutions' own margins, as βγ > (1 − α)(1 − δ) is the cross product against the fields' margins here. The general form, for nonnegative blocks of any size, is ρ(G_P C_PE G_E C_EP) > 1 with G_i = (I − J_i)⁻¹. The claim is unchanged.

## Note of 2026-11-24: the exchange 'Memes, Contracts, and Systemic Normativity', A11


A11 §6 cites this claim, with [CLAIM-340](CLAIM-340.md) and [CASE-123](../cases.d/CASE-123.md), for a model of
confirmation bias in which belief tilts which evidence is sampled, q(y | ℓ)
∝ p(y)exp(κℓy), and illustrates it with a map whose symmetry "becomes
unstable when κ exceeds 2/3". The assistant's derivation ([CLAIM-1324](CLAIM-1324.md),
demonstrated, Proposed) shows that the threshold comes from the map's decay
factor, which plays the part of this claim's condition that each field be
stable alone; the stated model, an accumulator that does not correct for
its selection, has no threshold. So A11's model is an instance of this claim
only with that condition added. Bearing: an application, qualified. The
claim is unchanged.

## Note of 2026-12-08: the exchange "Academic Research on Prisons", A3 §4

A3 §4 of the exchange "Academic Research on Prisons" (ChatGPT, 2026-12-08)
reinterprets this claim's model for institutions, as "an illustrative
adaptation": a_t "accumulated institutional authority", m_t "the prevailing
interpretation of the need for that institution", β "the effect of
perceived necessity on authority", γ "the effect of authority on perceived
necessity". It states this claim's condition with its assumptions: "Under
the nonnegative coupling and stability assumptions specified in the record,
amplification occurs when", in its notation, βγ > (1 − α)(1 − δ), and its widget, at α = δ =
0.60, shows the threshold 0.160. A labels it hypothetical: "Parameters are
hypothetical, not estimates from prison or advertising data." Its reading,
"neither process needs to be independently unstable. Their coupling can
generate the instability", is this claim's "only the loop can do it".

Recomputed (python3 -I, numpy): (1 − 0.6)(1 − 0.6) = 0.16, so 0.160 is
correct. With α = δ the leading eigenvalue is 0.6 + √(βγ): β = γ = 0.5 gives
1.100 (amplifies); β = 0.3, γ = 0.5 gives 0.987 (does not); βγ = 0.16 gives
exactly 1.

    import numpy as np
    a = d = 0.6
    for b, g in [(0.5, 0.5), (0.3, 0.5), (0.4, 0.4), (0.2, 0.8)]:
        lam = max(abs(np.linalg.eigvals(np.array([[a, b], [g, d]]))))
        print(b, g, b * g, round(lam, 4), round(0.6 + np.sqrt(b * g), 4))

The application is illustrative, A's, and hypothetical, and gives no reason
that γ is nonnegative for an institution's authority and the perceived need
for it, or that a linearization about a symmetric state applies to prisons,
the conditions this claim's defeater sets. Bearing: an application,
correct as mathematics and untested as a model of institutions. The
claim is unchanged. The wording of this note is the assistant's (Claude, in
this session).
