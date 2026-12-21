---
number: 2630
status: Proposed
formerly:
- THEORY-tmpwicv1
promote_when: >-
  A reading of the review independent of this one, or of the primary
  papers it summarizes (the authors' 2013 Physical Review Letters among
  them), that confirms its central account: that coupled oscillators
  quench in two structurally different ways, a homogeneous steady state
  reached through a Hopf bifurcation with no oscillation left (amplitude
  death) and an inhomogeneous steady state born by symmetry breaking that
  coexists with stable oscillation (oscillation death), each held by the
  coupling, so that at zero coupling the units oscillate. Whether the
  account is true is not what this asks: that is for the warrant and its
  defeater.
warrant: demonstrated
defeated_if: >-
  An error in the bifurcation analyses the review reports: two diffusively
  coupled Landau–Stuart oscillators with identical frequency ω = 2 whose
  steady state does not break symmetry at d = (ω² + 1)/2 = 2.5, or whose
  stable inhomogeneous steady state does not coexist with a stable limit
  cycle; or detuned ones whose limit cycles do not collapse into the
  origin through an inverse Hopf bifurcation. Not defeated by a system in
  which quenching persists when the coupling is removed, which the account
  does not cover, since its units are stable oscillators when uncoupled.
title: 'Amplitude death and oscillation death are distinct quenchings, both held by coupling'
statement: >-
  Koseska, Volkov and Kurths hold that coupling quenches oscillation in two
  structurally distinct ways: amplitude death, in which the units are
  pulled off their limit cycles into one homogeneous steady state through a
  Hopf bifurcation and no oscillation coexists, and oscillation death, in
  which a symmetry-breaking pitchfork of the steady state gives an
  inhomogeneous steady state, a Turing-type transition, that coexists with
  stable oscillation; both are states of the coupled system, since each
  unit has a stable limit cycle when uncoupled
version: 1
tags:
- complex-systems
- natural-sciences
date: '2026-12-08'
source:
- LIT-2234
bears_on:
- QUESTION-398
summary: >-
  Koseska, Volkov and Kurths (2013), [LIT-2234](../literature.d/LIT-2234.md), skimmed in [NOTE-2490](../notes.d/NOTE-2490.md)
  from the authors' personal copy: the paradigm of §2 (pp. 176–177), the
  OD and AD sections read, and the summary (pp. 193–194). The sharp edge:
  the review's results are bifurcation diagrams in the coupling strength;
  it never switches a coupling off in time, and its models have no slow
  variable through which a long quench could become a lasting loss.
---
<!-- pattern-ok-file: retired-citations CLAIM-616 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->
# THEORY-2630: Amplitude death and oscillation death are distinct quenchings, both held by coupling

## Source

Koseska, Volkov and Kurths (2013), [LIT-2234](../literature.d/LIT-2234.md), read in [NOTE-2490](../notes.d/NOTE-2490.md).

## What was actually shown

For two diffusively coupled Landau–Stuart oscillators (§2, pp. 176–177),
the authors' bifurcation analysis, mostly numerical, finds the two
quenchings in one system. With identical frequencies, the steady state
breaks symmetry at d = 2.5 into a stable inhomogeneous steady state that
coexists with limit cycles: oscillation death. With a large enough
frequency mismatch, the limit cycles collapse into the origin through an
inverse Hopf bifurcation and only the homogeneous steady state remains:
amplitude death. As the mismatch grows the second turns into the first
through a Turing-type bifurcation (§2.3). The review then finds OD in
relaxation, genetic, chemical, chaotic and neuronal oscillators (§3),
detuning that lets OD dominate (§4), and AD from frequency spread, delay
and synaptic coupling (§6). Each could have come out otherwise: a
mismatch that did not stabilize the origin, or a symmetry breaking that
did not coexist with oscillation.

## What this does not say

- **Nothing about withdrawal in time.** At d = 0 each unit oscillates and
  the quenched state is unstable (p. 176), so the account implies that
  oscillation can return when the coupling goes. The review shows no such
  run, and where OD coexists with limit cycles, which state follows a
  drop in coupling depends on where the units are.
- **Nothing about lasting loss.** The models have no slow capacity
  variable, so a quench cannot wear the capacity down however long it
  lasts. That is suppression, not atrophy ([CASE-225](../cases.d/CASE-225.md)'s terms).
- **Nothing about control or legitimacy.** "Stabilization control" (p.
  175) is the review's engineering word; which unit or party governs is
  not its question.

## Parallels

- [CLAIM-616](../claims.d/CLAIM-616.md): Coupling that quenches oscillation is a control held by the relation, not by either unit, which fits the claim's driven and suppressed oscillator; the review frames amplitude death as "stabilization control" and says nothing of legitimacy.
