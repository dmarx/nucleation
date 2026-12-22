---
number: 2580
status: Proposed
formerly:
- THEORY-tmp2von5
promote_when: >-
  A reading of the paper independent of this one, or of a later paper
  using the same rule, that confirms its central account:
  that an oscillator whose frequency parameter follows ω̇ = −εF sin φ
  converges to a frequency component of a periodic or pseudo-periodic
  input, and keeps oscillating at that frequency once the input is
  removed. Whether the account is true is not what this asks: that is for
  the warrant and its defeater.
warrant: demonstrated
defeated_if: >-
  An error in the model: an adaptive Hopf oscillator under ω̇ = −εF sin φ
  whose ω does not converge to a frequency component of a periodic input
  within the basin the analysis predicts, or whose ω changes after F is
  set to zero; or a run in which, after convergence and removal of the
  input, the oscillator does not keep oscillating at the learned
  frequency. Not defeated by evidence that biological oscillators forget
  what they learn, which the model does not claim to describe.
title: 'An adaptive oscillator learns its input''s frequency and keeps it when the input stops'
statement: >-
  Righetti, Buchli and Ijspeert hold that a self-sustained oscillator whose
  frequency parameter is made a slow variable, driven by the correlation
  between its input and its phase (ω̇ = −εF sin φ), learns the frequency
  of a periodic or pseudo-periodic input without signal processing, going
  beyond phase-locking, and after learning continues to oscillate at the
  learned frequency even if the input disappears, while the input must stay
  coupled for learning to proceed
version: 1
tags:
- complex-systems
- control-theory
date: '2026-12-08'
source:
- LIT-2237
bears_on:
- QUESTION-398
summary: >-
  Righetti, Buchli and Ijspeert (2006), [LIT-2237](../literature.d/LIT-2237.md), read in [NOTE-2538](../notes.d/NOTE-2538.md)
  from the SciSpace copy of the published version. Retention after
  withdrawal is stated in the introduction (p. 270) and follows from the
  rule, since ω̇ = 0 when F = 0. The sharp edge: no run in the paper
  removes the input, and the learned frequency is kept because nothing
  restores or decays it, not because anything maintains it.
---
<!-- pattern-ok-file: retired-citations CLAIM-616 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->
# THEORY-2580: An adaptive oscillator learns its input's frequency and keeps it when the input stops

## Source

Righetti, Buchli and Ijspeert (2006), [LIT-2237](../literature.d/LIT-2237.md), read in [NOTE-2538](../notes.d/NOTE-2538.md).

## What was actually shown

A perturbation proof, to second order in ε, that the adaptive Hopf
oscillator's ω converges to a frequency component of a periodic input,
the component set by basins the analysis predicts (§2.2; Fig. 4), checked
against simulation (Table 1). Numerical runs show the same for a noisy
sinusoid, square and sawtooth waves, the Lorenz attractor's z variable,
and Van der Pol, Rayleigh, FitzHugh–Nagumo and Rössler oscillators
(§§3–4). Each could have failed: ω could have wandered, or settled
between components, or the rule could have failed for oscillators whose
frequency depends nonlinearly on ω.

## What this does not say

- **Retention is not shown by a run.** It is stated (p. 270) and follows
  from the rule. No figure removes the input.
- **Retention is not maintenance.** The learned ω persists because its
  equation has no restoring or decay term. A later input, or noise,
  moves it again. The model says nothing about forgetting.
- **Nothing about biology.** The rule is offered for robots' pattern
  generators; its biological relevance "has to be investigated in further
  research" (p. 277).

## Parallels

- [CLAIM-616](../claims.d/CLAIM-616.md): External forcing for support and dependence, and entrainment against learning as the route by which forcing leaves a lasting change, the claim's individuation transition.
