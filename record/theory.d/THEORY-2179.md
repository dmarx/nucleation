---
number: 2179
status: Proposed
formerly:
- THEORY-tmpehudh
promote_when: >-
  A held reading, or a reproduction in the record, confirms for the BTW
  sandpile that the avalanche-size distribution is a power law whose
  cutoff grows with lattice size, reached from generic initial conditions
  with no tuned parameter.
title: 'Threshold systems self-organize to criticality'
statement: >-
  Bak, Tang and Wiesenfeld propose that spatially extended threshold systems
  in two or more dimensions relax to a critical state as an attractor, with
  no parameter tuned, because relaxation stops where clusters of minimally
  stable sites cease to percolate; in a sandpile automaton they find
  power-law cluster sizes (τ ≈ 0.98 in 2D, 1.35 in 3D) cut off by the system
  size, and spectra ω^(−1.58) and ω^(−1.1), and conjecture that this is the
  common mechanism of 1/f noise and fractals
version: 1
tags:
- complex-systems
- natural-sciences
date: '2026-11-22'
source:
- LIT-2992
bears_on:
- QUESTION-508
corroborates:
- CLAIM-841
summary: >-
  Bak, Tang and Wiesenfeld (1987), [LIT-2992](../literature.d/LIT-2992.md), read in full in
  [NOTE-2269](../notes.d/NOTE-2269.md). The founding letter of self-organized criticality: a
  critical point "reached by starting far from equilibrium", with the
  percolation-of-minimal-stability heuristic, the sandpile automaton, and
  power laws judged by eye over two decades. It states no slow-drive,
  time-scale or conservation condition. It corroborates [CLAIM-841](../claims.d/CLAIM-841.md)'s
  bullet that SOC reaches a critical point without outside tuning
  ([ARG-178](../arguments.d/ARG-178.md)), and its finite-size cutoff, asserted without data, is
  reproduced in [CLAIM-858](../claims.d/CLAIM-858.md) ([ARG-181](../arguments.d/ARG-181.md)). Proposed until the reading
  is confirmed.
---
<!-- pattern-ok-file: retired-citations CLAIM-803 — Proposed; the claim that holds the shape-only inference insufficient -->
<!-- pattern-ok-file: retired-citations CLAIM-841, CLAIM-858, ARG-178, ARG-181 — Proposed or new; the claim this reading corroborates, the reproduction and the arguments filed with it -->
<!-- pattern-ok-file: retired-citations CLAIM-850 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2179: Threshold systems self-organize to criticality

## Source

Bak, Tang and Wiesenfeld (1987), "Self-Organized Criticality: An
Explanation of 1/f Noise", Physical Review Letters 59, 381–384,
[LIT-2992](../literature.d/LIT-2992.md), read in full from a course copy in [NOTE-2269](../notes.d/NOTE-2269.md).

## The account

"The critical point in the dynamical systems studied here is an attractor
reached by starting far from equilibrium: The scaling properties of the
attractor are insensitive to the parameters of the model" (p. 381). The
system "will become stable precisely at the point when the network of
minimally stable states has been broken down to the level where the noise
signal cannot be communicated through infinite distances" (p. 382); in one
dimension "the dynamics is trivial". The sandpile automaton (z → z − 4,
neighbours +1, z = 0 on the boundary; "There are no parameters since a
shift in K simply shifts z") gives D(s) ~ s^(−τ), τ ≈ 0.98 in 2D and 1.35
in 3D, "linear over two decades"; "The falloff at the largest cluster
sizes is due to finite-size effects, as we checked by comparing
simulations for different array sizes" (p. 383). Lifetimes give
S(ω) ≈ ω^(−1.58) in 2D and ω^(−1.1) in 3D (p. 384).

## What would have come out otherwise

The relaxed state could have had a characteristic cluster size
independent of the lattice; the cluster-size curve could have bent over
well inside the lattice size.

## What it does not license

- That a straight log-log line shows criticality: the paper infers it so
  (p. 383), and the record holds the inference insufficient ([CLAIM-841](../claims.d/CLAIM-841.md),
  [CLAIM-803](../claims.d/CLAIM-803.md)).
- That slow drive, separated time scales or conservation are the
  conditions for SOC: the paper names none of them.
- Its exponents: τ ≈ 0.98 counts affected sites after a probe of the
  relaxed pile, from 50 × 50 lattices, coarse-grained, with no error
  estimate. The record's reproduction ([CLAIM-858](../claims.d/CLAIM-858.md)) finds an apparent
  τ near 1.05–1.1 for the toppling count under slow drive.

## Parallels

- [THEORY-1348](THEORY-1348.md): self-organized criticality is one of that paper's candidate amplifiers of irruptions (§5.2.2), and it amplifies without direction: "A perturbation can lead to anything from a shift of a single pendulum to an avalanche" (p. 382), which fits that account's §5.2.3. Background, no edge.
- [CLAIM-850](../claims.d/CLAIM-850.md): background. The critical state of "minimally stable" clusters that have stopped percolating (p. 382) is spatially extended and critical, not the marginal stability of one fixed point; the conjecture that SOC underlies turbulence (p. 381) runs criticality and cascade together without argument.
- [CLAIM-809](../claims.d/CLAIM-809.md): background, by contrast of senses. The pile stops when "the network of minimally stable states has been broken down" (p. 382): a spatial percolation threshold of many marginally stable sites, not the scalar map's marginal stability at a → 1 in the bullet "Marginal stability is not criticality".
- [CLAIM-692](../claims.d/CLAIM-692.md): a contrast and background: 1/f spectra read as the signature of "a self-organized critical state of minimally stable clusters of all length scales" (p. 384), the inference from 1/f structure to mechanism that [CLAIM-692](../claims.d/CLAIM-692.md) denies for field recordings; the sandpile's own spectra are ω^(−1.58) in 2D and ω^(−1.1) in 3D (p. 384), and it concerns sandpiles, not neural data.

## Note of 2026-11-22: the record's reproduction

[CLAIM-858](../claims.d/CLAIM-858.md) reproduces the 2-D sandpile under slow drive at L = 16,
32, 64 and 128: a power-law bulk (apparent τ ≈ 1.05 to 1.10) whose cutoff
grows with lattice size (⟨s²⟩/⟨s⟩ from 92 to 15,822, roughly L^2.5), from
an empty start, with no parameter tuned, and with the mean avalanche size
checked against Dhar's exact value. That **meets this THEORY's
`promote_when` for two dimensions** ([ARG-181](../arguments.d/ARG-181.md)): "a reproduction in
the record confirms ... that the avalanche-size distribution is a power
law whose cutoff grows with lattice size, reached from generic initial
conditions with no tuned parameter". Two caveats for the owner: one
starting configuration was tried, not several, and the 3-D half of the
title (τ ≈ 1.35, ω^(−1.1)) is untested. The reproduction is independent
of the reading that filed this THEORY, so by step 8 it could be promoted;
it is left Proposed for the owner.

